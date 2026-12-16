"""Offline acceptance tests for the curated retailer catalog and print generator."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
GAMES = CATALOG["games"]


class CatalogTests(unittest.TestCase):
    def test_unique_ids_and_required_fields(self):
        self.assertEqual(len({g["id"] for g in GAMES}), len(GAMES))
        for g in GAMES:
            for field in ("id", "name", "designers", "publisher", "product", "sources", "regionBasis", "status"):
                self.assertTrue(g[field], (g["id"], field))
            self.assertTrue(g["product"].startswith("https://"))
            self.assertTrue(all(s.startswith("https://") for s in g["sources"]))

    def test_age_player_time_and_price_fields(self):
        for g in GAMES:
            self.assertTrue(g["age"] is None or (isinstance(g["age"], int) and g["age"] >= 0))
            self.assertEqual(len(g["players"]), 2)
            self.assertTrue(all(n is None or isinstance(n, int) for n in g["players"]))
            self.assertEqual(len(g["minutes"]), 2)
            self.assertTrue(g["msrp"] is None or g["msrp"] > 0)

    def test_routes_are_documented_not_stock_assertions(self):
        for g in GAMES:
            for route in g["routes"]:
                self.assertTrue(route["name"] and route["type"] and route["certainty"])
                self.assertTrue(route["url"].startswith("https://"))
                self.assertNotIn("in stock", route["certainty"].lower())

    def test_chapter_vs_postal_location(self):
        for g in GAMES:
            if g["connection"] == "publisher-postal":
                self.assertIn("unresolved", g["region"])
                self.assertTrue(g.get("warning") or "NC" in g["regionBasis"])
        by_id = {g["id"]: g for g in GAMES}
        self.assertIn("Grace Kendall", by_id["sky-5"]["designers"])
        self.assertEqual(by_id["tsuro"]["work"], by_id["tsuro-anniversary"]["work"])
        self.assertNotEqual(by_id["tsuro"]["sku"], by_id["tsuro-anniversary"]["sku"])

    def test_buyer_filters_in_html(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for text in ('id="query"', 'id="region"', 'id="age"', 'id="route"',
                     'id="includeUnavailable"', 'data/catalog.json', 'aria-live', 'window.print()'):
            self.assertIn(text, html)

    def test_distinct_nc_publishers_and_distribution(self):
        by_id = {g["id"]: g for g in GAMES}
        self.assertEqual(by_id["mantis-falls"]["connection"], "nc-publisher")
        self.assertEqual(by_id["spirits-of-christmas"]["status"], "publisher sold out")
        for slug in ("sky-5", "off-with-their-heads"):
            self.assertTrue(any(r["name"] == "ACD Distribution" and r["certainty"] == "listed"
                                for r in by_id[slug]["routes"]))
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('value="acd"', html)
        self.assertIn('g.connection==="nc-publisher"', html)

    def test_flyer_ids_exist(self):
        source = (ROOT / "scripts/build_flyer.py").read_text(encoding="utf-8")
        for ident in ("smug-owls", "sky-5", "dont-botch-broccoli",
                      "mountain-goats-legacy", "off-with-their-heads", "tsuro"):
            self.assertIn(ident, source)
            self.assertIn(ident, {g["id"] for g in GAMES})


if __name__ == "__main__":
    unittest.main()
