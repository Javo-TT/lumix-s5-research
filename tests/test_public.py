import hashlib
from pathlib import Path
import tempfile
import unittest

import atlas
from experiments import Event, row_offsets, visible_draws


class AtlasTests(unittest.TestCase):
    def setUp(self):
        self.data = atlas.load()

    def test_published_index(self):
        atlas.validate(self.data)
        self.assertEqual(len(self.data["chapters"]), 14)
        self.assertEqual(atlas.render(self.data), (atlas.ROOT / "docs/ATLAS.md").read_text(encoding="utf-8"))

    def test_control_is_required(self):
        self.data["chapters"][0]["control"] = " "
        with self.assertRaises(ValueError):
            atlas.validate(self.data)

    def test_inventory_must_balance(self):
        self.data["inventory"]["open"] += 1
        with self.assertRaises(ValueError):
            atlas.validate(self.data)

    def test_duplicate_chapter(self):
        self.data["chapters"][0]["id"] = "F25"
        with self.assertRaises(ValueError):
            atlas.validate(self.data)

    def test_duplicate_reference(self):
        self.data["chapters"][1]["evidence"] = ["E0055", "E0055"]
        with self.assertRaises(ValueError):
            atlas.validate(self.data)

    def test_query_by_evidence_or_term(self):
        for term in ("e0159", "F31", "REMOTE PREVIEW"):
            self.assertIn("F31", {r["id"] for r in atlas.search(self.data, term)})
        self.assertEqual(list(atlas.search(self.data, "unlisted topic")), [])

    def test_checksum_is_read_only(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "sample"
            payload = b"synthetic" * 140000
            p.write_bytes(payload)
            self.assertTrue(atlas.fingerprint(p, hashlib.sha256(payload).hexdigest()))
            self.assertFalse(atlas.fingerprint(p, self.data["container_sha256"]))
            self.assertEqual(p.read_bytes(), payload)
            with self.assertRaises(ValueError):
                atlas.fingerprint(p.parent, "0" * 64)


class Exercises(unittest.TestCase):
    def test_later_overlay_is_excluded(self):
        events = [Event(1871, "draw"), Event(1889, "picture"), Event(1905, "draw")]
        self.assertEqual(visible_draws(events, 1889), (1871,))
        self.assertEqual(visible_draws(events, 1905), (1871, 1905))

    def test_same_tick_and_empty_window(self):
        events = [Event(9, "draw"), Event(9, "draw")]
        self.assertEqual(visible_draws(events, 8), ())
        self.assertEqual(visible_draws(events, 9), (9, 9))

    def test_restore_windows_must_be_separate(self):
        with self.assertRaises(ValueError):
            visible_draws([Event(1905, "draw"), Event(1725, "restore")], 1889)

    def test_relative_offsets(self):
        self.assertEqual(row_offsets(320, 3), (0, 320, 640))
        self.assertEqual(row_offsets(1280, 3), (0, 1280, 2560))
        self.assertEqual(row_offsets(384, 2), (0, 384))
        with self.assertRaises(ValueError):
            row_offsets(0, 3)
