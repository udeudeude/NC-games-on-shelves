# Session log

## 2026-12-16 — First research and working prototype

### Delivered to the repository
- Created a structured [19-edition catalog](../data/catalog.json), with GDofNC discovery, designer and publisher relationships, age/player/time details, published versus sold-out/upcoming statuses, sourcing evidence, and manufacturer/wholesale links. Twelve records have documented ordering routes; **these are not live-stock claims**.
- Independently corroborated How to Steam Broccoli's Cary, NC presence, and documented GDofNC Asheville-area designers Mike Belsole, Julio E. Nazario, and Quentin Burleson.
- Corrected a significant potential misclassification: Calliope Games has a Spindale, NC postal address, but Faire identifies Redmond, WA. It remains an unresolved publisher-location lead, not an asserted North Carolina headquarters.
- Verified **individual ACD Distribution catalog entries** for Sky 5 (SKU DCGSKY01000) and Off With Their Heads! (SKU DCGOWTH01000); the [Druid City Games manufacturer listing](https://www.acdd.com/manufacturers/druid-city-games/) shows both. This is a more commercially useful result than an inferred publisher-level distributor relationship. They also appear in Allplay's wholesale listings. Supplier stock still needs confirmation.
- Built a mobile-responsive [catalog website](../index.html) that filters by supplier (ACD, Allplay, Faire, direct publisher inquiry), region, age, text, and availability, with evidence links, warnings, and printable shortlist.
- Built a reproducible [one-page PDF generator](../scripts/build_flyer.py) for a six-game retailer handout. Added prices, product codes, game descriptions and visible wholesale site addresses after visual review.
- Added [catalog unit tests](../tests/test_catalog.py) and a [GitHub Actions workflow](../.github/workflows/verify.yml) that automatically builds and checks the one-page PDF, and offers a downloadable artifact. The initial runs and revised output passed; reviewed a rendered PDF page and corrected content density and purchasing usability.
- Consolidated supplier, award, and location research with source URLs into [commercial leads](../research/2026-12-16-commercial-leads.md).
- Expanded beyond GDofNC with Distant Rabbit Games of Chapel Hill (Mantis Falls, listed on Faire) and Humble Bard Games of Statesville (Spirits of Christmas, sold out; unusually favorable publisher-direct wholesale program). The catalog explicitly distinguishes publisher-only NC ties from designer residence.

### Three adversarial review findings and fixes
1. **Retail buyer:** Merely listing wholesalers without existing-distributor overlap is inadequate. Located ACD's specific Sky 5 and Off With Their Heads! product codes; added ACD filter and ordering links.
2. **Reader:** The initial handout had empty card space and lacked information usable in printed form. Added MSRP, codes, concise descriptions, and visible wholesale domains.
3. **Domain specialist:** Mailing addresses and publisher relationships were in danger of being presented as geographic and inventory certainty. Introduced explicit Calliope qualification and distinct order-channel evidence.

### Current limitations
- Nineteen records are a deliberately small first cohort, not exhaustive GDofNC coverage.
- Stock levels, wholesale terms, and presence in individual retailers' accounts are unverified.
- App source is in GitHub but GitHub Pages hosting has not been confirmed activated.
- Retailer demo request and live PDF web download remain future features.
- The PDF generator outputs a tested PDF as a GitHub Actions artifact, not a committed static PDF file.

### Highest impact next session
1. Systematically enumerate GDofNC's **entire** published game list and member publishers, preserving discovery coverage and uncertainties.
2. Continue reverse-searching ACD, Alliance, GTS, and other actual distributor catalogs for game-level matches, starting with Bullseye, Art Society, and Tsuro.
3. Confirm region/location evidence for additional Western North Carolina games and resolve Calliope's operating headquarters if possible.
4. Once catalog depth is meaningful, implement supplier-aware retailer shelf assortments and production-grade static site hosting.

## 2026-12-16 — Systematic GDofNC coverage and research quality

### Committed
- Enumerated **105** published/upcoming entries as listed on [GDofNC's game index](https://gdofnc.herokuapp.com/games): **81 published**, **24 upcoming**. Added [source-dated TSV discovery inventory](../research/gdofnc-published-upcoming.tsv) and [generated coverage report](../research/gdofnc-coverage.md). The inventory is intentionally **separate** from the retailer catalog; it does not claim current stock, completed publishing, or confirmed distributor listings.
- Matched the existing 19-edition catalog against the discovery roster: **13 GDofNC titles represented**, **92 uncurated titles** (**69 historically published**, **23 upcoming**). This gives a measured research backlog rather than another short unsystematic list.
- Documented **12 Asheville-linked uncurated leads** including eleven GDofNC-listed published items and the upcoming *Coral Gardens*. Note that expansion products require separate suitability and purchasing checks.
- Added a reproducible [coverage script](../scripts/report_coverage.py), [discovery tests](../tests/test_discovery.py), and a workflow gate to detect a stale [coverage report](../research/gdofnc-coverage.md).
- Identified a **retail suitability trap**: *Smut Owls* expansion is **18+**, while *Poser Owls* and *Pompous Owls* are sold together as a family-friendly expansion option. Runaway Parade's Faire storefront lists expansion products, but per-pack wholesale ordering remains to be confirmed.
- Confirmed Calliope Faire seller currently advertises a **$90 minimum order**; this is a mutable supplier term, not an inventory guarantee or an answer to the unresolved location question.

### Adversarial review
1. **Retail buyer:** A roster of 'published' games is not a useful order sheet. Kept 105 leads apart from the vetted retailer catalog, with explicit 92-title research backlog.
2. **Reader:** No clear sense of coverage versus aspiration. Added direct-match metrics and a generated, geographically prioritized report.
3. **Domain specialist:** Expansions and adult-only content could be wrongly recommended in toy shops. Documented the 18+ *Smut Owls* restriction and flagged expansion-specific validation before any retail listings.

### Next highest-value action
Research the eleven *published* Asheville-linked titles missing from the catalog first, emphasizing **actual distributor/publisher wholesale paths** and age suitability. In particular investigate *Ctrl*, *Championland*, *Freehand*, *Dulce*, and the *Smug Owls* family-friendly expansions. Maintain the distinction between a game's GDofNC publication stage and a retailer's ability to order it.


## 2026-12-16 — Wholesale contradiction investigation and four sourced additions

### Done
- Followed the highest-value wholesale lead: Pandasaurus now has a public [live first-party retailer order-form export](https://pandasaurusdirect.com/pages/catalog), including actual per-title SKU, barcodes, wholesale and retail prices, case pack, and status. The [wholesale program](https://pandasaurusdirect.com/) advertises approximately 50% of MSRP, cases, and free freight at $250. Terms are mutable.
- **Found a real stock-data contradiction:** for *Sandcastles*, the first-party export showed **In stock (500+)**, yet the [linked wholesale product page](https://pandasaurusdirect.com/products/sandcastles) said **Sold out** on the same date. The buyer catalog displays both dated source links and says immediate availability is unverified. The publisher's distribution partners ACD, Asmodee North America, and PHD are only **publisher-level** associations, not title-level claims.
- Added **Sandcastles** by Alex Cutler, whose [GDofNC profile](https://gdofnc.herokuapp.com/users/alex-cutler) explicitly identifies Wake Forest, North Carolina. Recorded first-party Pandasaurus Direct listing, SKU `PANSANDCORE`, MSRP $19.95, age 8+, 2–6 players, and conflicting stock snapshots.
- Added **Beasts** by GDofNC designer Clarence Simpson with a **publisher-sold-out/backordered** status. The [wholesale export](https://pandasaurusdirect.com/pages/catalog) showed SKU `PANBEASTCORE`, MSRP $17.95, case pack 6, backordered. The [wholesale product page](https://pandasaurusdirect.com/products/beasts) says 12+ and 2–6 players, while [consumer publisher listing](https://pandasaurusgames.com/products/beasts) says 8+ and 2–5 and [GDofNC](https://gdofnc.herokuapp.com/games/beasts) says 12+ and 2–5. The catalog uses conservative 12+ / 2–5 with explicit warning.
- Added individually sourced **Pompous Owls** and **Poser Owls** expansion products. Both are designed by Mike Belsole and Grace Kendall; both **require Smug Owls**. Individual consumer product pages verified on [Pompous](https://www.runawayparade.com/shop/p/smug-owls-card-game-pompous-owls-expansion) and [Poser](https://www.runawayparade.com/shop/p/smug-owls-card-game-poser-owls-expansion). The [Faire wholesale brand catalog](https://external.faire.com/brand/b_eds28822xu) lists expansions as a range, not individually proven wholesale packs. Kept purchasing route as inquiry/pack-specific unverified rather than claiming listed stock.
- App now includes **Pandasaurus Direct** supplier filtering, visible dated stock contradictions, and **expansion requires base game** information. Revised buyer-facing language so 'published' is not mistaken for 'in stock'.
- Updated [research note](../research/2026-12-16-wholesale-stock-conflicts.md), catalog tests, and generated GDofNC coverage. Catalog now holds **23 products**; **17** of 105 GDofNC discovery titles matched, **88** left to research (65 as-listed published, 23 upcoming).

### Adversarial review and repairs
1. **Retail buyer:** A supplier name with contradictory first-party stock widgets could cause a failed order. Exposed both sources and never claims live orderability.
2. **Reader:** Expansion products appeared eligible as standalone recommendations. Introduced `requiresBaseGame` and clear product-level warnings; adults-only Smut Owls remains excluded.
3. **Wholesale specialist:** Publisher-level distributor associations and conflicting age/player specs could be mistaken for title-level confirmation. Recorded source-specific observations, conservative Beasts specifications, and no inferred ACD/Asmodee/PHD listings.

### Next highest-value work
- Find additional **game-level ACD, Asmodee, and PHD purchasing records**, beginning with *Sandcastles*, *Beasts*, *Ctrl*, and *Art Society*. In particular, look for a supplier-confirmed *Ctrl* wholesale entry rather than treating consumer SKU `PAN202007` as evidence of distribution.
- Investigate **Championland: Track & Field**, **Freehand**, and **Dulce** for Asheville-designed family-friendly products, and verify retail age and current production.
- Test with an actual retailer's wholesaler accounts, then improve targeted shelf assortments.
- Confirm GitHub Pages hosting and add a visitor-visible print/PDF entry point when enabled.

## 2026-12-16 — Asheville commercial gaps and print-shortlist reliability

### Committed
- Added three **Asheville-based Julio E. Nazario designs** to the curated catalog: **Ctrl**, **Freehand**, and **Dulce**. Designer locality is verified from his self-description in the [GDofNC profile](https://gdofnc.herokuapp.com/users/julio-nazario), not inferred from chapter alone.
- Documented publisher-supported retail metadata: Ctrl **7+, 2–4, 15–30 minutes**, code **PAN202007** from [Asmodee Canada](https://shop.asmodee.ca/en/pandasaurus-games-canadian-exclusive/pan202007); Freehand **14+, 3–6, 25 minutes, $24.99** from [Indie Boards & Cards](https://indieboardsandcards.com/our-games/freehand/); Dulce **14+, 1–4, 30 minutes, $39.99** from [Stronghold](https://strongholdgames.com/our-games/dulce/).
- **Crucial territorial restriction:** Ctrl appears in Asmodee **Canada's** distributor catalog, not a proven US ordering program. Moreover the [Pandasaurus Direct US retailer export](https://pandasaurusdirect.com/pages/catalog) checked today does not list Ctrl. All three new catalog records therefore explicitly leave their US wholesale `routes` empty rather than inventing coverage. Consumer retail listings do not establish wholesale.
- Examined **Championland: Track & Field**. Button Shy sells a [print-and-play download](https://buttonshygames.itch.io/championland-track-field), not a shelf-ready game. A [historical physical product](https://www.nobleknight.com/P/2148103430/Championland---Track-and-Field) is listed out of print. Button Shy's [current hand-assembled game policy](https://buttonshygames.com/) says packaged products are labeled **14+**, whereas the downloadable game's game-age recommendation says **8+**. Kept it in the discovery roster rather than misrepresenting it as a readily purchasable retail SKU.
- Recorded all these source distinctions in [Asheville wholesale research](../research/2026-12-16-asheville-title-wholesale-gaps.md).
- Fixed the web catalog's **print selected games** behavior: selections hidden by active filters are now included in the print view, and the interactive view restores after printing. Also fixed an ID-specific `display:flex` rule that could override the shortlist's HTML `hidden` attribute.
- Added regression tests for the territorial distinction and print behavior.
- Catalog count **26 products**, with **20 of 105** GDofNC discovery titles represented and **85 not yet curated** (62 GDofNC-listed published; 23 upcoming).

### Adversarial review
1. **Buyer:** An Asmodee **Canada** item code should not become a US purchasing promise. Recorded it as source evidence only, with no wholesale route.
2. **Reader and interaction:** Printing a saved shortlist failed whenever a previously selected title was hidden by filters. Printing now uses saved IDs and restores the full interactive list afterward; corrected hidden-bar CSS too.
3. **Retail specialist:** Physical packaging age versus downloadable-play recommendation is material in toy stores. Flagged Button Shy's cross-edition 14+ / 8+ discrepancy and deferred Championland until a physical supply channel is verified.

### Next highest-value work
- Verify actual **US** title-level distributor offerings for Ctrl (UPC **854382007597**), Freehand (publisher's game; retailer SKU **IBCFHD1**), and Dulce (retailer code **SGDLC1**), with stock and territory checked separately.
- Prioritize regional designs that have current wholesale supply, not simply more as-listed published titles.
- Confirm GitHub Pages hosting, then test printing the shortlist in actual mobile/desktop browsers and obtain retailer feedback.

## 2026-12-16 — Independent Charlotte publisher and wholesale-quality classification

### Committed
- Added the first **INI, LLC** entry, **Dabble**, to the curated catalog (now **27 products**). INI's [first-party contact](https://inillc.com/contact/) labels its Charlotte address **corporate**; the original [Dabble rules](https://inillc.com/wp-content/uploads/2024/04/INI_DABBLE-GAME-RULES.pdf) credit George Weiss and Jay Vohra and establish ages 8+, 2–4 players, and 30–60 minutes. Older directory sources identify Maryland, so the corporate-location history remains explicitly qualified. Designers are **not** asserted to be North Carolina residents.
- Distinguished [INI's general wholesale inquiry program](https://inillc.com/wholesale/) from a **Dabble-specific wholesale listing**. The app and catalog disclose that no current individual item/stock was located.
- Found a **March 2021 Alliance retailer order form** showing Asheville-designed **Ctrl**, stock code **PAN 20007**, suggested retail $24.95. Historic US distributor distribution existed, but not proven in 2026. Noted potential mismatch with Asmodee Canada code PAN202007; did not add a present route.
- Improved retailer app with a **title-specific wholesale listing filter**. Previous 'no confirmed listing' classification erroneously could treat a publisher inquiry page marked `listed` as a product listing. The new predicate excludes inquiries, distinguishes 'any supplier lead', and shows count of published products with title-level listings.
- Added test coverage for INI attribution and wholesale taxonomy. Recorded expanded source analysis in [Charlotte/Alliance research](../research/2026-12-16-charlotte-publisher-and-historical-distribution.md).

### Adversarial review
1. **Buyer:** A general publisher wholesale signup cannot justify a product's listing. Now excluded from actionable wholesale filter.
2. **Reader:** A geographic label could falsely imply creators live in Charlotte. Explicitly separated publisher corporate address from the designers' unknown residence, and noted earlier Maryland headquarters.
3. **Wholesale specialist:** Alliance's 2021 item code is important but stale, and differs from Canada's PAN202007. Both preserved as dated evidence; neither used for a 2026 ordering route.

### Next priority
- Verify title-level current US wholesale entries for Dabble and Ctrl, using distributor stock numbers without assuming code equivalence.
- Cross-check more independent NC publishers and accelerate actual retailer shelf assortment workflows.
- Confirm site hosting, then test the published site and mobile shortlist printing with real browsers.

### Subsequent source check: corrected two initial Dabble claims

- The public [Ideas Never Implemented wholesale storefront on Faire](https://www.faire.com/brand/b_y8grumsynw) **does list Dabble by name**, disproving the initial conclusion that no title-specific wholesale route was established. Added a named Faire route (stock and dealer pricing remain unverified); retained the generic INI inquiry link with non-listing certainty.
- The same current Faire storefront states **Potomac, Maryland**, while INI's current corporate-contact page states **Charlotte, North Carolina**. Therefore INI's North Carolina **business location remains unresolved**, not a verified NC-based publishing operation. Updated the catalog geography category, UI regional labels/filter, warning, and tests. This is a substantive qualification, not evidence of North Carolina designer residence.
- [PlayMonster's February 2025 company announcement](https://playmonster.com/category/press-release/page/18/0/page/2/) described distribution of Dabble from INI. This is a promising lead for toy stores but not a verified 2026 item listing; no PlayMonster purchase route was invented.
- Retained the corrected [research note](../research/2026-12-16-charlotte-publisher-and-historical-distribution.md). Next: check PlayMonster product and dealer routes for Dabble, seek an independent confirmation of INI's current operating location, and research additional NC publishers with unambiguous headquarters.

### Manufacturer product audit and regression repair

- Checked [PlayMonster's 2026 catalog](https://static1.squarespace.com/static/651627ccfa75fe1a3a3a7802/t/6994d14a30ab785cc6c8a3b7/1771360586492/PlayMonster_2026_Catalog_LR_compressed.pdf): *Dabble* appears in the **family games** spread, pages 16–17, **#26120**, UPC **093514261203**, **case pack 6**, dimensions **10.5 x 2.5 x 10.5 inches**. [Product page](https://www.playmonster.com/product/dabble/) lists MSRP **$29.99**. Recorded as separate manufacturer retail/trade product metadata, not an invented wholesale inventory route.
- Added the item number, barcode, case size and catalog evidence link to the web card, keeping its distinction from the INI Faire listing.
- Found and repaired an incomplete JavaScript line introduced when adding the related-product card. Strengthened regression check and triggered GitHub Actions verification.
- **Next:** identify current order placement path for PlayMonster item 26120, confirm publisher geography if possible, and consider independent NC publishers with unambiguous local operations.

## 2026-12-16 — US distributor validation, authenticated supplier links, and one game addition

### Delivered
- Catalog increased from **27 to 28 products**, with **21 of 105 GDofNC as-listed titles** represented. The corresponding coverage report now lists 84 uncurated leads (61 published, 23 upcoming).
- Added **A Place for All My Books**, a GDofNC Triangle design by Alex Cutler and Mike Mihealsick, with [ACD's specific SND1025 product page](https://www.acdd.com/a-place-for-all-my-books/), publisher standard-edition price $44.99, official age and player details, and explicit warning about deluxe variants.
- Found a **dated Asmodee USA active catalog** on an official Asmodee domain (issued May 28, 2026), with US distributor listings for **Chomp (GMECH, case 24)** and **A Message From the Stars (GME-MFS, case 12)**. Added their specific catalog-backed paths, not assertions of current warehouse stock. Chomp consumer checkout currently reports unavailable in the contiguous US; this does not settle distributor inventory.
- Added **Asmodee USA** to the retailer website's ordering-channel filter, with regression assertions covering the three new/updated product routes and product identities.
- **Safety finding:** A lookalike `gtsdistribution[.]store` website purported to be GTS Distribution but advertised payment by cryptocurrency/wire transfer, demanded identity verification, and gave contact details different from the established [GTS company site](https://www.gtsdistribution.com/). Domain registration appears recent. Its affiliation could not be authenticated. **Do not send buyers there.** Corrected an older research link and established a domain-authentication rule before further wholesale links are added.
- Recorded [complete evidence and qualification](../research/2026-12-16-us-distribution-verification-and-domain-safety.md). Captured [ACD's Critter Kitchen: À La Cart preorder listing](https://www.acdd.com/critter-kitchen-a-la-cart-expansion/) as a lead but did not present the expansion as an orderable standalone game.

### Adversarial revision
1. **Buyer:** Real product-level route and correct standard edition are more actionable than publisher name alone. Added ACD product link and catalog-backed US Asmodee records.
2. **Reader:** A publicly posted stock number from a lookalike site would be tempting but may be dangerous. Excluded all its asserted pricing and stock from the catalog and removed the link from previous research.
3. **Wholesale specialist:** Explicitly dated Asmodee trade data, separated listing from stock, confirmed manufacturer UPC/SKU, and safeguarded against adding unverified vendor domains.

### Next highest-value action
1. Verify GitHub Actions checks after these commits. Validate a live hosted site and print experience if hosting is enabled.
2. Authenticate wholesale ordering routes from the *real* distributor domains for *Ctrl*, *Critter Kitchen*, *Art Society*, and *Dabble*.
3. Investigate other NC publishers whose **operational headquarters**, unlike disputed postal/corporate locations, are independently established.

### Buyer-facing corrective iteration (same session)
- Replaced **Tsuro** in the six-title PDF shortlist with **A Place for All My Books**. Tsuro remains in the researched web catalog as a qualified Calliope Games lead, but a postal address with disputed operating location does not support treating it as an unqualified North Carolina-made product in a promotional handout. The replacement has two GDofNC Triangle designers and a game-specific ACD route.
- Repaired an existing **Allplay supplier filter** omission: Tether's route was named `Allplay`, while the filter only matched `Allplay Wholesale`; the filter now recognizes both.
- Checked the replacement flyer text with the production font measurements: its title, hook, and lower explanatory line fit their respective layout widths.
- GitHub Actions identified an obsolete PDF acceptance assertion still requiring `Tsuro`, despite the PDF being successfully generated. Updated the workflow assertion to require `A Place for All My Books`.


## 2026-12-16 — Web document integrity and behavioral test gate

### Delivered
- Inspected the **actual** current `index.html` and discovered that the markup contained an entire duplicated block of JavaScript and a second closing `</script>` **after** the first `</body></html>`. Browser parsing could expose source code as visible page text while the old JavaScript syntax check passed because it extracted only the first script.
- Removed **4,195 bytes** of malformed trailing content and retained the functional app code. Clarified the supplier dropdown's publisher option to `Publisher-direct / inquiry`, distinguishing the two kinds of buyer routes.
- Added a Python HTML-integrity regression that rejects duplicate scripts, duplicate closing tags, and content after the closing document; loosened the unrelated frozen 28-record cardinality test so legitimate catalog growth does not require editing that assertion.
- Added a dependency-free `tests/site-smoke.mjs` execution test that actually loads the embedded JavaScript against a minimal document, resolves the real catalog, selects a game, filters it from view, prints the previously hidden selection, restores normal filtering, clears the selection, and resets filters. Added it to the mandatory GitHub Actions validation workflow.
- Cross-checked *Ctrl* with an [ACD Distribution-branded May 25, 2020 preorder announcement](https://acddistribution.blogspot.com/2020/05/ctrl-godspeednew-from-pandasaurus-games.html) identifying historical SKU `PSU202007` and MSRP $24.95. Added this distinct source and SKU to the record's warning; **no present-day distributor route was added**. The Canadian `PAN202007` code and 2021 Alliance evidence remain qualified.
- Rechecked first-party [Pandasaurus Direct export](https://pandasaurusdirect.com/pages/catalog) and [Sandcastles product page](https://pandasaurusdirect.com/products/sandcastles): the same-day contradiction persists (catalog says in stock 500+; product page says sold out). Existing user-facing caution remains accurate. The export still does not list `Ctrl`.
- Did not trust apparent distributor inventory offered on `gtsdistribution.store`, whose relationship with the established GTS company is unverified and previously flagged as a lookalike.

### Adversarial review
1. **Product designer:** A shopper might see duplicated source text below the footer, destroying credibility. Removed the malformed suffix and made the page boundary testable.
2. **Retailer/reader:** A syntax-only check gave false confidence about actual buyer interactions. Added end-to-end JavaScript execution checks for core selection and print behavior.
3. **Wholesale specialist:** Historical supplier item codes can be useful for queries but cannot prove current stock. Preserved the 2020 first-party trade lead without inventing an active US route.

### Verification and next action
- The malformed suffix is removed and source-level script/document cardinality checked while committing. The new behavior test is now in the GitHub workflow; confirm the workflow's eventual result before claiming its successful execution.
- Next: verify the new GitHub Actions run; then address any failures, and establish public hosting if Pages configuration is available. Continue searching authenticated, currently usable US wholesale channels and prioritize titles over indiscriminate catalog expansion.

**Verification outcome:** [GitHub Actions run 49976285836](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/49976285836) completed successfully. Specifically confirmed the new **Execute retailer app interaction smoke test** step passed, along with catalog tests, coverage checks, JavaScript syntax, PDF generation and one-page assertion. A later log-only commit may trigger an additional check; this result covers the implemented code and tests.

### Supplier authentication and hosting follow-through

- Independently authenticated `pandasaurusdirect.com` against the [Pandasaurus Games official retailer page](https://pandasaurusgames.com/pages/retailers), which explicitly links its ordering/account portal there. Added this upstream manufacturer confirmation to the *Sandcastles* and *Beasts* source records. This does not resolve the contradictory Sandcastles stock display.
- Added [one-time GitHub Pages publication instructions and live-site acceptance checks](../docs/hosting.md), linked from the README. GitHub's official documentation confirms that branch publishing can serve the root site without a build. The Pages setting remains outside available repository actions, and public deployment has **not been verified**.
- [Verification run 49976394127](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/49976394127) also passed after the catalog-source update. The final documentation commits may trigger further checks.

**Next task:** Public hosting configuration and verification on an actual browser, then independently authenticated title-level US retailer ordering for Asheville games. Do not add repeated speculative distributor searches or trust `gtsdistribution.store` without verification from the established distributor's official organization.

## 2026-12-17 — Practical procurement export and authenticated Asheville-area retailer route

### Implemented
- Added **Download buyer list (CSV)** to the selected-games workflow. Exports one row per supplier lead for each selected edition, keeps the selected set even while hidden by filters, and carries title, designer, publisher, locality, age, price, game SKU, link, evidence class, edition dependency, and cautions. An unverified game gets a conspicuous 'No verified wholesale route' row. This is a research worksheet, not a purchase order or a claim of current stock.
- Added spreadsheet formula-injection protection and a UTF-8 byte-order mark; expanded the executed JavaScript smoke test to verify export of hidden selections, per-route rows, and maliciously prefixed cells.
- The first test attempt failed because `Blob.text()` strips the encoding mark on decode. Corrected the check to inspect actual raw bytes; production export behavior was not the cause.
- Rechecked Runaway Parade's [official retailer page](https://www.runawayparade.com/retailers) and replaced Smug Owls' generic Faire entrypoint with its [first-party referred Faire address](https://runawayparadegames.faire.com/). Classified the publisher's retailer inquiry as an inquiry rather than a guaranteed listing or stock.
- Captured a [specific ACD preorder lead](https://www.acdd.com/critter-kitchen-a-la-cart-expansion/) for **Critter Kitchen: À La Cart** (CA05ALACEN; $28 suggested retail; order-by date November 3, 2026), while **not** mistaking it for the base game or present inventory.
- Wrote [source-dated research and pilot plan](../research/2026-12-17-buyer-export-and-retailer-pilot.md), including The Wyvern's Tale as a potential demonstration test venue; no outreach conducted.

### Adversarial review
1. Buyer: Printing product cards alone did not produce a supplier research worksheet. The CSV includes vendor lead rows and product codes and explicitly distinguishes unknown wholesale routes.
2. Reader: Supplier links were easy to over-interpret as stock. Added caveats to both the interface and export; corrected the Smug Owls program-level listing certainty.
3. Specialist: Exported CSV may be evaluated as formulas in spreadsheet software. Hardened cell escaping and added execution tests; interpreted the ACD expansion's passed preorder cutoff conservatively.

### Remaining
- Verify the latest GitHub Actions run after changes. No real-device Safari spreadsheet import test has been performed.
- Public Pages site is still not verified enabled; connected GitHub tools cannot change Pages repository settings.
- Prioritize current title-specific US wholesale paths for Asheville-designed games; pilot the buyer workflow with willing retailers after site deployment.

### Same-session geographic correction and print review (2026-12-17)
- Revisited the primary [Mike Belsole profile](https://gdofnc.herokuapp.com/users/michael-belsole-iii): it says he **lives in North Carolina** and belongs to the **Asheville chapter**, not that he necessarily lives in Asheville. By contrast [Julio E. Nazario's profile](https://gdofnc.herokuapp.com/users/julio-nazario) explicitly identifies Asheville as his base.
- The web catalog now labels **Asheville chapter affiliate** separately from **Asheville designer**, and ranks confirmed city associations above chapter affiliations. Added a behavioral assertion for both badges.
- Found the PDF generator had the same misleading 'ASHEVILLE DESIGNER' assertion for *Smug Owls* and *Sky 5*. Changed it to 'ASHEVILLE CHAPTER AFFILIATE' for chapter-only evidence, adjusted the award footer, and added a PDF-text regression assertion. Font measurements confirm both replacement strings fit their allotted widths.
- **Verification:** previous CSV-export and catalog pipeline passed [run 49985010981](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/49985010981); final PDF/label revision is separately checked by subsequent workflow run. Actual hosted Pages and iPhone Safari behavior remain unverified.


## 2026-12-17 — Supplier-aware starter shelf and local retailer evidence

### Implemented
- Built **Build supplier-listed shelf** in the retailer app. Active text, geographic, age, and supplier filters feed an up-to-six game starting assortment from published standalone titles with product-specific wholesale listings. An existing selection is replaced only if matches exist.
- Excluded expansions requiring base games, contested publisher-office-only North Carolina claims, backordered/sold-out supplier snapshots, and generic retailer inquiries. The interface explicitly distinguishes title-level listing from present stock.
- Added executed JavaScript test cases for default six-title selection, route-specific smaller shortlists, geographic/dependency exclusions, and retaining selections on no results.
- Verified [Runaway Parade's retailer map](https://www.runawayparade.com/smugowlsretail) names **Well Played, Asheville** for *Smug Owls*. This is publisher-reported prior or present placement, not a current stock check or project partnership. Documented the potential local retail validation lead in the pilot research note.
- Rechecked the public GitHub Pages URL; hosting remains unconfirmed. Official configure-pages action documentation requires additional credentials for automatic first-time enablement, so no knowingly failing deployment job was introduced.

### Adversarial revisions
1. **Buyer:** A filtered list still required manual purchasing-route vetting. The starter shelf now limits its suggestions to verified title-level listings and honors existing distributor filters.
2. **Reader:** The button explains that a rebuilt shortlist replaces previous choices, and the result states stock still needs supplier confirmation.
3. **Wholesale specialist:** Expansions, disputed geographic claims, and stock contradictions cannot enter the automated shortlist. A listing still does not imply orderability.

### Next
Verify the GitHub Actions result; publish the actual Pages site once repository Pages configuration is enabled; test Safari/real retailer tasks; continue authentic US wholesale verification for Asheville-designed Ctrl, Freehand and Dulce.


### Specialist follow-up: enforce selected *supplier*, not just any supplier
- The first version required the game to have at least one title-specific listing but could, in principle, combine an unrelated supplier's title-specific listing with a generic inquiry at the buyer-selected supplier. Corrected starter shelf eligibility to apply the current supplier filter only to the game's title-listed routes.
- The executable smoke test injects a mock ACD inquiry on an Asmodee-listed product and asserts that it cannot appear on an ACD starter shelf. This guards against a consequential wholesaler attribution error as research grows.


## 2026-12-17 — Public retailer PDF delivery without waiting for site hosting

### Implemented
- Found a major adoption barrier: the one-page retailer PDF existed only behind an ephemeral GitHub Actions artifact. A shop owner receiving the website link could not open the handout directly, and GitHub Pages was still not enabled.
- Added a direct, browser-viewable [one-page PDF](https://raw.githubusercontent.com/udeudeude/NC-games-on-shelves/main/flyer/NC-Games-On-Shelves.pdf) link to the retailer website and README, and a protected workflow publication job that commits the tested PDF under `flyer/` after successful validation of pushes to main. It will never run for pull requests, and skips writes when the content has not changed or the branch moved.
- Enabled ReportLab invariant metadata for reproducible PDF bytes and added an acceptance comparison on repeat builds. This prevents arbitrary binary churn on documentation-only commits.
- Added a regression test for the public link, deterministic generator option, and gated release configuration; updated publication and real-browser acceptance documentation.

### Adversarial review
1. **Retailer:** A handout hidden inside a workflow artifact is not a usable sales resource. The PDF now has a direct public address independent of Pages settings.
2. **Reader:** The catalog's hero had no simple printable entry point. Added a prominent but secondary PDF link alongside the main catalog action.
3. **Wholesale specialist:** A published PDF must be the exact verified version, not a different render or an inventory guarantee. Publication depends on a successful build and retains the existing route/stock caveats.

### Verification and next priority
- Previous one-page PDF was rendered and visually inspected: all six cards, ordering channel labels, and caution text are legible. This change does not alter layout, only deterministic metadata.
- **Pending first run:** Confirm the new workflow actually commits the PDF, then verify the public raw URL and the downloadable one-page file. This step can still be blocked if GitHub Actions contents write permission is disabled by repository policy.
- Next priority after reliable public download: enable and verify GitHub Pages; test mobile Safari; seek verified title-level US wholesale purchasing paths for Asheville-designed games.

**Verification outcome:** [GitHub Actions run 50002276097](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50002276097) passed catalog and browser behavior tests, one-page PDF generation, the byte-identical repeat-render check, and the publish job. The repository now contains a **70,156-byte PDF** at [flyer/NC-Games-On-Shelves.pdf](../flyer/NC-Games-On-Shelves.pdf), with a direct public raw-file URL. No GitHub Pages claim is made.

**Awards source improvement:** Re-verified the *Smug Owls* 2023 Origins Best Party/Social winner claim against the [Academy's own published winners document](https://static1.squarespace.com/static/5c9d19e5fd679331583528a6/t/6676ffb526bde82046e682cb/1719074742155/2023%2BORIGINS%2BAWARD%2BWINNERS.pdf), including visual inspection of its first page. The catalog now cites that primary source rather than relying solely on an aggregator for the award.

**Next priority:** GitHub Pages configuration and live Safari retailer tests; then actionable, authenticated US wholesale routes for Asheville-designed games rather than additional historical leads.


## 2026-12-17 — Two authenticated, named Western NC-chapter wholesale leads

- Confirmed [Bullseye's specific Faire wholesale product](https://www.faire.com/product/p_3yk8t299a9) with code **TFC50000**, UPC **850037822331**, case **6**, and approximately $25 suggested retail. Independently matched the official 25th Century Games product and its continental-US direct retailer application; the latter remains classified as an **inquiry**, not a listing or confirmed stock.
- Runaway Parade's first-party [retailer page](https://www.runawayparade.com/retailers) refers stores to Faire, and the [Faire brand page](https://external.faire.com/brand/b_eds28822xu) separately **names Smug Owls itself** among listed wholesale items. Upgraded only the base game to `listed`; individual family-friendly expansions remain unverified as separate wholesale packs.
- Added Bullseye's structured barcode to the retailer card and buyer CSV. Preserved designer geography as **Asheville chapter affiliation**, not residence, and retailer availability as **listing rather than stock**.
- Added product-specific regression tests, executed export assertions, and [dated commercial evidence](../research/2026-12-17-asheville-named-wholesale.md).

**Next:** Inspect CI and public flyer freshness, then seek current authenticated US distribution for Asheville-resident designs *Ctrl*, *Freehand*, and *Dulce*; enable Pages and run real browser retailer checks.


## 2026-12-17 — Shareable buyer shelves and publisher preorder verification

### Delivered
- Added **Copy shelf link** beside existing print and buyer export controls. A recipient can open the link to restore exactly the chosen public game IDs, including games hidden by their current filters. Invalid and duplicate identifiers are ignored. No buyer account or private data appears in the URL.
- Added a visible select-and-copy fallback for browsers that restrict the clipboard. Stale links are hidden when selections change, a starter shelf is rebuilt or selections are cleared. Updated automated JavaScript execution tests, static tests, and the GitHub Pages/Safari acceptance checklist.
- Rechecked the independent North Carolina publisher How to Steam Broccoli: [September 2026 publisher preorder notice](https://www.howtosteambroccoli.com/) versus [Allplay's December 17 Alpha Team product page](https://www.allplay.com/board-games/alpha-team-mechanized-battle-force-go%21). The latter explicitly states unavailable for the contiguous United States and lacks public trade code/case data. Documented why this upcoming title remains a lead rather than a commercial catalog record in [research note](../research/2026-12-17-alpha-team-preorder-check.md).
- Rechecked the expected public Pages URL; it is not confirmed accessible. Shared links require public site hosting before retailers outside the development environment can use them.

### Hostile review and corrections
1. **Buyer:** Passing a buyer CSV between colleagues loses the convenient interactive catalog. The shared shelf link restores selection and filters remain separate.
2. **Reader:** Clipboard support can fail in Safari, so the link is displayed for manual copying with an explanatory status.
3. **Wholesale specialist:** Stale IDs cannot be treated as new products, and consumer preorders must not become stock or US wholesale claims.

### Next
Enable and verify GitHub Pages, test a shared shortlist on actual mobile Safari, and pursue an authenticated live US purchase route for Asheville-resident designer Julio E. Nazario's *Ctrl*, *Freehand*, or *Dulce*, emphasizing case and trade identifiers.

**Privacy hardening after review:** Stripped all pre-existing query parameters and URL fragments from generated shortlist links before adding the public `shelf` IDs. Added an executed regression case demonstrating that an unrelated `private_token` query parameter and private URL fragment cannot leak into a copied buyer link.


## 2026-12-17 — Calliope edition-specific trade codes and publication-race fix

### Delivered
- Rechecked first-party Calliope Games product pages against individually named Faire wholesale listings. **Roll For It! Red Edition** now has a verified named [Faire wholesale listing](https://www.faire.com/product/p_5awfundstr) rather than merely a generic publisher registration lead. The supplier code is **CLP123**, whereas Calliope's direct consumer product code is **CLP123Red**; both forms are preserved with a warning rather than silently merged.
- Added a separate **Purple Edition** catalog product, using confirmed Faire listing [CLP125](https://www.faire.com/product/p_6b8kdywpkf), versus Calliope's direct-site code **CLP125Purple**. The publisher verifies **ages 8+, 2–4 players, 20–30 minutes, $20** for each standard box; combining Red + Purple supports eight. Neither should individually be advertised as an eight-player edition. Deluxe is a distinct 2–8-player $40 SKU **CLP127**, researched but not included in this small geographic starter catalog.
- Geographic status unchanged: Calliope publishes a **Spindale, North Carolina postal address**, while its Faire store says **Redmond, Washington**. This does not establish North Carolina headquarters or the designer's residence; postal-only records remain excluded from the automated local six-game shelf. Source-by-source analysis: [edition and wholesale evidence](../research/2026-12-17-calliope-edition-wholesale-identity.md).
- Catalog now has **29 product/edition records**; GDofNC title coverage remains **21/105** because Purple represents the already-covered `Roll For It!` work. Changed the site to display the catalog-supplied review date everywhere, rather than leaving a misleading hard-coded December 16 sentence. Updated project README and plan.
- An earlier concurrent commit caused an otherwise validated PDF publication job to reject an outdated `main` push ([run 50020920315](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50020920315)). Fixed the publishing workflow to check the **current remote head**, skip obsoleted publish attempts and retain true permissions/network failures. Added static and executed edition-filter regression checks.

### Adversarial review and repairs
1. **Retail buyer:** A generic publisher signup is much less useful than an actual supplier SKU. Added named product-level trade links, with direct order-code discrepancy warnings.
2. **Reader:** Red, Purple and Deluxe editions should not be conflated. Made pairing and individual player limits explicit.
3. **Wholesale specialist:** Brand presence, supplier SKU, marketplace MSRP, account eligibility, case pack and inventory are different claims. Updated only documented listed routes; did not extrapolate ACD presence, stock, or an operational NC location.
4. **Release engineering:** Multiple quick commits can race against the published PDF push. Fixed the actual remote-state check, not merely the explanatory documentation.

### Next priority
- Confirm the latest GitHub Actions verification, published PDF freshness, and whether the Pages site is live. If Pages is still unconfigured, do not keep retrying unsupported API settings; focus on practical buyer work.
- Pursue authenticated **current US wholesale availability** for Asheville-based Julio E. Nazario's `Ctrl`, `Freehand` and `Dulce`, or improve a supplier-consolidated buyer workflow with real purchase-order evidence.
- A retailer still needs to test actual account-specific stock and minimums; iPhone Safari has not been validated against the publicly hosted app.

**Verification:** [GitHub Actions run 50021230339](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50021230339) completed **successfully** on December 17, 2026: catalog tests, edition-specific browser interaction smoke test, research coverage, JavaScript syntax, one-page PDF, deterministic render and public PDF publish all passed. Earlier transient red runs exposed a case-sensitive test assertion (fixed) and a simultaneous push race (fixed).

## 2026-12-17 — Distributor-first reverse lookup: two new catalogued North Carolina designs

### Implemented and checked
- Read the project plan, research standards, full existing working structures and prior session findings. Chose a reverse supplier-catalog search instead of repeating unsuccessful consumer-title searches for *Ctrl*, *Freehand* and *Dulce*.
- Cross-checked the [Asmodee USA August 5, 2026 active catalog](https://www.asmodeena.com/ausa_active-08052026.pdf#page=41) **linked from Asmodee's own official retailer site**. Added **Boxtop Pinball: Haunted House** (SKU `PANBTPHH`, UPC `850059057070`, case 4, MSRP $29.95) and **The Wolves** (SKU `PAN202203`, UPC `850029278658`, case 6, MSRP $49.95). Both are existing GDofNC roster titles, so the catalog now has **31 products** and **23 of 105** directly matched roster titles, with **82 unmatched**.
- Independently checked the designers and locations: Alex Cutler has verified Wake Forest identity, whereas collaborator Zachary Connelly's North Carolina residence is unverified; Clarence Simpson's Triangle **chapter affiliation** is supported, whereas residence and co-designer Ashwin Kamath's residence are not established. Retained the distinctions in product records.
- Verified that [the award organizer](https://www.boardgamequest.com/2024-board-game-award-nominees/) nominated Boxtop for its **2024 Most Innovative Game** award in an announcement released March 28, 2025. Its [winners announcement](https://www.boardgamequest.com/2024-board-game-award-winners/) instead named *Seaside*. Saved nomination, not winner.
- Important supplier contradiction: the [Pandasaurus Direct named Boxtop wholesale page](https://pandasaurusdirect.com/products/boxtop-pinball-haunted-house) says **Sold out** while its [consumer product page](https://pandasaurusgames.com/products/boxtop-pinball-haunted-house) offers a $25 discounted copy. Set publisher-sold-out status with dated supplier evidence; Asmodee stock remains unverified. *The Wolves* also has a [publisher consumer sold-out status](https://pandasaurusgames.com/products/the-wolves), independently of its historical August distributor listing. Both are excluded from automated shelf recommendations. Wholesale pricing/terms were not inferred from MSRP or consumer sales.
- Found the old November 2025 Asmodee listing for *Don't Skip Leg Day*, but it is absent from the publicly linked August 2026 active catalog. Left the title in the research queue rather than passing a historical distributor record as current stock.
- Added a [source-by-source research note](../research/2026-12-17-asmodee-usa-reverse-matching.md), new automated product/stock regression tests, regenerated GDofNC coverage, and updated the plan and README. The original standalone six-title handout did not need new unorderable titles.

### Adversarial review and actual corrections
1. **Retail buyer:** Listing two trade-code products as safe automatic shelf suggestions would generate failed orders. Set publisher-sold-out status for both and a dated Boxtop wholesale status; the buyer can still use the authenticated Asmodee catalog and codes to inquire about distributor stock.
2. **Reader:** Game metadata could imply all designers reside in North Carolina or that an award nomination was a victory. Explicitly differentiated co-designer geography and recorded the nomination category and year accurately.
3. **Wholesale specialist:** An official **May** trade catalog existed but Asmodee's website currently links a later **August 5** version. Switched both new title-specific routes to the newer dated official document and preserved the separation of an Asmodee catalog entry, Pandasaurus Direct inventory, and account-specific orderability.

### Next priority
- Verify this commit series through the GitHub Actions catalog, browser-interaction, coverage and PDF checks. Resolve any actual failures instead of stopping at test configuration.
- Get current account-specific Asmodee or publisher wholesale stock for the two new trade codes, then pursue US wholesale paths for Asheville-resident Julio E. Nazario's *Ctrl*, *Freehand* and *Dulce*.
- Confirm GitHub Pages actual publication and test the hosted site on Safari. Public PDF is already available without Pages.

**Verification outcome:** [GitHub Actions run 50033086575](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50033086575) completed successfully after the final research/log updates. Both the `validate` job (catalog unit tests, live JavaScript interaction smoke test, coverage regeneration check, JavaScript syntax and reproducible single-page PDF build) and the `publish-flyer` job passed. All 31 catalog records and the 23/105 discovery coverage are committed. GitHub Pages and account-specific trade stock are **not** validated by these tests.

## 2026-12-17 — Asmodee US reverse-match, price/credit correction, and guarded shelf

### Delivered
- Read the live plan, research rules, session log, app, tests and 31-product catalog. Selected a distributor-first pass instead of repeating inconclusive attempts to discover US wholesale channels for `Ctrl`, `Freehand` and `Dulce`.
- Inspected Asmodee's [official specialty-retailer website](https://www.asmodeena.com/) and its [current-linked active US catalog](https://www.asmodeena.com/ActiveCatalog.pdf). Matched three **already cataloged** North Carolina-designed titles to named supplier-level records: **Critter Kitchen** (CA05-GAMS-EN, UPC 5905965251168, MSRP $44.99, case 5); **Sandcastles** (PANSANDCORE, UPC 850059057483, catalog MSRP $24.95, case 6); **Beasts** (PANBEASTCORE, UPC 850059057346, MSRP $17.95, case 6). Corroborated editions and codes with named Asmodee store pages and publisher sources. The live catalog's extracted text and screenshot dates were inconsistent, so documented access date rather than claiming immutable file dating. [Research and source comparisons](../research/2026-12-17-asmodee-current-trade-gaps.md).
- Fixed **Critter Kitchen** authorship: the [original publisher](https://cardboardalchemy.com/critter-kitchen/) credits **Alex Cutler and Peter C. Hayward**. Only Cutler's Wake Forest connection is established. Corrected distributor standard-edition code, UPC, MSRP and distinction between Cardboard Alchemy and Lucky Duck's US trade studio.
- Fixed **Sandcastles** retail-pricing risk: the distributor catalog MSRP $24.95 differs from [Pandasaurus's $19.95 consumer offer](https://pandasaurusgames.com/products/sandcastles). Did not infer trade cost or live stock. Retained Pandasaurus Direct's conflicting wholesale snapshots and **Beasts**' publisher-sold-out status.
- Recorded **Critter Kitchen's consumer-channel unavailability** (Asmodee consumer sold out; Allplay not available in contiguous US), explicitly distinguished from warehouse inventory. Its verified distributor lead is searchable and exported, but the one-click starter shelf excludes it. The catalog still holds **31 product records** and **23 of 105** GDofNC roster leads.
- Added executable catalog and browser-smoke regression assertions for codes, case quantities, updated author credits, supplier filtering, stock-warning guardrails and per-title pricing.

### Adversarial review and corrections
1. **Buyer:** Existing entries lacking US distributor routes were less actionable; source-matched case information and trade codes now permit direct dealer-account questions. Exposed price discrepancy to prevent margin assumptions.
2. **Reader:** A one-designer Critter Kitchen credit misstated authorship and North Carolina attribution. Restored Peter C. Hayward and qualified geography.
3. **Wholesale specialist:** Consumer out-of-stock statuses must not be represented as wholesale on-hand. Dated the observations, preserved the conflict, kept risky items out of one-click ordering suggestions and separated producer from trade studio.

### Further buyer-facing repairs from the hostile review
- Found that the previous **four** Asmodee route links used dated PDF URLs that can redirect to the distributor home page, and the new three used brittle `#page` anchors on a mutable document. Replaced **all seven** buyer routes with Asmodee's current officially linked `ActiveCatalog.pdf`, requiring an exact SKU search rather than a potentially wrong page. The historical research URLs remain recorded separately.
- Updated the retailer cards to place **stock and edition warnings before supplier ordering links**; increased warning readability. Renamed supplier snapshots to **dated availability reports (consumer or wholesale; not live dealer stock)**, so an Asmodee consumer sellout is not confused with trade-warehouse stock.
- Extended regression tests for stable source links and warning placement. The automated one-page PDF's six featured titles were not changed by these sourcing corrections.

### Next highest-value task
Confirm real US account-specific stock and pricing for CA05-GAMS-EN, PANSANDCORE and PANBEASTCORE and for previously matched Boxtop/Wolves; separately identify an authenticated US path for Asheville-based Julio E. Nazario's `Ctrl`, `Freehand` or `Dulce`. Public GitHub Pages remains unverified. Use a real retail buyer/Safari pilot after hosting is established. Do not conflate catalog visibility with an order.

## 2026-12-17 — Supplier-specific buyer inquiries; historical Dulce verification

### Delivered
- Found [PHD Games' official August 16, 2022 release notice](https://www.phdgames.com/2022/08/16/psi-september-7-releases/) documenting **Dulce** (code **SGDLC1**, MSRP **$39.99**, September 7, 2022) offered for preorder through a PHD account manager. This authenticates a **historical** US wholesale lead, not current 2026 supply. Corrected the catalog's unsupported claim that the code lacked US distributor corroboration, but left active wholesale routes empty.
- Rechecked authenticated Pandasaurus Direct pages on December 17: **Sandcastles** is still simultaneously **in stock (500+)** on its CSV order-form export and **sold out** on its named wholesale page. No claim of live checkout or stock was made.
- Built a buyer-facing **Draft supplier inquiry** tool. For chosen games, buyers select a documented supplier and get a ready-to-copy message requesting exact title/edition, verified supplier codes, current US stock, unit cost, case/minimum, shipping, lead times and restock. Unrelated supplier entries never leak into that inquiry. It does not send email or constitute an order, and has a manual clipboard fallback.
- Added executable website interaction assertions and catalog regression checks, plus [source-by-source research](../research/2026-12-17-buyer-inquiry-and-phd-dulce.md). Catalog remains 31 products; 23/105 GDofNC roster leads matched.

### Three reviews and repairs
1. **Retail buyer:** A supplier filter alone does not resolve stock. Produced supplier-targeted draft requests for buyer follow-up instead of another generic directory.
2. **Reader:** Buyers could mistake a copied list for a purchase order. Marked each message as an inquiry requiring explicit confirmation and manual sending.
3. **Wholesale specialist:** A 2022 distributor preorder must not be treated as a verified 2026 product listing. Kept Dulce's active route list empty and labeled codes provisional.

### Next priority
Verify public hosting and actual Safari behavior, then pilot an authorized dealer inquiry. Pursue current US supply for Asheville-designed Dulce, Freehand and Ctrl; do not reuse historical listings as present-day stock.


## 2026-12-17 — Downloadable standalone retailer catalog

### Built and committed
- Delivered a fully self-contained, 31-record [offline retailer catalog](../dist/NC-Games-On-Shelves-Offline.html) that works without GitHub Pages, a local server, or a remote JSON fetch. The generator embeds exactly the current catalog with HTML-safe escaping. The existing online catalog is unchanged.
- Retained search, geographic/age/wholesale filters, six-game shelf building, shortlist printing, buyer CSV, and supplier-specific availability inquiry drafting. Added a visible snapshot-date warning: stock and trade terms are **not live**.
- Disabled and guarded cross-device share links when opened as a local file. Such links would be both unopenable for colleagues and potentially reveal local directory names. Public supplier, game and PDF links still require internet.
- Added deterministic generator tests, a real executed offline JavaScript smoke test with network calls forbidden, and GitHub Actions publication for the verified HTML and PDF together. Fixed the smoke test's initially hidden share-panel fixture during the adversarial review. [Code implementation](https://github.com/udeudeude/NC-games-on-shelves/commit/6f03f7a120f2c6268443f9c9b30e120e109f41c6); [publication wiring and instructions](https://github.com/udeudeude/NC-games-on-shelves/commit/0b2b6111578996ef5935f5cbe1951bc4c8cdb3b4).

### Checked primary/secondary research boundaries
- [Indie Boards & Cards' Freehand page](https://indieboardsandcards.com/our-games/freehand/) confirms the Asheville designer and game specifications but offers no authenticated live United States wholesale order entry. [Asmodee UK's Art Society listing](https://www.asmodee.co.uk/products/mbas001-art-society) gives a British trade SKU, not evidence of current United States availability. The previously verified 2022 US PHD notice for Dulce remains historical rather than live stock. No new wholesale route was inferred.
- The previously flagged GTS lookalike remains unauthenticated; its apparently live inventory was **not** used.

### Hostile review
1. **Retail buyer:** The site's inability to launch without Pages is a decisive adoption barrier. A downloadable, executable single-file catalog now provides a working desktop alternative and immediate CSV export.
2. **Reader:** A copied HTML file could misrepresent old stock and generate invalid local share links. Added the prominent dated warning, supplier verification reminder and disabled local link sharing.
3. **Wholesale specialist:** An official but foreign supplier code, historical U.S. preorders, and unverified distributor inventory are insufficient as orderability evidence. Preserved the distinction in both the data and the generated app.

### Acceptance and next task
- Source-only checks passed on the initial commit in [Actions run 50065582947](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50065582947). The subsequent workflow revision adds the *actual* offline runtime validation and published asset; its independent result must be confirmed rather than inferred from the earlier check.
- Next priority remains enabling and validating public GitHub Pages, then physical Safari checkout/CSV tests and authenticated account-specific United States wholesale routes for Asheville-designed Ctrl, Freehand and Dulce. Do not count offline availability as a hosted public catalog or as verification of supplier stock.

**Verified outcome:** [GitHub Actions run 50065771104](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50065771104) completed successfully. All catalog and discovery tests, the original website behavior test, the new network-free offline browser test, deterministic HTML generation, one-page PDF generation, and the tested-publication job passed. The committed standalone file matches the generated artifact, so no publishing rewrite was needed. Public Pages hosting and on-device Safari behavior remain unverified.
