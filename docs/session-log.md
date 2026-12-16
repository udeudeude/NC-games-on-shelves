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
