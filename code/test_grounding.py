"""Cross-stage checks for the evidence behind a creative edit and a test."""
import unittest
from dataclasses import replace

from evidence import Catalog, requests
from planner import complete_timing
from solver import solve, test_facts as timing
from spec import TestInputs, default_spec
from writer import comparisons, creative_items, packet


class GroundingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def facts(self, key):
        e = self.catalog.packet(self.batch[key])
        spec = default_spec(e)
        return packet(e, spec, solve(e, spec))

    def test_separate_review_date_and_spelled_lag(self):
        terms = dict(start="2026-03-08", daily_per_arm=8, required_per_arm=12)
        complete_timing(terms, "Can we get results by March 12?", ["Allow two days after delivery."])
        booking = TestInputs(100, 0, [], **terms)
        self.assertEqual(timing(booking, 250)["result_date"], "2026-03-12")
        self.assertTrue(timing(booking, 250)["fits_deadline"])
        self.assertFalse(timing(replace(booking, start="2026-03-09"), 250)["fits_deadline"])

    def test_reports_include_peer_outcomes_and_independent_checks(self):
        for key, did, count in [("case_601", "delivery_2348", 70), ("case_72", "delivery_1984", 154)]:
            facts = self.facts(key)
            ledger = facts["deliveries"][did]["outcomes"]
            self.assertIn(count, [r["count"] for r in ledger if r["stage"] == "outcome"])
            self.assertTrue(all(r["reported_on"] <= facts["request"]["as_of"] for r in ledger))
        audit = self.facts("case_429")
        self.assertEqual({(r["numerator"], r["denominator"])
                          for d in audit["deliveries"].values() for r in d["checks"]
                          if r["metric"] == "live_mode_misrouting_rate"}, {(0, 318), (0, 435)})

    def test_base_copy_and_cited_ad_must_agree(self):
        facts = self.facts("case_119")
        item = dict(ad_variant_id="ad_54", source_id="ad_54", element="opening copy",
                    reference="Need to know which teams own your AI spend?",
                    proposed_change="Add a concrete cost example after the question.")
        self.assertEqual(creative_items({"creative": [item]}, facts), [item])
        for patch in (dict(source_id="ad_55", reference="Explore it in a demo."),
                      dict(proposed_change="Move ‘Explore it in a demo.’ to the opening.")):
            with self.assertRaises(ValueError):
                creative_items({"creative": [dict(item, **patch)]}, facts)

    def test_one_control_one_change(self):
        f = self.facts("case_153")
        base = f["allocations"][0]["ad_variant_id"]
        proposal = dict(base_ad=base, varied=["Add one cost example"], held_fixed=["market"],
                        decision_rule="Adopt on improvement.")
        def compare(item):
            return comparisons(dict(creative=[], analyzed=[], proposed=[item]), f)[0]
        result = compare(proposal)
        self.assertTrue(all(base in a for a in result["arms"]))
        self.assertIn("placement", result["held_fixed"])
        for patch in (dict(base_ad="ad_9999"), dict(varied=["change offer", "change copy"]),
                      dict(varied=["Replace creative with ad_9999"])):
            with self.assertRaises(ValueError):
                compare(dict(proposal, **patch))

    def test_peer_clicks_use_named_extract_and_client(self):
        from writer import matched_clicks

        for key, expected in [("case_160", {"outcome-report_4307", "outcome-report_4306"}),
                              ("case_384", {"outcome-report_4675", "outcome-report_4676"})]:
            facts = self.facts(key)
            self.assertFalse(matched_clicks(facts))
            facts["_engagement"] = True
            self.assertEqual({r["report_id"] for _, r in matched_clicks(facts)}, expected)
            from brief import messages
            import json
            data = json.loads(messages(facts, "Draft")[1]["content"])
            pairs = data["required_facts"]["matched_clicks"]
            self.assertEqual({x["report"] for x in pairs}, expected)
            self.assertEqual([x["origin"] for x in pairs], ["peer", "campaign"])
            self.assertEqual([x["count"] for x in pairs], [r["count"] for _, r in matched_clicks(facts)])
            facts["request"] = dict(facts["request"], question="Set an engagement target")
            self.assertFalse(matched_clicks(facts))

    def test_indexed_opening_for_visual_contrast(self):
        from writer import messages, visual_addition

        facts = self.facts("case_195")
        self.assertTrue(visual_addition("Add an isolated opening shot"))
        self.assertFalse(visual_addition("Add wording about the opening shot"))
        self.assertIn("Salted Caramel", facts["_openings"]["ad_128"][0])
        self.assertIn("indexed_openings", messages(facts)[1]["content"])

    def test_guard_rejects_unverified_addition_and_review_voice(self):
        from writer import render

        facts = self.facts("case_195")
        draft = dict(creative=[], analyzed=[], details={}, rationale="Keep the rollout.",
                     proposed=[dict(varied=["Add an isolated first-flavor shot"])])
        with self.assertRaisesRegex(ValueError, "Indexed openings"):
            render(draft, facts)
        with self.assertRaisesRegex(ValueError, "State the recommendation"):
            render(dict(draft, rationale="I agree with the funded allocation."), facts)

    def test_long_window_includes_closing_frames(self):
        from inspection import sample_times

        times = sample_times(0, 30000)
        self.assertTrue(any(27000 <= t < 29000 for t in times))
        self.assertTrue(all(0 <= t < 30000 for t in times))

    def test_do_not_relabel_unrelated_copy(self):
        from writer import check_edit_description

        with self.assertRaises(ValueError):
            check_edit_description("Insert a walkthrough before the guaranteed rebate sentence.",
                                   "Start your practice run here.")
        with self.assertRaises(ValueError):
            check_edit_description("Move 'A different sentence.' to the top.", "Start here. Continue here.")
        check_edit_description("Move 'Continue here.' to the top.", "Start here. Continue here.")

    def test_signed_lag_does_not_borrow_an_unrelated_date(self):
        terms = dict(start="2026-04-04")
        complete_timing(terms, "The previous price was published on April 2.", ["Allow three days for reporting."])
        self.assertEqual(terms["reporting_days"], 3)
        self.assertNotIn("deadline", terms)

    def test_surrounding_video_interval_cannot_ground_segment(self):
        from spec import Intent, Mode, Observation, Reviews
        from inspection import assets

        e = self.catalog.packet(self.batch["case_435"])
        spec = default_spec(e)
        result = solve(e, spec)
        key, asset = next(iter(assets(e).items()))
        row = next(d for d in e.deliveries.values() if d["ad_id"] == key.split(".")[0])
        segment = row["video_segment_metrics"][0]
        start, end = segment["segment_start_ms"], segment["segment_end_ms"]
        def scene(last):
            obs = Observation(asset=key, question="What is visible?", start_ms=start,
                              end_ms=last, sha256=asset["digest"], answer="A phone.")
            test_spec = replace(spec, observations=[obs])
            test_spec = replace(test_spec, reviews=Reviews([]),
                                intent=Intent(Mode("standard", e.request["question"][:16]), None, None, None))
            return packet(e, test_spec, result)["clips"][segment["segment_report_id"]]["scene"]
        self.assertEqual(scene(end - 1), [])
        self.assertEqual(scene(end), ["A phone."])
