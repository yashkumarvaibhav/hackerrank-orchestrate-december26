"""Offline tests for case-scoped retrieval, visual grounding and fixed-price alternatives."""

import json
import tempfile
import unittest
from dataclasses import asdict, replace
from pathlib import Path
from unittest.mock import patch

from evidence import DATA, Catalog, requests
from inspection import (
    Question,
    assets,
    audit_tools,
    bindings,
    inspect_media,
    lookup,
    observations,
    sample_times,
)
from planner import CitedSpec, compile_slots, economic_answer, plan_inventory
from providers import META, Client
from slots import compare
from spec import QuotedValue, SlotQuote, current_limits


class InspectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def setUp(self):
        self.e = self.catalog.packet(self.batch["case_638"])
        self.trace = {"calls": []}
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.client = Client([META], Path(tmp.name), offline=True)
        self.client.keys["META_MODEL_API_KEY"] = "test-key"

    def test_pixels_cache_shared_aliases_and_cap(self):
        name, item = next(iter(assets(self.e).items()))
        q = Question(name, "What text is visible?")
        with patch("providers.post", return_value=('{"answer":"fixture"}', {})) as post:
            for _ in range(2):
                inspect_media(self.client, self.trace, q, item)
            post.assert_called_once()
            import base64

            image = post.call_args.args[2]["messages"][0]["content"][1]["image_url"]["url"]
            self.assertEqual(base64.b64decode(image.split(",")[1]), (DATA / item["path"]).read_bytes())
            self.assertTrue(self.trace["calls"][1]["cached"])
            with self.assertRaises(ValueError):
                lookup(self.e, self.trace, self.e.request["campaign_id"])
        obs = observations(self.trace)
        self.assertEqual(len(list(bindings(self.e, obs))), 4)
        from types import SimpleNamespace

        spec = SimpleNamespace(observations=obs)
        refs = {}
        for ad, field, answer in bindings(self.e, obs):
            refs[ad] = refs.get(ad, "") + f"Visual inspection ({field}): «{answer}»"
        citations = [{"source_id": key, "detail": text} for key, text in refs.items()]
        audit_tools(self.e, spec, self.trace, citations)
        with self.assertRaises(ValueError):
            audit_tools(self.e, spec, self.trace, citations[:1])
        self.trace["calls"][0]["raw"] = '{"answer":"tampered"}'
        with self.assertRaises(ValueError):
            audit_tools(self.e, spec, self.trace, citations)
        with self.assertRaises(ValueError):
            list(bindings(self.e, [replace(obs[0], sha256="wrong")]))

    def test_native_video_has_original_dimensions(self):
        import struct

        from media_index import frame, part

        e = self.catalog.packet(self.batch["case_456"])
        times = sample_times(9147, 10789)
        self.assertIn(10000, times)
        self.assertEqual(len(times), 5)
        png = frame(DATA / e.ads["ad_194"]["media_paths"][0], 10000)
        self.assertTrue(part(png)["image_url"]["url"].startswith("data:image/png;base64,"))
        self.assertEqual(png[:4], b"\x89PNG")
        self.assertEqual(struct.unpack(">II", png[16:24]), (360, 450))

    def test_frames_within_window(self):
        e = self.catalog.packet(self.batch["case_71"])
        name, item = next(iter(assets(e).items()))
        q = Question(name, "What is on screen?", 500, 1000)
        with (
            patch("inspection.frame", return_value=b"jpeg") as frame,
            patch("providers.post", return_value=('{"answer":"fixture"}', {})),
        ):
            event = inspect_media(self.client, self.trace, q, item)
            self.assertEqual(event["frames_ms"], [x.args[1] for x in frame.call_args_list])
            self.assertTrue(all(500 <= t < 1000 for t in event["frames_ms"]))
            with self.assertRaises(ValueError):
                inspect_media(self.client, self.trace, replace(q, end_ms=500), item)

    def test_planner_lookup_visible_records_only(self):
        did = next(iter(self.e.deliveries))
        comparison = next(iter(self.e.arms))
        with patch(
            "providers.post",
            side_effect=[(json.dumps({"lookup": key}), {}) for key in [did, comparison]] + [("{}", {})],
        ):
            self.assertEqual(economic_answer(self.client, META, CitedSpec, [], self.e, self.trace), "{}")
        self.assertEqual(self.trace["tools"][0]["answer"], self.e.deliveries[did])
        self.assertEqual(self.trace["tools"][1]["answer"], self.e.arms[comparison])
        self.assertEqual(lookup(self.e, {}, self.e.request["campaign_id"])["answer"], self.e.brief)
        with self.assertRaises(ValueError):
            lookup(self.e, {}, "../.env")

    def test_planner_inventory_accepts_reworded_evidence(self):
        e = self.catalog.packet(self.batch["case_433"])
        source = current_limits(e)[0]
        options = []
        for name, price in [("Blue", "31"), ("Gold", "23")]:
            excerpt = f"{name} for ${price} overall. Per group: minimum 9, pool 11, daily throughput 10."
            options.append(
                SlotQuote(
                    source,
                    name,
                    excerpt,
                    QuotedValue(price, f"${price} overall"),
                    QuotedValue("9", "minimum 9"),
                    QuotedValue("11", "pool 11"),
                    QuotedValue("10", "daily throughput 10"),
                    QuotedValue("2026-02-22", "February 22"),
                    QuotedValue("2", "two days to settle"),
                )
            )
        note = "Launch February 22 with two days to settle. " + " ".join(x.quote for x in options)
        e.limits[source] = dict(e.limits[source], reason=note)
        response = {"slots": [asdict(x) for x in options]}
        with patch("providers.post", return_value=(json.dumps(response), {})):
            slots = plan_inventory(e, self.client, self.trace)
        self.assertEqual(self.trace["inventory"], response)
        self.assertEqual(self.trace["calls"][0]["stage"], "planner")
        self.assertEqual(compare(slots, 3000)["selected_slot"], "Gold")

    def test_signed_totals_and_minimums(self):
        for key, expected in [("case_433", "Accelerated"), ("case_459", None)]:
            e = self.catalog.packet(self.batch[key])
            source = current_limits(e)[0]
            note = e.limits[source]["reason"]
            roster = "17" if expected else "13"

            def term(value, quote):
                return QuotedValue(str(value), quote)

            common = {
                "source_id": source,
                "start": term("2026-02-22", "Start February 22"),
                "reporting_days": term(2, "two more days"),
            }
            quotes = [
                SlotQuote(
                    name="Standard",
                    quote=note.split(". ")[2],
                    total_usd=term(28, "$28 total"),
                    required_per_arm=term(24, "24 assigned users per arm"),
                    available_per_arm=term(30, "30 available per arm"),
                    daily_per_arm=term(12, "12 per arm per day"),
                    **common,
                ),
                SlotQuote(
                    name="Accelerated",
                    quote=note.split(". ")[3],
                    total_usd=term(22, "$22 total"),
                    required_per_arm=term(16, "needs 16 per arm"),
                    available_per_arm=term(roster, roster + " approved unique users per arm"),
                    daily_per_arm=term(16, "16 per arm per day"),
                    **common,
                ),
            ]
            slots = compile_slots(quotes, e, current_limits(e))
            for bad in [
                {"total_usd": term(56, "$28 total")},
                {"daily_per_arm": term(16, "16 per arm per day")},
                {"start": term("2026-02-23", "Start February 22")},
                {"source_id": "stale"},
            ]:
                with self.assertRaises(ValueError):
                    compile_slots([replace(quotes[0], **bad), quotes[1]], e, current_limits(e))
            facts = compare(slots, 3000)
            self.assertEqual(facts["selected_slot"], expected)
            self.assertEqual([x["total_usd"] for x in facts["slot_options"]], [28, 22])
            self.assertEqual([x["result_date"] for x in facts["slot_options"]], ["2026-02-26", "2026-02-25"])
            self.assertIsNone(compare(slots, 2199)["selected_slot"])
            later = [replace(s, deadline="2026-02-26") for s in slots]
            self.assertEqual(compare(later, 3000)["selected_slot"], "Standard")
