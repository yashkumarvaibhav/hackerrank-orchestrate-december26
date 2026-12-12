import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict, replace
from pathlib import Path

from contract import validate, validate_row
from evaluation.main import score
from evidence import Catalog, requests
from main import plan, run
from solver import solve, test_facts
from spec import Constraint, DecisionSpec, TestInputs, cents, default_spec, matching, schema


class Foundation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.samples = requests(True)
        cls.scored = requests()
        cls.e = cls.catalog.packet(cls.samples[0])

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.output = Path(tmp.name) / "results.csv"

    def test_sample_parity(self):
        self.assertEqual(len(self.samples), 37)
        self.assertFalse(run(self.samples, self.output))
        rows = validate(self.output, self.samples)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(score(rows), 0)
        self.assertEqual(sum(len(r["decision_metrics"]) for r in rows.values()), 270)

    def test_full_contract(self):
        self.assertEqual(len(self.scored), 500)
        self.assertFalse(run(self.scored, self.output))
        self.assertEqual(len(validate(self.output, self.scored)), 500)

    def test_middle_exception_holds_budget_and_continues(self):
        batch = self.samples[:3]
        calls = iter([plan, None, plan])

        def injected(e):
            action = next(calls)
            if action is None:
                raise RuntimeError("injected error")
            return action(e)

        log = io.StringIO()
        with redirect_stderr(log):
            self.assertEqual(run(batch, self.output, injected), [batch[1]["case_id"]])
        first, middle, last = validate(self.output, batch).values()
        self.assertTrue(first["allocations"] and last["allocations"])
        self.assertEqual(middle["allocations"], [])
        self.assertEqual(cents(middle["unallocated_budget_usd"]), cents(batch[1]["budget_usd"]))
        self.assertIn("RuntimeError", middle["rationale"])
        self.assertIn(middle["rationale"], log.getvalue())

    def test_packet_visibility(self):
        counts = dict(peers=0, galleries=0, revisions=0, definitions=0, grouped=0)
        for req in self.samples + self.scored:
            e = self.catalog.packet(req)
            self.assertIn(req["campaign_id"], e.brief)
            cutoff = req["as_of"]
            for a in e.ads.values():
                counts["galleries"] += len(a["media_paths"]) > 1
            for d in e.deliveries.values():
                self.assertLessEqual(d["delivery_date"], cutoff)
                if e.ads[d["ad_id"]]["ad_source"] == "peer":
                    self.assertIsNone(e.scopes[d["scope_id"]]["case_id"])
                    counts["peers"] += 1
                for kind in ["outcome_reports", "secondary_reports", "video_segment_metrics"]:
                    for r in d[kind]:
                        self.assertLessEqual(r["reported_on"], cutoff)
                        counts["definitions"] += bool(r.get("measurement_definition"))
                versions = list(matching(e, d["delivery_id"], "outcome_reports"))
                counts["revisions"] += len(versions) > 1
            for r in e.limits.values():
                self.assertLessEqual(max(r["reported_on"], r["effective_on"]), cutoff)
            for arms in e.arms.values():
                for rows in arms.values():
                    counts["grouped"] += len(rows) > 1
                    self.assertTrue(all(r["reported_on"] <= cutoff for r in rows))
        self.assertTrue(all(counts.values()), counts)

    def test_ambiguous_report_requires_explicit_selection(self):
        for req in self.scored:
            e = self.catalog.packet(req)
            spec = default_spec(e)
            for x in spec.snapshots:
                versions = list(matching(e, x.delivery_id, "outcome_reports"))
                if sum(r["count"] is not None for r in versions) > 1:
                    self.assertIsNone(x.outcome_id)
                    for r in versions:
                        chosen = replace(x, outcome_id=r["report_id"])
                        replace(spec, snapshots=[chosen if v == x else v for v in spec.snapshots]).validate(e)
                    return
        self.fail("Expected a delivery with multiple eligible reports")

    def test_schema_and_source_validation(self):
        spec = default_spec(self.e)
        self.assertEqual(DecisionSpec.parse(json.loads(json.dumps(asdict(spec))), self.e), spec)
        self.assertFalse(schema()["additionalProperties"])
        for invalid in (dict(unknown=True), dict(focus_deliveries=["unknown"]),
                        dict(limit_ids=[]), dict(calculations=["unknown"]),
                        dict(values=[dict(kind="outcome", cents=True, source_id=self.e.request["case_id"])]),
                        dict(values=[dict(kind="outcome", cents=100, source_id="unknown")])):
            with self.assertRaises(ValueError):
                DecisionSpec.parse({**asdict(spec), **invalid}, self.e)
        obj = asdict(spec)
        obj["snapshots"][0]["outcome_id"] = obj["snapshots"][1]["outcome_id"]
        with self.assertRaises(ValueError):
            DecisionSpec.parse(obj, self.e)

    def test_shared_cents_and_calculations(self):
        spec = default_spec(self.e)
        ids = [s.delivery_id for s in spec.snapshots]
        rule = Constraint("max_spend_cents", 7777, self.e.request["case_id"], ids)
        result = solve(self.e, replace(spec, constraints=[rule], calculations=["limit_count", "one_fewer"]))
        self.assertEqual(sum(cents(a["allocation_usd"]) for a in result["allocations"]), 7777)
        self.assertEqual(result["unallocated_cents"], cents(self.e.request["budget_usd"]) - 7777)
        self.assertTrue(any("limit_count" in item for item in result["calculations"]))
        with self.assertRaises(ValueError):
            cents("0.001")

    def test_test_cost_time_and_inventory(self):
        t = TestInputs(2200, 600, [self.e.request["case_id"]], "2026-01-28",
                       "2026-01-31", 15, 34, 18, 2)
        facts = test_facts(t, 4999)
        self.assertEqual(facts["shortfall_cents"], 1)
        self.assertFalse(facts["fits_budget"])
        self.assertTrue(facts["fits_deadline"] and facts["fits_inventory"])
        later = test_facts(replace(t, required_per_arm=35), 5000)
        self.assertFalse(later["fits_inventory"] or later["fits_deadline"])

    def test_validator_rejects_tampering(self):
        run(self.samples[:1], self.output)
        row = next(iter(validate(self.output, self.samples[:1]).values()))
        for change in (dict(unallocated_budget_usd="0.01"), dict(evidence_refs=[{"source_id": "unknown"}]),
                       dict(decision_metrics=row["decision_metrics"] * 2)):
            with self.assertRaises(ValueError):
                validate_row({**row, **change}, self.e)
        row["decision_metrics"][0]["secondary"]["meets_limit"] = "yes"
        with self.assertRaises(ValueError):
            validate_row(row, self.e)
