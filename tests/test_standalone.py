"""Verify a deterministic self-contained catalog generated from repository sources."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.build_standalone import ROOT,OUTPUT,render

class StandaloneTests(unittest.TestCase):
    def test_offline_snapshot(self):
        expected=render((ROOT/"index.html").read_text(encoding="utf-8"),
                        (ROOT/"data/catalog.json").read_text(encoding="utf-8"))
        self.assertIn('data-catalog-mode="offline"',expected)
        self.assertEqual(expected.count("<script>"),1)
        self.assertNotIn("fetch('./data/catalog.json')",expected)
        self.assertTrue(expected.rstrip().endswith("</body></html>"))
        if OUTPUT.exists():
            self.assertEqual(OUTPUT.read_text(encoding="utf-8"),expected)
