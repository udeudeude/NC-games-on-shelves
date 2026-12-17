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

    def test_html_document_has_one_script_and_no_trailing_garbage(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        # The browser can silently render duplicated JavaScript as body text
        # when it appears after the first </html>; a syntax check alone misses it.
        self.assertEqual(html.count("<script>"), 1)
        self.assertEqual(html.count("</script>"), 1)
        self.assertEqual(html.count("</body>"), 1)
        self.assertEqual(html.count("</html>"), 1)
        self.assertTrue(html.rstrip().endswith("</body></html>"))
        self.assertLess(html.index("</script>"), html.index("</body></html>"))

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

    def test_stock_evidence_and_expansion_dependencies(self):
        by_id = {g["id"]: g for g in GAMES}
        for slug in ("sandcastles", "beasts"):
            game = by_id[slug]
            self.assertTrue(any(r["name"] == "Pandasaurus Direct" for r in game["routes"]))
            self.assertTrue(game.get("warning"))
            self.assertGreaterEqual(len(game["stockEvidence"]), 2)
            self.assertEqual({s["checked"] for s in game["stockEvidence"]}, {"2026-12-16"})
            self.assertTrue(all(s["url"].startswith("https://") for s in game["stockEvidence"]))
        self.assertIn("Sold out", [s["status"] for s in by_id["sandcastles"]["stockEvidence"]])
        self.assertIn("In stock (500+)", [s["status"] for s in by_id["sandcastles"]["stockEvidence"]])
        self.assertEqual(by_id["beasts"]["status"], "publisher sold out")
        self.assertEqual(by_id["sandcastles"]["sku"], "PANSANDCORE")
        for slug in ("smug-owls-pompous", "smug-owls-poser"):
            game = by_id[slug]
            self.assertEqual(game["requiresBaseGame"], "Smug Owls")
            self.assertEqual(game["work"], by_id["smug-owls"]["work"])
            self.assertNotIn("listed", [r["certainty"] for r in game["routes"]])
            self.assertIn("smug-owls-card-game-", game["product"])
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for token in ('value="pandasaurus"', 'g.requiresBaseGame', 'g.stockEvidence',
                      'Dated availability reports (consumer or wholesale; not live dealer stock)', 'Requires'):
            self.assertIn(token, html)

    def test_asheville_games_do_not_infer_us_wholesale(self):
        by_id = {g["id"]: g for g in GAMES}
        self.assertGreaterEqual(len(GAMES), 28)
        for slug in ("ctrl", "freehand", "dulce"):
            g = by_id[slug]
            self.assertEqual(g["region"], "Asheville")
            self.assertEqual(g["designers"], ["Julio E. Nazario"])
            self.assertEqual(g["routes"], [])
            self.assertTrue(g.get("warning"))
        ctrl = by_id["ctrl"]
        self.assertEqual(ctrl["sku"], "PAN202007")
        self.assertIn("CANADIAN", ctrl["warning"])
        self.assertFalse(any(r["name"].startswith("Asmodee") for r in ctrl["routes"]))
        self.assertEqual(by_id["freehand"]["msrp"], 24.99)
        self.assertEqual(by_id["dulce"]["msrp"], 39.99)
        self.assertNotIn("championland", by_id,
                         "Digital-only listing must not become a US shelf-ordering claim")

    def test_charlotte_publisher_and_wholesale_filter_integrity(self):
        by_id = {g["id"]: g for g in GAMES}
        dabble = by_id["dabble"]
        self.assertEqual(dabble["publisher"], "INI, LLC")
        self.assertEqual(dabble["age"], 8)
        self.assertEqual(dabble["players"], [2, 4])
        self.assertEqual(dabble["connection"], "publisher-location-unresolved")
        self.assertTrue(any("Charlotte" in s for s in (dabble["region"], dabble["regionBasis"])))
        self.assertTrue(dabble.get("warning"))
        self.assertIn("Potomac", dabble["regionBasis"])
        self.assertTrue(any(r["name"] == "Faire (Ideas Never Implemented)" and
                            r["certainty"] == "listed" for r in dabble["routes"]))
        self.assertTrue(all(r["certainty"] != "listed" for r in dabble["routes"]
                            if r["name"] == "INI Wholesale"),
                        "A general wholesale signup is not a title-level listing")
        ctrl = by_id["ctrl"]
        self.assertEqual(ctrl["routes"], [], "Historical Alliance catalog is not current distribution")
        self.assertIn("2021", ctrl["warning"])
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('value="listing"', html)
        self.assertIn('const hasTitleListing=', html)
        self.assertIn('if(choice==="listing")return hasTitleListing(g)', html)
        self.assertIn('if(choice==="none")return !hasTitleListing(g)', html)
        self.assertIn('!r.type.toLowerCase().includes("inquiry")', html)
        self.assertIn("Any supplier lead, including inquiries", html)
        self.assertIn("publisher-location-unresolved", html)
        self.assertIn("otherRetailProducts", html)
        self.assertEqual(dabble["alternateRetailProducts"][0]["item"], "26120")
        self.assertEqual(dabble["alternateRetailProducts"][0]["msrp"], 29.99)
        self.assertEqual(dabble["alternateRetailProducts"][0]["upc"], "093514261203")
        self.assertEqual(dabble["alternateRetailProducts"][0]["casePack"], 6)
        self.assertIn("2026", dabble["alternateRetailProducts"][0]["status"])
        self.assertIn("const evidence=", html)
        self.assertIn("otherRetailProducts+evidence", html)
        self.assertIn("Manufacturer catalog evidence", html)
        self.assertFalse(any(r["name"] == "PlayMonster" for r in dabble["routes"]),
                         "A retail product entry does not establish wholesale inventory")

    def test_shortlist_printing_not_limited_by_active_filters(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('printing?games.filter(g=>chosen.has(g.id))', html)
        self.assertIn("window.addEventListener('afterprint',restoreAfterPrint)", html)
        self.assertIn("[hidden]{display:none!important}", html)
        self.assertIn('requestAnimationFrame(()=>window.print())', html)
        self.assertNotIn('Some selected games are hidden by current filters', html)

    def test_new_acd_title_and_us_trade_catalog(self):
        by_id = {g["id"]: g for g in GAMES}
        books = by_id["a-place-for-all-my-books"]
        self.assertEqual(books["designers"], ["Alex Cutler", "Mike Mihealsick"])
        self.assertEqual(books["sku"], "SND1025")
        self.assertEqual(books["msrp"], 44.99)
        self.assertEqual(books["age"], 10)
        self.assertTrue(any(r["name"] == "ACD Distribution" and r["certainty"] == "listed"
                            and "/a-place-for-all-my-books/" in r["url"]
                            for r in books["routes"]))
        for slug, code, case_size in (("chomp", "GMECH", 24),
                                     ("message-from-stars", "GME-MFS", 12)):
            game = by_id[slug]
            self.assertEqual(game["sku"], code)
            self.assertTrue(any(r["name"] == "Asmodee USA" and
                                r["certainty"] == "listed" and
                                r["url"] == "https://www.asmodeena.com/ActiveCatalog.pdf"
                                for r in game["routes"]))
            self.assertIn("stock", game["warning"].lower())
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('value="asmodee"', html)
        self.assertIn('if(choice==="asmodee")', html)
        self.assertIn('r.name==="Allplay Wholesale" || r.name==="Allplay"', html)

    def test_wholesale_links_exclude_unverified_lookalike_domain(self):
        for game in GAMES:
            for route in game["routes"]:
                self.assertNotIn("gtsdistribution.store", route["url"])
            for source in game["sources"]:
                self.assertNotIn("gtsdistribution.store", source)

    def test_flyer_excludes_geographically_unresolved_publishers(self):
        source = (ROOT / "scripts/build_flyer.py").read_text(encoding="utf-8")
        self.assertIn('"a-place-for-all-my-books"', source)
        ids_block = source.split("IDS = [", 1)[1].split("]", 1)[0]
        self.assertNotIn('"tsuro"', ids_block)
        self.assertNotIn("Calliope publishes a Spindale mailing address", source)

    def test_asheville_chapter_buyer_routes_and_identifiers(self):
        by_id = {g["id"]: g for g in GAMES}
        bull = by_id["bullseye"]
        self.assertEqual(bull["sku"], "TFC50000")
        self.assertEqual(bull["upc"], "850037822331")
        self.assertEqual(bull["msrp"], 25)
        self.assertEqual(bull["region"], "Asheville chapter")
        self.assertTrue(any(r["name"] == "Faire (25th Century Games)" and r["certainty"] == "listed"
                            and r["url"].endswith("/p_3yk8t299a9") for r in bull["routes"]))
        self.assertTrue(all(r["certainty"] != "listed" for r in bull["routes"]
                            if "Direct" in r["name"]))
        smug = by_id["smug-owls"]
        self.assertTrue(any(r["name"] == "Faire (Runaway Parade)" and r["certainty"] == "listed"
                            for r in smug["routes"]))
        self.assertNotIn("listed", [r["certainty"] for r in by_id["smug-owls-pompous"]["routes"]])
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Barcode / UPC", html)
        self.assertIn("g.upc??'Unverified'", html)

    def test_calliope_edition_specific_wholesale_codes(self):
        by_id = {g["id"]: g for g in GAMES}
        red, purple = by_id["roll-for-it-red"], by_id["roll-for-it-purple"]
        self.assertEqual((red["work"], purple["work"]), ("roll-for-it", "roll-for-it"))
        self.assertEqual((red["sku"], purple["sku"]), ("CLP123", "CLP125"))
        for game, suffix, publisher_code in (
            (red, "p_5awfundstr", "CLP123Red"),
            (purple, "p_6b8kdywpkf", "CLP125Purple"),
        ):
            self.assertEqual(game["connection"], "publisher-postal",
                             "A Spindale postbox is not a verified NC headquarters")
            self.assertEqual(game["players"], [2, 4],
                             "Each standalone edition is for up to four, not eight")
            self.assertTrue(any(r["certainty"] == "listed" and r["url"].endswith(suffix)
                                for r in game["routes"]))
            self.assertIn(publisher_code, game["warning"])
            self.assertIn("https://www.faire.com/brand/", game["sources"][1])
        self.assertEqual(by_id["tsuro-anniversary"]["work"], by_id["tsuro"]["work"])

    def test_asmod_2026_reverse_supplier_match_and_stock_guard(self):
        by_id = {g["id"]: g for g in GAMES}
        self.assertGreaterEqual(len(GAMES), 31)
        pinball = by_id["boxtop-pinball-haunted-house"]
        wolves = by_id["the-wolves"]
        self.assertEqual(pinball["designers"], ["Zachary Connelly", "Alex Cutler"])
        self.assertIn("Wake Forest", pinball["region"])
        self.assertEqual((pinball["sku"], pinball["upc"], pinball["msrp"]),
                         ("PANBTPHH", "850059057070", 29.95))
        self.assertEqual((wolves["sku"], wolves["upc"], wolves["msrp"]),
                         ("PAN202203", "850029278658", 49.95))
        self.assertEqual(wolves["region"], "Triangle chapter")
        for game, case_pack in ((pinball, "4 per case"), (wolves, "6 per case")):
            routes = [r for r in game["routes"] if r["name"] == "Asmodee USA"]
            self.assertEqual(len(routes), 1)
            self.assertEqual(routes[0]["certainty"], "listed")
            self.assertIn("2026-12-17", routes[0]["type"])
            self.assertEqual(routes[0]["url"], "https://www.asmodeena.com/ActiveCatalog.pdf")
            self.assertIn(case_pack, routes[0]["type"])
            self.assertEqual(game["status"], "publisher sold out",
                             "Buyer starter shelf must exclude documented publisher sellouts")
            self.assertIn("stock", game["warning"].lower())
        self.assertEqual(pinball["awards"][0]["result"], "Nominee")
        self.assertEqual(pinball["awards"][0]["year"], 2024)
        self.assertIn("boardgamequest.com/2024-board-game-award-nominees",
                      pinball["awards"][0]["source"])
        self.assertTrue(any(s["checked"] == "2026-12-17" and
                            "Sold out" in s["status"] for s in pinball["stockEvidence"]))
        self.assertTrue(any(r["name"] == "Pandasaurus Direct" and
                            "boxtop-pinball-haunted-house" in r["url"] for r in pinball["routes"]))
        self.assertNotIn("dont-skip-leg-day", by_id,
                         "Older, absent supplier-list titles remain research leads")

    def test_catalog_review_date_not_hard_coded(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="inline-updated"', html)
        self.assertIn("'inline-updated').textContent=data.researchedOn", html)
        self.assertNotIn("Research checked December 16, 2026.", html)
        self.assertEqual(CATALOG["researchedOn"], "2026-12-17")

    def test_shareable_shelf_links_and_clipboard_fallback(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for text in ('id="share"', 'id="shareLink"', 'restoreSharedShelf();render()',
                     'allowed.has(id)', 'clearShareResult();render()',
                     'current supplier inventory', 'Automatic copying was blocked'):
            self.assertIn(text, html)

    def test_origins_award_uses_academy_primary_document(self):
        smug = next(g for g in GAMES if g["id"] == "smug-owls")
        origins = next(a for a in smug["awards"] if a["name"] == "Origins Awards")
        self.assertEqual((origins["year"], origins["result"]), (2023, "Winner"))
        self.assertIn("2023%2BORIGINS%2BAWARD%2BWINNERS.pdf", origins["source"])

    def test_public_pdf_and_safe_publish_workflow(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        workflow = (ROOT / ".github/workflows/verify.yml").read_text(encoding="utf-8")
        flyer_source = (ROOT / "scripts/build_flyer.py").read_text(encoding="utf-8")
        self.assertIn("https://raw.githubusercontent.com/udeudeude/NC-games-on-shelves/main/flyer/NC-Games-On-Shelves.pdf", html)
        self.assertIn('invariant=1', flyer_source)
        self.assertIn('publish-retailer-artifacts:', workflow)
        self.assertIn('dist/NC-Games-On-Shelves-Offline.html', workflow)
        self.assertIn('node tests/standalone-smoke.mjs', workflow)
        self.assertIn('needs: validate', workflow)
        self.assertIn("github.event_name == 'push'", workflow)
        self.assertIn('contents: write', workflow)
        self.assertIn('git diff --cached --quiet', workflow)
        self.assertIn('git fetch -q origin main', workflow)
        self.assertIn('git rev-parse origin/main', workflow)
        self.assertIn('if ! git push origin HEAD:main; then', workflow)

    def test_current_asmodee_us_trade_routes_and_buyer_warnings(self):
        by_id = {g["id"]: g for g in GAMES}
        cases = {
            "critter-kitchen": ("CA05-GAMS-EN", "5905965251168", 44.99, "5 per case", 40),
            "sandcastles": ("PANSANDCORE", "850059057483", 24.95, "6 per case", 43),
            "beasts": ("PANBEASTCORE", "850059057346", 17.95, "6 per case", 43),
        }
        for ident, (sku, upc, msrp, case, _page) in cases.items():
            g = by_id[ident]
            self.assertEqual((g["sku"], g["upc"], g["msrp"]), (sku, upc, msrp))
            routes = [r for r in g["routes"] if r["name"] == "Asmodee USA"]
            self.assertEqual(len(routes), 1, ident)
            self.assertEqual(routes[0]["certainty"], "listed")
            self.assertIn("active trade catalog", routes[0]["type"])
            self.assertIn(case, routes[0]["type"])
            self.assertEqual(routes[0]["url"], "https://www.asmodeena.com/ActiveCatalog.pdf")
            self.assertIn("stock", g["warning"].lower(), ident)
            self.assertIn("https://www.asmodeena.com/ActiveCatalog.pdf", g["sources"])
        kitchen = by_id["critter-kitchen"]
        self.assertEqual(kitchen["designers"], ["Alex Cutler", "Peter C. Hayward"],
                         "Do not erase the non-NC co-designer when marketing NC ties")
        self.assertIn("Wake Forest", kitchen["regionBasis"])
        self.assertIn("residence has not been verified", kitchen["regionBasis"])
        self.assertEqual(kitchen["publisher"], "Cardboard Alchemy",
                         "The US trade-catalog studio Lucky Duck is not the original publisher")
        self.assertEqual(kitchen["status"], "published",
                         "Consumer sold-out status is not conclusive trade inventory")
        self.assertTrue(any("Sold out" in x["status"] and "consumer" in x["channel"]
                            for x in kitchen["stockEvidence"]))
        self.assertIn("PCBA", kitchen["warning"])
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("awardHtml+requires+warn+routeHtml", html,
                      "Caveats should precede supplier links in retailer cards")
        self.assertIn("$19.95", by_id["sandcastles"]["warning"])
        self.assertEqual(by_id["beasts"]["status"], "publisher sold out")

    def test_dulce_historical_wholesale_is_not_active(self):
        by_id = {g["id"]: g for g in GAMES}
        dulce = by_id["dulce"]
        self.assertEqual(dulce["sku"], "SGDLC1")
        self.assertEqual(dulce["routes"], [],
                         "A 2022 PHD preorder does not establish 2026 US supply")
        self.assertIn("August 16, 2022", dulce["warning"])
        self.assertIn("September 7, 2022", dulce["warning"])
        self.assertIn("NOT current inventory", dulce["warning"])
        self.assertIn("https://www.phdgames.com/2022/08/16/psi-september-7-releases/",
                      dulce["sources"])
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for marker in ('id="inquiry"', 'id="inquirySupplier"',
                       'id="inquiryText"', 'id="copyInquiry"',
                       'function inquiryMessage(supplier)', 'inquiryLeads(supplier)',
                       'Draft only.', 'NOT a purchase order'):
            self.assertIn(marker, html)

    def test_flyer_ids_exist(self):
        source = (ROOT / "scripts/build_flyer.py").read_text(encoding="utf-8")
        for ident in ("smug-owls", "sky-5", "dont-botch-broccoli",
                      "mountain-goats-legacy", "off-with-their-heads", "a-place-for-all-my-books"):
            self.assertIn(ident, source)
            self.assertIn(ident, {g["id"] for g in GAMES})


if __name__ == "__main__":
    unittest.main()
