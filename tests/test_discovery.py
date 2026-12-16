"""Checks for the GDofNC discovery ledger; not claims of live inventory."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "research/gdofnc-published-upcoming.tsv").open(
            encoding="utf-8", newline=""
        ) as f:
            cls.rows = list(csv.DictReader(f, delimiter="\t"))

    def test_registry_is_substantial_and_unique(self):
        self.assertGreaterEqual(len(self.rows), 100)
        titles = [r["title"].casefold() for r in self.rows]
        self.assertEqual(len(set(titles)), len(titles))
        self.assertGreaterEqual(sum(r["gdofnc_stage"] == "published" for r in self.rows), 75)
        self.assertTrue(all(r["gdofnc_stage"] in {"published", "upcoming"} for r in self.rows))

    def test_every_lead_has_provenance(self):
        for r in self.rows:
            self.assertTrue(r["title"] and r["designers_as_listed"], r)
            self.assertEqual(r["source_url"], "https://gdofnc.herokuapp.com/games")
            self.assertEqual(r["captured_date"], "2026-12-16")

    def test_retail_catalog_is_separate_from_unverified_leads(self):
        games = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))["games"]
        titles = {g["name"].casefold() for g in games}
        self.assertIn("smug owls", titles)
        self.assertIn("art society", titles)
        self.assertNotIn("smug owls: smut owls", titles)

    def test_coverage_report_generated_from_data(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            from report_coverage import make_report
            report = make_report()
        finally:
            sys.path.pop(0)
        self.assertIn("105", report)
        self.assertIn("## Asheville-linked leads to research next", report)
        self.assertIn("Smut Owls", report)
        self.assertIn("not current-stock", report)


if __name__ == "__main__":
    unittest.main()
