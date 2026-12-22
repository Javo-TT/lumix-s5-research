from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Documentation(unittest.TestCase):
    def test_internal_links(self):
        for file in ROOT.rglob("*.md"):
            if any(part in {"private", "work", ".venv", ".git"} for part in file.parts):
                continue
            for ref in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                if ref.startswith("https://"):
                    continue
                with self.subTest(page=file.name, link=ref):
                    name, _, anchor = ref.partition("#")
                    target = (file.parent / name).resolve() if name else file
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.is_file())
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                        self.assertIn(anchor, [h.lower().replace(" ", "-") for h in headings])

    def test_examples_are_local(self):
        for file in ["atlas.py", "experiments.py", "look_compare.py"]:
            text = (ROOT / file).read_text(encoding="utf-8")
            self.assertNotIn("https://", text)
