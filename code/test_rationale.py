"""Regression coverage for the evidence-driven writer, independent of provider access."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock
from dataclasses import replace

from evidence import Catalog, requests
from inspection import sampled_excerpt
from rationale import contrasts, fallback_draft, qualify_visual_claims, source_fields
from solver import solve
from spec import default_spec, matching, SourceRole, SourceRoles
from writer import Writer, messages, packet, render


class RationaleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def evidence(self, number):
        return self.catalog.packet(self.batch[f"case_{number}"])

    def plan(self, e, kinds=()):
        spec = default_spec(e)
        spec = replace(spec, snapshots=[
            replace(x, outcome_id=max(matching(e, x.delivery_id, "outcome_reports"),
                                      key=lambda r: r["reported_on"])["report_id"])
            for x in spec.snapshots
        ])
        if kinds:
            roles = [SourceRole(key, kind, next(iter(field.values())))
                     for (key, field), kind in zip(source_fields(e, spec).items(), kinds)]
            spec = replace(spec, source_roles=SourceRoles(roles))
        return spec

    def facts(self, e, kinds=()):
        spec = self.plan(e, kinds)
        return packet(e, spec, solve(e, spec))

    def test_reversal_requires_two_supported_sides(self):
        e = self.evidence(543)
        facts = self.facts(e)
        req = json.loads(messages(facts)[1]["content"])["required_facts"]
        self.assertEqual(req["dimension"], "operating system")
        self.assertEqual([r["cost_usd"] for s in req["sides"] for r in s["best_first"]],
                         [5.01, 8.65, 4.14, 9.52])
        draft = fallback_draft(facts)
        render(draft, facts)
        for term in ("iOS", "Android", "operating system", "ineligible", "$5.01", "$8.65", "$4.14", "$9.52"):
            with self.assertRaises(ValueError, msg=term):
                render(dict(draft, rationale=draft["rationale"].replace(term, "wrong")), facts)
        with self.assertRaises(ValueError):
            render(dict(draft, rationale=draft["rationale"].replace("$4.14", "$9.52")), facts)
        e.deliveries["delivery_1844"]["outcome_reports"] = []
        self.assertIsNone(contrasts(e, ("ad_85", "scope_1003")))

    def test_distinguish_zero_cap_and_cross_market(self):
        facts = self.facts(self.evidence(289))
        self.assertIn("eligible with a $0 cap", fallback_draft(facts)["rationale"])
        draft = fallback_draft(facts)
        draft["rationale"] += " Pooling reverses the ranking."
        with self.assertRaises(ValueError):
            render(draft, facts)
        side = self.facts(self.evidence(94))["required_facts"]["sides"][0]
        self.assertEqual({r["region"] for r in side["best_first"]}, {"Nashik", "Parbhani"})

    def test_missing_report_and_observed_zero(self):
        e = self.evidence(582)
        facts = self.facts(e)
        draft = fallback_draft(facts)
        self.assertIsNone(facts["required_facts"]["qualifying_count"])
        for target in (draft, draft["details"]):
            key = "rationale" if target is draft else "delivery_2331"
            saved = target[key]
            target[key] = saved.replace("not reported", "0")
            with self.assertRaises(ValueError):
                render(draft, facts)
            target[key] = saved
        e.deliveries["delivery_2331"]["outcome_reports"].append(
            dict(stage="outcome", event=e.request["success_event"], count=0,
                 report_id="outcome-report_99999", reported_on=e.request["as_of"], settles_on=None))
        self.assertNotIn("required_facts", self.facts(e))

    def test_typed_roles_and_binding_limits(self):
        e = self.evidence(514)
        for k in ("ad-limit_401", "ad-limit_403"):
            e.limits[k] = dict(e.limits[k], reason="Reworded authorization")
        f = self.facts(e, ("approval", "backup"))
        draft = fallback_draft(f)
        self.assertEqual(f["required_facts"]["binding"], "local ceilings")
        for term in ("ad-limit_401", "ad-limit_403", "$63", "$0"):
            with self.assertRaises(ValueError):
                render(dict(draft, rationale=draft["rationale"].replace(term, "wrong")), f)
        self.assertEqual(self.facts(self.evidence(365), ("approval", "backup"))["required_facts"]["binding"],
                         "budget")
        with self.assertRaises(ValueError):
            self.facts(e, ("approval", "partial"))

    def test_definition_is_classified_independently_of_wording(self):
        e = self.evidence(99)
        for r in e.deliveries["delivery_2004"]["outcome_reports"]:
            r["measurement_definition"] = "Only half the day was captured."
        f = self.facts(e, ("partial", "partial"))
        self.assertTrue(f["required_facts"]["partial"])
        self.assertIn("Only half the day", messages(f)[1]["content"])

    def test_missing_stage_and_signed_replacement(self):
        f = self.facts(self.evidence(272), ("replacement",))
        draft = fallback_draft(f)
        render(draft, f)
        for term in ("checkout starts", "273", "outcome-report_2102", "outcome-report_2105"):
            with self.assertRaises(ValueError):
                render(dict(draft, rationale=draft["rationale"].replace(term, "wrong")), f)
        f = self.facts(self.evidence(604), ("replacement",))
        row = f["required_facts"]["records"][0]
        self.assertEqual((row["early"]["count"], row["superseded"]["count"], row["final"]["count"]),
                         (200, 60, 30))

    def test_accept_writer_or_one_repair_then_template(self):
        e = self.evidence(543)
        spec = self.plan(e)
        draft = fallback_draft(self.facts(e))
        draft["rationale"] = "My recommendation. " + draft["rationale"]
        draft["details"]["delivery_1844"] = "Independent model wording."
        good = json.dumps(draft)
        bad = good.replace("$4.14", "$9.52")
        for replies, origin in [([good], "draft"), ([bad, good], "repair"), ([bad, bad], "template")]:
            with tempfile.TemporaryDirectory() as tmp:
                client = Mock()
                client.complete.side_effect = replies
                answer = Writer(client, Path(tmp))(e, spec, solve(e, spec))
                trace = json.loads((Path(tmp) / "case_543.json").read_text())
                self.assertEqual(trace["rationale_origin"], origin)
                self.assertEqual(client.complete.call_count, len(replies))
                self.assertEqual(trace["fallback"], origin == "template")
                if origin != "template":
                    self.assertEqual(answer["rationale"], draft["rationale"])
                    self.assertIn({"source_id": "delivery_1844", "detail": "Independent model wording."},
                                  answer["evidence_refs"])

    def test_export_cannot_overwrite_valid_model_text(self):
        from evaluation.evaluate import check_writer_origin
        facts = self.facts(self.evidence(543))
        draft = fallback_draft(facts)
        draft["rationale"] = "Writer text. " + draft["rationale"]
        row = render(draft, facts)
        trace = dict(required_facts=facts["required_facts"], calls=[dict(raw=json.dumps(draft))],
                     rationale_origin="draft", fallback=False)
        self.assertIsNone(check_writer_origin(trace, facts, row))
        self.assertTrue(check_writer_origin(trace, facts, dict(row, rationale="Replacement")))
        self.assertTrue(check_writer_origin(trace, facts, dict(row, evidence_refs=[])))
        trace["calls"] *= 2
        self.assertIn("unnecessary repair", check_writer_origin(trace, facts, row))

    def test_video_excerpt_and_negative_draft(self):
        self.assertEqual(sampled_excerpt("No product box is visible in any frame. Red roof."), "Red roof.")
        self.assertEqual(sampled_excerpt("Buy. Payment Received! URL unknown."), "Buy. Payment Received! URL unknown.")
        draft = dict(rationale="ad_108 has no URL, button or payment confirmation.",
                     comparisons=[], creative_recommendations=[], evidence_refs=[])
        qualify_visual_claims(draft)
        self.assertIn("does not confirm", draft["rationale"])
