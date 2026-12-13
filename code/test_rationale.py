"""Regression coverage for the evidence-driven writer, independent of provider access."""
import unittest
from dataclasses import replace

from evidence import Catalog, requests
from inspection import sampled_excerpt
from rationale import contrasts, explain, qualify_visual_claims
from solver import solve
from spec import default_spec, matching
from writer import named_sources, packet


class RationaleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def evidence(self, number):
        return self.catalog.packet(self.batch[f"case_{number}"])

    def write(self, e):
        spec = default_spec(e)
        spec = replace(spec, snapshots=[
            replace(x, outcome_id=max(matching(e, x.delivery_id, "outcome_reports"),
                                      key=lambda r: r["reported_on"])["report_id"])
            for x in spec.snapshots
        ])
        result = solve(e, spec)
        result.update(rationale="Original", comparisons=[], creative_recommendations=[])
        explain(e, spec, packet(e, spec, result), result, named_sources(e))
        return result["rationale"], {r["source_id"]: r["detail"] for r in result["evidence_refs"]}

    def test_reversal_requires_two_supported_sides(self):
        e = self.evidence(543)
        text, refs = self.write(e)
        for term in ("iOS (eligible)", "Android (ineligible)", "$5.01", "$8.65", "$4.14", "$9.52"):
            self.assertIn(term, text)
        self.assertIn("outcome-report_3876", refs)
        e.deliveries["delivery_1844"]["outcome_reports"] = []
        self.assertIsNone(contrasts(e, ("ad_85", "scope_1003")))

    def test_distinguish_zero_cap_and_cross_market(self):
        text, _ = self.write(self.evidence(289))
        self.assertIn("eligible with a $0 cap", text)
        self.assertNotIn("pool", text.lower())
        text, _ = self.write(self.evidence(94))
        self.assertIn("different markets", text)
        self.assertIn("Nashik", text)
        self.assertIn("Parbhani", text)

    def test_missing_report_and_observed_zero(self):
        e = self.evidence(582)
        text, refs = self.write(e)
        self.assertIn("not reported", text)
        self.assertIn("1004 outbound clicks", refs["delivery_2331"])
        e.deliveries["delivery_2331"]["outcome_reports"].append(
            dict(stage="outcome", event=e.request["success_event"], count=0,
                 report_id="outcome-report_99999", reported_on=e.request["as_of"], settles_on=None))
        self.assertNotIn("not reported", self.write(e)[0])

    def test_binding_approval_or_budget(self):
        text, refs = self.write(self.evidence(514))
        for term in ("$0 (ad-limit_401)", "$62 (ad-limit_403)", "Hold $63"):
            self.assertIn(term, text)
        self.assertNotIn("ad-limit_400", refs)
        text, _ = self.write(self.evidence(365))
        self.assertIn("entire budget", text)
        self.assertIn("$80", text)

    def test_missing_stage_and_signed_replacement(self):
        text, refs = self.write(self.evidence(272))
        self.assertIn("checkout starts is not reported", text)
        self.assertIn("273 with 143", text)
        self.assertIn("behind ad_11", text)
        self.assertIn("outcome-report_2102", refs)
        text, _ = self.write(self.evidence(604))
        self.assertIn("200 directions taps", text)
        self.assertIn("60 with 30", text)

    def test_video_excerpt_and_negative_draft(self):
        self.assertEqual(sampled_excerpt("No product box is visible in any frame. Red roof."), "Red roof.")
        self.assertEqual(sampled_excerpt("Buy. Payment Received! URL unknown."), "Buy. Payment Received! URL unknown.")
        draft = dict(rationale="ad_108 has no URL, button or payment confirmation.",
                     comparisons=[], creative_recommendations=[], evidence_refs=[])
        qualify_visual_claims(draft)
        self.assertIn("does not confirm", draft["rationale"])
