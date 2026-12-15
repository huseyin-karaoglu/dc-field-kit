import re
import unittest
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent.parent


class KitTest(unittest.TestCase):
    def test_fifty_documents(self):
        docs = [d for d in (build.parse(p, []) for p in sorted(build.SRC.glob("*.md"))) if d]
        self.assertGreaterEqual(len(docs), 50)

    def test_unique_ids(self):
        ids = [p.stem for p in build.SRC.glob("*.md")]
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_headings_and_steps(self):
        errors = []
        for p in sorted(build.SRC.glob("*.md")):
            doc = build.parse(p, errors)
            self.assertIsNotNone(doc, f"{p.name} ayrıştırılamadı")
            for h in build.HEADINGS:
                self.assertIn(h, doc["sections"], f"{p.name}: {h} yok")
            self.assertGreaterEqual(len(doc["steps"]), build.MIN_STEPS, p.name)
        self.assertEqual(errors, [])

    def test_build_outputs_index_and_pages(self):
        rc = build.build()
        self.assertEqual(rc, 0)
        index = (build.OUT / "index.html").read_text(encoding="utf-8")
        links = sorted(set(re.findall(r'href="([a-z0-9-]+)\.html"', index)) - {"sim"})
        self.assertEqual(len(links), 50)  # harita/hero tekrarları tekilleştirilir
        self.assertTrue((build.OUT / "sim.html").exists(), "sim.html kopyalanmadı")
        for link in links[:5]:
            page = (build.OUT / f"{link}.html").read_text(encoding="utf-8")
            self.assertIn("Amaç", page)
            self.assertIn("Kabul kanıtı", page)

    def test_validation_catches_missing_section(self):
        import tempfile

        errors = []
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / "eksik.md"
            tmp.write_text("# Eksik\n\n## Amaç\nx\n", encoding="utf-8")
            self.assertIsNone(build.parse(tmp, errors))
            self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
