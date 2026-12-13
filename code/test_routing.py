"""Verify instruction routing, edit evidence and native zoom without provider calls."""

import json
import struct
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from evidence import Catalog, requests
from inspection import (Question, ReadPlan, Region, assets, audit_tools, check_region, enlarge,
                        inspect_media, observations, second_ad, zoom_if_needed)
from intent import validate_routing
from providers import Client, META
from spec import Cue, RequestIntent, Requirement, decode
from writer import check_visual_change, creative_items


class RoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.batch = {r["case_id"]: r for r in requests()}

    def test_typed_requests_validate_source_and_quote(self):
        e = self.catalog.packet(self.batch["case_160"])
        cue = Cue(e.request["question"][:24])
        routing = RequestIntent(cue, None, None, None, None)
        validate_routing(e, routing)
        with self.assertRaises(ValueError):
            decode(RequestIntent, dict(asdict(routing), engagement_target=True))
        with self.assertRaises(ValueError):
            validate_routing(e, RequestIntent(None, Requirement("wrong", cue.quote), None, None, None))

    def test_ordinal_uses_mention_order_even_with_repetition(self):
        e = self.catalog.packet(self.batch["case_333"])
        e.request = dict(e.request, question="Use ad_72, ad_72 and ad_71. Test the latter.")
        self.assertEqual(second_ad(e, RequestIntent(None, None, None, Cue("Test the latter"), None)), "ad_71")

    def test_visual_edit_requires_inspected_base_window(self):
        facts = dict(ads={"ad_1": {"origin": "campaign"}}, _windows={"ad_1": {"00:00–00:01": "Portrait"}})
        edit = dict(ad_variant_id="ad_1", source_id="ad_1", element="framing",
                    reference="00:00–00:01", proposed_change="Tighten framing in the opening shot")
        self.assertEqual(creative_items(dict(creative=[edit]), facts), [edit])
        for bad in (dict(reference="00:00–00:02"), dict(proposed_change="Add copy before the shot")):
            with self.assertRaises(ValueError):
                creative_items(dict(creative=[dict(edit, **bad)]), facts)
        with self.assertRaises(ValueError):
            check_visual_change(edit["proposed_change"], ["all footage"])

    def test_exhausted_writer_does_not_substitute_copy(self):
        from spec import default_spec
        from solver import solve
        from writer import packet, template

        e = self.catalog.packet(self.batch["case_320"])
        spec = default_spec(e)
        facts = packet(e, spec, solve(e, spec))
        fallback = template(dict(facts, _proposal="test", _windows={"ad_118": {"00:00–00:01": "A shot"}}))
        self.assertFalse(fallback["comparisons"])
        self.assertIn("Defer the video comparison", fallback["rationale"])

    def test_ambiguous_still_supports_a_device_only(self):
        from intent import validate_display_claim

        values = {"asset1.inspection1": "Dark device, rear vs screen unclear"}
        validate_display_claim(values, "Keep the person holding the phone visible")
        for claim in ("Keep the screen visible", "The phone screen is dark"):
            with self.assertRaises(ValueError):
                validate_display_claim(values, claim)

    def test_native_crop_bounds_and_replay(self):
        e = self.catalog.packet(self.batch["case_456"])
        items = assets(e)
        name = next(iter(items))
        r = Region("central heading", "Menu", "blurry", 25, 25, 75, 75)
        for bad in (dict(left=75), dict(top=-1), dict(right=101)):
            with self.assertRaises(ValueError):
                check_region(ReadPlan(Region(**dict(asdict(r), **bad))))
        trace = dict(calls=[], validation_errors=[], repair_retries=0)
        replies = [(json.dumps(x), {}) for x in [
            {"answer": "Menu, blurry"}, {"region": asdict(r)}, {"answer": "Legible heading"}]]
        with tempfile.TemporaryDirectory() as tmp, patch("providers.post", side_effect=replies) as post:
            client = Client([META], Path(tmp), offline=True)
            client.keys["META_MODEL_API_KEY"] = "fixture"
            inspect_media(client, trace, Question(name, "Read any heading.", 9147, 10789), items[name])
            self.assertTrue(zoom_if_needed(client, trace, items, None))
            self.assertFalse(zoom_if_needed(client, trace, items, None))
            self.assertEqual(len(trace["tools"]), 2)
            self.assertEqual(trace["tools"][0]["frames_ms"], trace["tools"][1]["frames_ms"])
            import base64
            def pixels(i):
                content = post.call_args_list[i].args[2]["messages"][0]["content"]
                return base64.b64decode(content[2]["image_url"]["url"].split(",")[1])
            self.assertEqual(enlarge(pixels(0), r), pixels(2))
            self.assertGreater(struct.unpack(">II", pixels(2)[16:24])[0],
                               struct.unpack(">II", pixels(0)[16:24])[0])
            spec = SimpleNamespace(observations=observations(trace))
            audit_tools(e, spec, trace, None)
            trace["tools"][1]["zoom"]["left"] += 1
            with self.assertRaises(ValueError):
                audit_tools(e, spec, trace, None)
