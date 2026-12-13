"""Planner interpretation, provenance and independent decision checks without network access."""

import json
import tempfile
import unittest
from dataclasses import asdict, replace
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

from evaluation.evaluate import AXES, MODELS, final_writer, judge_answer, judge_models, verify_record
from evidence import Catalog, requests
from intent import classify, creative_fields, validate_reviews
from planner import Planner
from providers import META, SPARK, Client, compact
from solver import solve
from spec import (
    Conditional,
    Cue,
    DecisionSpec,
    Intent,
    Mode,
    Requirement,
    Review,
    Reviews,
    default_spec,
)
from writer import conditional_test, contradiction


class IntentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def setUp(self):
        self.e = self.catalog.packet(self.batch["case_326"])
        self.intent = Intent(
            Mode("standard", "Which existing ad"),
            None,
            Requirement("case_326", "scheduled-post preview wording with checklist"),
            None,
        )
        self.reviews = Reviews(
            [
                Review("ad_58", "fail", "copy", "Open on the calendar", "No checklist"),
                Review(
                    "ad_61",
                    "pass",
                    "copy",
                    "Open on the scheduled post preview\nScheduling checklist",
                    "Both cues",
                ),
            ]
        )

    def test_gate_precedes_tie_and_holds_without_passing_candidate(self):
        base = default_spec(self.e)
        self.assertEqual(solve(self.e, base)["allocations"][0]["ad_variant_id"], "ad_58")
        spec = replace(base, intent=self.intent, reviews=self.reviews)
        parsed = DecisionSpec.parse(asdict(spec), self.e)
        self.assertEqual(solve(self.e, parsed)["allocations"][0]["ad_variant_id"], "ad_61")
        rejected = Reviews([replace(x, decision="fail") for x in self.reviews.ads])
        result = solve(self.e, replace(spec, reviews=rejected))
        self.assertFalse(result["allocations"])
        self.assertEqual(result["unallocated_cents"], 100 * int(self.e.request["budget_usd"]))

    def test_wrong_ad_missing_duplicate_and_wrong_field(self):
        a, b = self.reviews.ads
        for rows in ([a], [b, b], [replace(a, quote=b.quote), b], [replace(a, field="cta"), b]):
            with self.assertRaises(ValueError):
                validate_reviews(Reviews(rows), creative_fields(self.e))
        for invalid in (
            replace(self.intent, mode=Mode("standard", "invented")),
            replace(self.intent, mode=Mode("portfolio", "Which existing ad")),
            replace(self.intent, requirement=Requirement("ad_61", "Scheduling checklist")),
            replace(self.intent, conditional=Conditional("settled_zero", "ad_61", "Which existing ad")),
        ):
            with self.assertRaises(ValueError):
                replace(default_spec(self.e), intent=invalid, reviews=self.reviews).validate(self.e)

    def test_media_quote_and_scope_boundary(self):
        e = self.catalog.packet(self.batch["case_101"])
        fields = creative_fields(e)
        reviews = Reviews(
            [
                Review(
                    ad,
                    "pass" if ad == "ad_102" else "fail",
                    "asset1.objects",
                    row["asset1.objects"][:100],
                    "Image composition",
                )
                for ad, row in fields.items()
            ]
        )
        validate_reviews(reviews, fields)
        with self.assertRaises(ValueError):
            validate_reviews(Reviews([replace(x, quote="imaginary product") for x in reviews.ads]), fields)
        e = self.catalog.packet(self.batch["case_138"])
        base = default_spec(e)
        rule = Requirement(base.limit_ids[0], "The existing booth cut remains approved for rollout.")
        intent = Intent(Mode("standard", e.request["question"][:25]), None, rule, None)
        decisions = Reviews(
            [
                Review(ad, "fail" if ad == "ad_23" else "pass", "copy", f["copy"][:35], "London clearance")
                for ad, f in creative_fields(e).items()
            ]
        )
        spec = replace(base, intent=intent, reviews=decisions)
        self.assertEqual(spec.blocked_placements(e), {("ad_23", "scope_295")})
        self.assertIn("scope_296", [x["scope"]["scope_id"] for x in solve(e, spec)["allocations"]])

    def test_conditional_paraphrase_and_decoy_mode_words(self):
        q = "Use a fixed bundle of images. Worst case unresolved. If ad_61 settles with no outcomes, try a new opening."
        self.e.request = dict(self.e.request, question=q)
        intent = Intent(Mode("standard", q[:28]), Conditional("settled_zero", "ad_61", q[54:]), None, None)
        with tempfile.TemporaryDirectory() as tmp:
            client = Client([META], Path(tmp), offline=True)
            with patch.object(client, "complete", return_value=json.dumps(asdict(intent))):
                result = classify(self.e, client, {"calls": [], "validation_errors": [], "repair_retries": 0})
        for count, expected in [(None, False), (0, True), (3, False)]:
            self.assertEqual(
                conditional_test(
                    result.conditional, [{"ad_variant_id": "ad_61", "qualifying_outcomes": count}]
                ),
                ("ad_61", expected),
            )

    def test_cue_classified_and_quoted_from_question(self):
        question = "Which detail belongs in every later cut?"
        self.e.request = dict(self.e.request, question=question)
        valid = Intent(Mode("standard", question), None, None, Cue(question))
        invalid = replace(valid, keep_cue=Cue("invented"))
        trace = {"calls": [], "validation_errors": [], "repair_retries": 0}
        with patch.object(Client, "complete", side_effect=[json.dumps(asdict(x)) for x in (invalid, valid)]):
            self.assertEqual(classify(self.e, Client([META], offline=True), trace), valid)
        self.assertEqual(trace["repair_retries"], 1)

    def test_typed_scope_requires_the_original_source_and_quote(self):
        for kind in ("creative", "operational"):
            trace = {"calls": [], "validation_errors": [], "repair_retries": 0}
            scope = dict(kind=kind, **asdict(self.intent.requirement))
            for invalid in [dict(scope, quote="wrong"), dict(scope, source_id="wrong"),
                            dict(scope, kind="other")]:
                replies = [json.dumps(x) for x in (asdict(self.intent), invalid, scope)]
                with patch.object(Client, "complete", side_effect=replies):
                    result = classify(self.e, Client([META], offline=True), trace)
                self.assertEqual(result.requirement, self.intent.requirement if kind == "creative" else None)
            self.assertEqual(trace["repair_retries"], 3)

    def test_no_verified_intent_holds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spec = Planner(Client([META], root / "cache", offline=True), root)(self.e)
            self.assertFalse(solve(self.e, spec)["allocations"])

    def test_place_and_budget_contradictions(self):
        a = [{"ad_variant_id": "ad_101", "allocation_usd": 60}]
        for text in (
            "Place ad_102 today.",
            "Reserve ad_102.",
            "Go live today with ad_102.",
            "Yes, commit the last 120 USD today.",
            "Commit the supplied balance USD of 60.",
        ):
            self.assertTrue(contradiction(text, a, 60))
        self.assertFalse(contradiction("Place ad_101. Do not commit the full 120 USD.", a, 60))

    def test_refusing_booked_ad_is_a_contradiction(self):
        booked = [{"ad_variant_id": "ad_31", "allocation_usd": 17}]
        for claim in ("Do not fund ad_31.", "We should not assign the next spend to ad_31.",
                      "Don't allocate to ad_31.", "Never book ad_31."):
            self.assertTrue(contradiction(claim, booked, 0), claim)
        self.assertFalse(contradiction("Do not fund ad_310. Book ad_31.", booked, 0))

    def test_judge_uses_final_repair_family(self):
        with tempfile.TemporaryDirectory() as tmp:
            traces = Path(tmp)
            (traces / "writer").mkdir()
            for model in (META, SPARK):
                trace = {"brief_start": 1, "calls": [
                    {"model": META, "raw": "draft"}, {"model": META, "raw": "rejected"},
                    {"model": model, "raw": "accepted"}]}
                (traces / "writer/example.json").write_text(json.dumps(trace))
                self.assertEqual(judge_models(final_writer(traces, "example")), MODELS)
        self.assertEqual(judge_models(None), MODELS)
        self.assertEqual(judge_models(META), ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"])

    def test_gemini_judge_fallback_and_replay(self):
        from hashlib import sha256
        for failure in (HTTPError("url", 403, "", {}, None), ("{}", {})):
            with tempfile.TemporaryDirectory() as tmp:
                client = Client(MODELS, Path(tmp), offline=True)
                client.keys = {"GEMINI_API_KEY": "fixture-key"}
                verdict = json.dumps({k: {"status": "PASS", "reason": "supported"} for k in AXES})
                calls = []
                with patch("providers.post", side_effect=[failure, (verdict, {})]):
                    result = judge_answer(client, [], calls)
                self.assertEqual([c["model"] for c in calls], MODELS)
                self.assertEqual(result["decision"], "PASS supported")
                record = dict(case_id="x", writer=META, judge_model=MODELS[1], calls=calls,
                              signature=sha256(compact([]).encode()).hexdigest(), checks={}, judge=result)
                verify_record(record, "x", {}, [], META)
                with self.assertRaises(ValueError):
                    verify_record(dict(record, writer=MODELS[0]), "x", {}, [], MODELS[0])
                with self.assertRaises(ValueError):
                    verify_record(dict(record, judge_model=MODELS[0]), "x", {}, [], META)

    def test_same_family_exception_requires_spark_writer_and_explicit_label(self):
        from hashlib import sha256
        from providers import request_body
        from evaluation.evaluate import VERDICT_SCHEMA, parse_verdict
        raw = json.dumps({k: {"status": "PASS", "reason": "supported"} for k in AXES})
        _, digest = request_body(META, [], VERDICT_SCHEMA, True)
        record = dict(case_id="x", writer=SPARK, judge_model=META, same_family=True,
                      calls=[dict(raw=raw, model=META, cache_key=digest)],
                      signature=sha256(compact([]).encode()).hexdigest(), checks={}, judge=parse_verdict(raw))
        verify_record(record, "x", {}, [], SPARK)
        with self.assertRaises(ValueError):
            verify_record(dict(record, same_family=False), "x", {}, [], SPARK)
        with self.assertRaises(ValueError):
            verify_record(dict(record, writer=META), "x", {}, [], META)
