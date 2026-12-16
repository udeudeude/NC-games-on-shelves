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
