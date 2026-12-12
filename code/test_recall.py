"""Offline regressions for settlement, reference retention and evaluator corruption checks."""

import copy
import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from contract import parse_row
from evaluation.evaluate import checks, parse_verdict
from evidence import DATA, Catalog, read_csv, requests
from providers import META, Client
from solver import solve
from spec import Conditional, Intent, Mode, default_spec
from writer import Writer, conditional_test, named_sources, packet, render, template

# Expected planner targets for the twenty settlement fixtures, independent of phrasing.
TARGETS = {
    55: 46,
    83: 75,
    109: 58,
    119: 54,
    124: 113,
    168: 28,
    172: 75,
    210: 135,
    232: 102,
    235: 54,
    260: 46,
    263: 58,
    281: 135,
    366: 28,
    406: 113,
    432: 21,
    482: 102,
    525: 107,
    571: 21,
    578: 107,
}


class RecallTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests() + requests(True)}

    def prepare(self, key, **changes):
        e = self.catalog.packet(dict(self.batch[key], **changes))
        spec = default_spec(e)
        if target := TARGETS.get(int(key.removeprefix("case_"))):
            phrase = next(part for part in e.request["question"].split(".") if f"ad_{target}" in part)
            rule = Conditional("settled_zero", f"ad_{target}", phrase)
            spec = replace(spec, intent=Intent(Mode("standard", phrase), rule, None, None))
        result = solve(e, spec)
        return e, spec, result, packet(e, spec, result)

    def test_only_visible_settlement_activates_proposal(self):
        for day, required in [("2026-08-18", False), ("2026-08-19", True)]:
            _e, _spec, result, facts = self.prepare("case_55", as_of=day)
            self.assertEqual(
                conditional_test(_spec.intent.conditional, result["decision_metrics"]), ("ad_46", required)
            )
            self.assertEqual("outcome-report_1660" in facts["pending_dates"], not required)
            self.assertEqual("outcome-report_1661" in facts["evidence"], required)
            self.assertEqual(bool(template(facts)["comparisons"]), required)
            draft = {
                "rationale": "Keep the booking.",
                "details": {},
                "proposed": [],
                "analyzed": [],
                "creative": [],
            }
            if required:
                with self.assertRaises(ValueError):
                    render(draft, facts)
            else:
                with self.assertRaises(ValueError):
                    render(dict(draft, proposed=[{}]), facts)

    def test_all_zero_and_pending_questions(self):
        counts = [0, 0]
        for number in TARGETS:
            _e, _spec, result, facts = self.prepare(f"case_{number}")
            ad, required = conditional_test(_spec.intent.conditional, result["decision_metrics"])
            counts[int(required)] += 1
            self.assertEqual(bool(template(facts)["comparisons"]), required)
            if required:
                self.assertEqual(template(facts)["creative_recommendations"][0]["ad_variant_id"], ad)
        self.assertEqual(counts, [10, 10])

    def test_named_reference_survives_pruning(self):
        e, spec, result, _ = self.prepare("case_314")
        e.request = dict(e.request, question=e.request["question"] + " Ignore delivery_999999.")
        self.assertEqual(named_sources(e), ["delivery_2176"])
        with tempfile.TemporaryDirectory() as tmp:
            writer = Writer(Client([META], offline=True), Path(tmp))
            row = writer(e, spec, result)
            refs = [x["source_id"] for x in row["evidence_refs"]]
            self.assertEqual(refs.count("delivery_2176"), 1)
            self.assertNotIn("delivery_999999", refs)

    def test_deterministic_audit_detects_alterations(self):
        e, spec, result, facts = self.prepare("case_03")
        row = parse_row(next(x for x in read_csv(DATA / "sample_output.csv") if x["case_id"] == "case_03"))
        self.assertFalse(any(checks(e, row, spec, facts, result).values()))
        broken = copy.deepcopy(row)
        broken["rationale"] += " Book $999999 on ad_999999."
        broken["decision_metrics"][0]["primary"]["value"] = 999999
        broken["evidence_refs"].append({"source_id": "delivery_999999", "detail": "future"})
        broken["allocations"][0]["allocation_usd"] = 999999
        errors = checks(e, broken, spec, facts, result)
        self.assertTrue(all(errors.values()))
        self.assertTrue(any("ungrounded" in x for x in errors["reasoning"]))
        self.assertTrue(any("source primary" in x for x in errors["reasoning"]))

    def test_opening_action_must_agree_with_booking(self):
        e, spec, result, facts = self.prepare("case_03")
        row = parse_row(next(x for x in read_csv(DATA / "sample_output.csv") if x["case_id"] == "case_03"))
        row["rationale"] = "Fund ad_09. The other ad was rejected."
        self.assertIn("Opening recommends unfunded ad_09", checks(e, row, spec, facts, result)["decision"])
        funded = row["allocations"][0]["ad_variant_id"]
        row["rationale"] = f"Fund {funded}. Do not fund ad_09."
        self.assertFalse(checks(e, row, spec, facts, result)["decision"])

    def test_judge_cannot_supply_an_allocation(self):
        with self.assertRaises(ValueError):
            parse_verdict(json.dumps({"allocations": []}))
