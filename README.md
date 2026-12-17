# NC Games on Shelves

A research-backed initiative to help stores stock tabletop games by North Carolina designers and publishers, prioritizing Asheville and Western North Carolina.

## Retailer catalog (updated December 17, 2026)

- [Retailer catalog prototype](index.html) with title/designer/publisher search, geography, age, supplier filters including Pandasaurus Direct, a **supplier-listed six-game starter shelf**, awards, sourcing links, a print shortlist, and a **downloadable buyer CSV** of selected products and their documented supplier leads, plus **shareable shelf URLs** that restore product selections across devices. The CSV explicitly preserves uncertain availability, product codes, and inquiry-versus-listing distinctions. The static app reads [31 sourced products](data/catalog.json).
- [One-page retailer handout generator](scripts/build_flyer.py), producing a six-game PDF from the same catalog.
- [Public, directly viewable one-page retailer PDF](https://raw.githubusercontent.com/udeudeude/NC-games-on-shelves/main/flyer/NC-Games-On-Shelves.pdf). After successful verification on `main`, the workflow publishes the tested PDF into `flyer/`, independent of GitHub Pages. The run also retains a downloadable [Actions artifact](actions/workflows/verify.yml).
- [Evidence notebook](research/2026-12-16-commercial-leads.md) and [research method](docs/research-method.md).
- [GDofNC as-listed discovery roster](research/gdofnc-published-upcoming.tsv): 105 published/upcoming entries recorded from the group's public game index (81 published, 24 upcoming). [Coverage report](research/gdofnc-coverage.md): 23 titles currently represented in the curated catalog and 82 not yet individually vetted. Generate or verify with `python scripts/report_coverage.py [--check]`. These are **leads**, not available-to-order claims.
- [Automated catalog tests](tests/test_catalog.py) and an [executed retailer interaction smoke test](tests/site-smoke.mjs), run with every commit.

**Working offline catalog:** [Downloadable single-file HTML](dist/NC-Games-On-Shelves-Offline.html) contains all 31 researched editions. Select **Download raw** on the GitHub file page, save as an `.html` file and open in a desktop browser. Search, filtering, shortlist printing, supplier inquiries and the buyer CSV work without a local server or internet. Supplier websites and the separate PDF require connectivity, and supplier stock must still be checked. **Shareable shelf URLs are disabled for local files** to prevent disclosure of unopenable private file paths. Actual iPhone/iPad Safari behavior has not been tested. Regenerate with `python scripts/build_standalone.py`.

**Run locally:** From the repository root, run `python -m http.server 8000` and open `http://localhost:8000`. Opening `index.html` directly from the file system may fail to load JSON.

**Build PDF:** Install `reportlab`, then run `python scripts/build_flyer.py`. The output is `flyer/NC-Games-On-Shelves.pdf`. GitHub Actions also builds and validates a one-page PDF on every push.

**Public hosting:** GitHub Pages has not yet been verified enabled. Follow the [one-time publication and live-site acceptance checklist](docs/hosting.md).

## Most recent research: 2026 US distributor routes and buyer safety

- Added **A Place for All My Books** by GDofNC Triangle designers Alex Cutler and Mike Mihealsick, with **ACD Distribution title-level product SKU SND1025**, standard edition, suggested retail $44.99. Added **Asmodee USA trade catalog routes for Chomp and A Message From the Stars**, with dated June 2026 codes and case quantities. **No December stock confirmation** is implied.
- The catalog and website now support an **Asmodee USA** supplier filter alongside ACD. [Full source review](research/2026-12-16-us-distribution-verification-and-domain-safety.md).
- **Important retailer safety warning:** During investigation, an unverified lookalike website using `gtsdistribution[.]store` represented itself as GTS Distribution and requested sensitive signup/payment information. Its affiliation could not be authenticated. Do not order or provide documents through that domain on the strength of this project. The established GTS website is [gtsdistribution.com](https://www.gtsdistribution.com/); see the [source comparison and corrected research](research/2026-12-16-us-distribution-verification-and-domain-safety.md). No listing or price from the lookalike is treated as reliable.

## Most recent research and buyer-facing change

- [Charlotte/Potomac publisher investigation](research/2026-12-16-charlotte-publisher-and-historical-distribution.md): added *Dabble* from **INI, LLC**. Its own page identifies a Charlotte corporate address while its **current Faire storefront says Potomac, Maryland**, so its North Carolina operations are **unresolved**. Faire **does** name Dabble in a title-level wholesale listing; the separate INI wholesale registration page is only a general inquiry program. PlayMonster's **2026 trade catalog** independently includes Dabble as item **26120**, UPC **093514261203**, case pack **6**, MSRP **$29.99**. This is current catalog evidence, **not verified stock or dealer eligibility**.
- Located a **March 2021 Alliance retailer order sheet** naming Asheville-designed *Ctrl* (PAN 20007). This is valuable distributor history, **not evidence of present US inventory**.
- Added a **title-specific wholesale listing** filter and corrected the existing 'no listing' filter to exclude generic publisher inquiry programs and old partnerships. Released titles with listings are counted separately from all published titles. All counts explicitly disclaim live stock.

## Latest research corrections

- [Asheville wholesale investigation](research/2026-12-16-asheville-title-wholesale-gaps.md): added **Ctrl**, **Freehand**, and **Dulce** with independently sourced game specifications and confirmed Asheville designer connection. Their US retailer wholesale routes remain unverified; Asmodee **Canada** listing for Ctrl is explicitly not a US-ordering claim. Button Shy's **Championland: Track & Field** print-and-play version is not a shelf-ready wholesale title.
- Printing a selected shortlist now includes games hidden by active filters, and restores the catalog afterward.

- [Pandasaurus Direct research](research/2026-12-16-wholesale-stock-conflicts.md): stock records for *Sandcastles* contradict between the publisher's first-party wholesale export and individual product page. The app shows both dated sources instead of asserting in-stock availability.
- New GDofNC entries: *Sandcastles* and backordered *Beasts*. Also added the separately listed family-friendly *Smug Owls* expansions *Pompous Owls* and *Poser Owls*, prominently marked as requiring the base game. Individual expansion-pack wholesale availability is not established.

## Important scope and qualifications

Track designers, publishers, specific retail editions, awards, location, and ordering routes independently. GDofNC is the primary discovery community, but other North Carolina creators and publishers are included.

Published is not necessarily in print; wholesale-listed is not necessarily in stock; a publisher's North Carolina mailing address does not establish its operating headquarters. Notably, Calliope Games currently lists a Spindale postal address while its Faire storefront says Redmond, Washington: its location is unresolved. Each ordering claim has source links and should be checked with the supplier.

The present catalog is **a researched starter set, not a comprehensive, live-stock database**. No designer contact details are exposed without consent.

See [project plan](docs/plan.md), [session log](docs/session-log.md), and [research standards](docs/research-method.md).

## December 17 buyer procurement improvement

- Export selected games as a spreadsheet-ready CSV with separate supplier leads and caveats, even if selected products are hidden under current filters; this is **not** a purchase order or a live inventory report.
- [Current supplier research](research/2026-12-17-buyer-export-and-retailer-pilot.md) now authenticates Runaway Parade's Faire referral directly from its own retailer page and records the separate ACD preorder lead for the *Critter Kitchen: À La Cart* expansion without claiming base-game or current stock availability.

## December 17 edition-level purchasing correction

- [Calliope edition identity evidence](research/2026-12-17-calliope-edition-wholesale-identity.md): Red and Purple Roll For It! are **separate wholesale-listed boxes**, each 2–4 players; both together serve up to eight. Faire trade codes **CLP123** and **CLP125** differ from Calliope's consumer-page forms **CLP123Red** and **CLP125Purple**. The new Purple record and corrected Red route are buyer-research leads, **not verified current stock**, and Calliope remains postal-only for North Carolina geography.
- The live review date shown in the website now comes from the catalog data. The tested PDF publication job is protected against concurrent updates to the main branch.

## December 17 supplier-first discovery: two more North Carolina games

- The [August 5, 2026 Asmodee USA active catalog](https://www.asmodeena.com/ausa_active-08052026.pdf#page=41), linked by the [official retailer page](https://www.asmodeena.com/), names **Boxtop Pinball: Haunted House** (PANBTPHH, 4 per case) and **The Wolves** (PAN202203, 6 per case), both designed in part by GDofNC members. The former was nominated for a **2024 Board Game Quest Most Innovative Game award**, not declared the winner.
- **Both have publisher-side availability warnings**: the named Pandasaurus Direct wholesale page for Boxtop is marked sold out; the Wolves consumer page is out of stock. No distributor account-specific current inventory has been established. Both appear in the catalog as research leads but are excluded from the automatic starter shelf. A retailer can still inspect the title-specific distributor identity and request trade availability.
- [Evidence, supplier contradictions and hostile reviews](research/2026-12-17-asmodee-usa-reverse-matching.md). Research coverage is now **23/105 GDofNC title leads**, with **31 game/edition catalog records**.

## December 17 authenticated distributor reverse-match: three existing games

- [New trade-route investigation](research/2026-12-17-asmodee-current-trade-gaps.md): the [official Asmodee US specialty-retailer site](https://www.asmodeena.com/) now links an [active trade catalog](https://www.asmodeena.com/ActiveCatalog.pdf) naming **Critter Kitchen** (CA05-GAMS-EN; 5/case), **Sandcastles** (PANSANDCORE; 6/case), and **Beasts** (PANBEASTCORE; 6/case). Each is an **individual product listing**, not confirmed warehouse stock or trade-account eligibility.
- Corrected **Critter Kitchen** to credit **both Alex Cutler and Peter C. Hayward**, while attributing the verified North Carolina connection only to Cutler. The original publisher is Cardboard Alchemy; the US trade catalog lists Lucky Duck Games as its studio. The standard-edition trade code and barcode are now explicit.
- Marked **Sandcastles** distributor MSRP **$24.95** separately from the publisher's **$19.95 consumer price**; do not derive wholesale margin from those numbers. Consumer-side sold-out/unavailable warnings keep Critter Kitchen and already-flagged products out of automated starter shelves. Buyers can still search and export supplier codes for account-specific inquiry.
- Catalog remains **31 editions / 23 GDofNC title leads**. Catalog and browser smoke tests now check these precise trade identities and retail risk warnings. Publication and real-device testing remain separate gates.
- Repaired **all seven Asmodee USA buyer links** to the [official current-linked Active Catalog](https://www.asmodeena.com/ActiveCatalog.pdf). Older dated deep links can redirect or have shifting page numbers; search by the item code shown on each card. Buyer warnings now appear **before** distributor links, and channel observations say whether they came from consumer or wholesale pages.
