import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evidence import Catalog, requests
from planner import compile_spec
from planner import packet as planner_packet
from providers import META, Client, compact
from solver import solve
from spec import default_spec
from writer import NumericAudit, Writer, narrative, packet, render


def draft():
    return {
        "rationale": "Keep the confirmed booking.",
        "details": {},
        "creative": [],
        "proposed": [],
        "analyzed": [],
    }


class WriterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.rows = {r["case_id"]: r for r in requests(True)}

    def facts(self, key):
        e = self.catalog.packet(self.rows[key])
        spec = default_spec(e)
        return packet(e, spec, solve(e, spec))

    def test_numbers_units_and_ids(self):
        audit = NumericAudit(self.facts("case_01"))
        self.assertFalse(audit.unmatched("ad_13 costs $6 and has 12% uninstalls in Boston."))
        for claim in (
            "ad_999",
            "123456",
            "$123456",
            "123456 USD",
            "123456 percent",
            "45:54",
            "2044-01-01",
            "$3.33",
            "55%",
        ):
            self.assertTrue(audit.unmatched(claim), claim)

    def test_retry_then_template(self):
        e = self.catalog.packet(self.rows["case_03"])
        spec = default_spec(e)
        facts = solve(e, spec)
        bad = dict(draft(), rationale="Buy $876543 of ad_06.")
        with tempfile.TemporaryDirectory() as tmp:
            client = Client([META], Path(tmp) / "cache", offline=True)
            trace = Path(tmp) / "case_03.json"
            writer = Writer(client, Path(tmp))
            with patch.object(client, "complete", return_value=compact(bad)) as post:
                row = writer(e, spec, facts)
            self.assertEqual(post.call_count, 2)
            self.assertIn("876543", post.call_args.args[0][-1]["content"])
            self.assertTrue(json.loads(trace.read_text())["fallback"])
            self.assertEqual(facts["allocations"], row["allocations"])
            self.assertFalse(NumericAudit(packet(e, spec, facts)).unmatched(narrative(row)))

    def test_pooled_arm_sums_spend_and_review_counts(self):
        from writer import arm_results

        e = self.catalog.packet(self.rows["case_01"])
        spec = default_spec(e)
        # Synthetic arm with two assignments. Its combined ratio is a ratio of sums.
        trial = next(iter(e.arms.values()))
        trial["arm_01"].append(dict(trial["arm_01"][0], delivery_id="delivery_03"))
        result = arm_results(e, spec)["ab-test_01"]["arm_01"]
        self.assertEqual(len(result["components"]), 2)
        combined = result["combined"]
        self.assertEqual((combined["spend_usd"], combined["outcomes"]), (162, 27))
        self.assertEqual((combined["numerator"], combined["denominator"]), (4, 55))
        self.assertEqual(combined["secondary_pct"], 7.27)

    def test_keep_visible_requires_a_creative_entry(self):
        from intent import asks_to_keep

        self.assertTrue(asks_to_keep("What exactly should we keep visible?"))
        self.assertTrue(asks_to_keep("Which exact cue belongs in the artwork?"))
        self.assertTrue(asks_to_keep("Keep the approved cue unchanged."))
        self.assertFalse(asks_to_keep("How much can we commit today?"))
        facts = dict(self.facts("case_34"), _keep_cue=True)
        with self.assertRaisesRegex(ValueError, "Supply one creative entry"):
            render(draft(), facts)

    def test_only_verified_creative_sources(self):
        f = self.facts("case_34")
        x = {
            "ad_variant_id": "ad_13",
            "source_id": "video-segment_473",
            "element": "opening",
            "proposed_change": "Show the pickup selector first.",
            "reference": "00:04–00:07.8",
        }
        obj = dict(draft(), creative=[x])
        self.assertEqual(render(obj, f)["creative_recommendations"], [x])
        for invalid in [
            {"reference": "00:04–00:08"},
            {"source_id": "video-segment_02"},
            {"source_id": "ad_13", "reference": "A fabricated line"},
        ]:
            with self.assertRaises((ValueError, KeyError)):
                render(dict(draft(), creative=[{**x, **invalid}]), f)

    def test_arm_results_and_price_are_bound(self):
        f = self.facts("case_01")
        trial = {
            "comparison_id": "ab-test_01",
            "varied": ["attachment"],
            "held_fixed": ["audience"],
            "finding": "The cheaper variant failed the limit.",
            "pool": True,
        }
        (comparison,) = render(dict(draft(), analyzed=[trial]), f)["comparisons"]
        self.assertEqual(comparison["arms"], ["arm_01", "arm_02"])
        self.assertEqual([r[0]["primary"] for r in comparison["arm_results"].values()], [6, 9])
        self.assertEqual([r[0]["meets_limit"] for r in comparison["arm_results"].values()], [False, True])
        for key, balance, fits in [("case_636", 60, True), ("case_637", 30, False)]:
            e = self.catalog.packet(self.rows[key])
            choices = {
                "snapshots": [],
                "values": [],
                "constraints": [],
                "focus_deliveries": [],
                "calculations": [],
                "test": [{"source_id": key, "quote": "$25", "kind": "media_per_arm", "value": "25"}],
            }
            spec = compile_spec(compact(choices), e, planner_packet(e))
            f = packet(e, spec, solve(e, spec))
            proposal = {
                "arms": ["current", "edited"],
                "varied": ["copy"],
                "held_fixed": ["audience"],
                "decision_rule": "Adopt on improvement.",
                "estimated_cost_usd": 999,
            }
            (row,) = render(dict(draft(), proposed=[proposal]), f)["comparisons"]
            self.assertIsNone(row["comparison_id"])
            self.assertEqual(
                (row["estimated_cost_usd"], row["available_for_test_usd"], row["fits_budget"]),
                (50, balance, fits),
            )
            self.assertIn("6%", row["decision_rule"])

    def test_paraphrased_terms_use_model_fields(self):
        r = dict(
            self.rows["case_03"], question="Secure nine completions. Each side needs USD 12.50. Pay $3 once."
        )
        e = self.catalog.packet(r)
        terms = {
            "snapshots": [],
            "values": [],
            "focus_deliveries": [],
            "calculations": [],
            "constraints": [
                {
                    "source_id": r["case_id"],
                    "quote": "nine completions",
                    "value": "9",
                    "kind": "min_outcomes",
                    "ad_ids": [],
                }
            ],
            "test": [
                {
                    "source_id": r["case_id"],
                    "quote": "Each side needs USD 12.50",
                    "kind": "media_per_arm",
                    "value": "12.5",
                },
                {"source_id": r["case_id"], "quote": "Pay $3 once", "kind": "setup", "value": "3"},
            ],
        }
        spec = compile_spec(compact(terms), e, planner_packet(e))
        self.assertEqual(spec.constraints[0].amount, 9)
        self.assertEqual(spec.test.media_per_arm_cents, 1250)
        self.assertEqual(spec.test.setup_cents, 300)
        terms["test"][0].update(value="12", quote="USD 12")
        with self.assertRaises(ValueError):
            compile_spec(compact(terms), e, planner_packet(e))
