"""Offline tests for case-scoped retrieval, visual grounding and fixed-price alternatives."""

import json
import tempfile
import unittest
from dataclasses import replace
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
)
from planner import CitedSpec, economic_answer
from providers import META, Client
from slots import compare, signed_slots
from spec import current_limits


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

    def test_signed_totals_and_minimums(self):
        for key, expected in [("case_433", "Accelerated"), ("case_459", None)]:
            e = self.catalog.packet(self.batch[key])
            slots = signed_slots(e, current_limits(e))
            facts = compare(slots, 3000)
            self.assertEqual(facts["selected_slot"], expected)
            self.assertEqual([x["total_usd"] for x in facts["slot_options"]], [28, 22])
            self.assertEqual([x["result_date"] for x in facts["slot_options"]], ["2026-02-26", "2026-02-25"])
            self.assertIsNone(compare(slots, 2199)["selected_slot"])
            later = [replace(s, deadline="2026-02-26") for s in slots]
            self.assertEqual(compare(later, 3000)["selected_slot"], "Standard")
