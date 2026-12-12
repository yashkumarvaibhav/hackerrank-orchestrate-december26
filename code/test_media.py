import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from evidence import Catalog
from media_index import BUNDLED, FIELDS, index, inventory, lookup, observe
from providers import Client, META


class MediaTests(unittest.TestCase):
    def test_portable_index_and_no_new_calls(self):
        assets = inventory(Catalog())
        data = json.loads(BUNDLED.read_text(encoding="utf-8"))
        self.assertEqual(set(data["assets"]), set(assets))
        self.assertEqual(data["paths"], {p:k for k,a in assets.items() for p in a["paths"]})
        for record in data["assets"].values():
            obs = record["observation"]
            self.assertTrue(all(isinstance(obs[key], str) for key in FIELDS))
            if record["mode"] != "image":
                start = 0
                self.assertTrue(obs["segments"])
                for segment in obs["segments"]:
                    self.assertEqual(segment["start_ms"], start)
                    self.assertGreater(segment["end_ms"], start)
                    self.assertTrue(segment["on_screen"])
                    start = segment["end_ms"]
        with tempfile.TemporaryDirectory() as tmp, patch("providers.Client.complete") as call:
            summary = index(Client([META], offline=True), Path(tmp))
            self.assertEqual(summary["new_calls"], 0)
            call.assert_not_called()
            self.assertEqual((summary["paths"], summary["indexed"]), (88,84))
            video = next(p for p in data["paths"] if "scheduled-pickup" in p)
            segments = lookup(video, 3000, 4000, Path(tmp))["segments"]
            self.assertTrue(segments)
            for scene in segments:
                self.assertIn("phone", scene["on_screen"].lower())
                self.assertIn("Order ahead in the app", scene["on_screen"])

    def test_frame_fallback_uses_original_boundaries(self):
        client = Client([META], offline=True)
        client.keys["META_MODEL_API_KEY"] = "fixture-only"
        response = dict.fromkeys(FIELDS, "test")
        response["scenes"] = {"0":"opening","1700":"product"}
        with tempfile.TemporaryDirectory() as tmp, patch("media_index.ranges",
                return_value=[(0,1700),(1700,3000)]), patch("media_index.frame",
                return_value=b"jpeg") as frame, patch.object(client, "complete",
                side_effect=[None, json.dumps(response)]):
            root = Path(tmp)
            (root / "test.mp4").write_bytes(b"fixture")
            _, record = observe(client, root, root, "hash", {"paths":["test.mp4"],"bounds":{1700}})
            self.assertEqual(record["mode"], "frames")
            self.assertEqual([c.args[1] for c in frame.call_args_list], [0,850,1700,2350])
