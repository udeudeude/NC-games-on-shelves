# Project plan

## Goal
Help stores, initially in Asheville and Western North Carolina, stock excellent North Carolina-designed and North Carolina-published games.

## Alternatives considered
- Flyer only: persuasive but not actionable enough.
- Encyclopedia: comprehensive but weak retail utility.
- Wholesale lookup only: practical but lacks regional storytelling.
- **Chosen hybrid:** curated retailer catalog, concise flyer, and opt-in designer demo connections, backed by broad research.

## Research workstreams
1. Systematically enumerate GDofNC designers, publishers, and published games.
2. Identify independent North Carolina designers and publishers, especially How to Steam Broccoli and Calliope Games.
3. Independently verify geography and distinguish current from historical connections.
4. Resolve games versus editions and retail products; document age, players, duration, awards, and availability.
5. Map ordering channels in both directions: game-to-distributor and distributor-to-North-Carolina-game.
6. Build retailer filters including 'I already order from this distributor'.
7. Generate one-page PDF from the same verified data; later support retailer-specific flyers.
8. Seek opt-in designer demo participation.

## Geographic tiers
Asheville; Buncombe County; nearby Western North Carolina counties; broader Western North Carolina; rest of state. Record evidence rather than infer location from membership.

## Hourly session routine
Read previous session log and backlog; choose highest-impact uncertainty; research or build; verify sources and actual behavior; critique as buyer, reader, and wholesale specialist; fix top defects; commit changes and record next action. Occasionally test an unconventional retail channel.

## Delivery gates
Foundation -> discovery coverage -> commercial verification -> functional end-to-end app and PDF -> adversarial revision -> retailer testing.

## Metrics
Verified games and editions; confirmed North Carolina connections; current wholesale routes; distributor matches; documented awards; successful buyer tasks. Do not treat raw research volume as progress.

## Current state (December 17, 2026)
- Catalog: **31 product records**; GDofNC as-listed roster: **105 title leads**, 23 matched, 82 uncurated.
- Retail app: source prototype with filters, print shortlist, product/route-qualified buyer CSV export, and a supplier-specific wholesale availability inquiry draft for retailer follow-up; public hosting still unconfirmed. A generated downloadable self-contained HTML catalog now supports offline desktop browsing and buyer exports without a server.
- One-page flyer: a six-title starter shelf with supplier leads, generated and verified in GitHub Actions and now **published as a public binary** in `flyer/NC-Games-On-Shelves.pdf` after successful main-branch checks.
- Verified US catalog/product listings now include ACD (Sky 5, Off With Their Heads!, A Place for All My Books) and Asmodee USA (Chomp, A Message From the Stars, Boxtop Pinball: Haunted House, The Wolves, **Critter Kitchen, Sandcastles, Beasts**), plus multiple publisher and marketplace routes. Asmodee's official site links a mutable active catalog; December 17 checks and first-party cross-checks support the three newly matched codes, but dealer stock is unknown. See [December 17 trade-route investigation](../research/2026-12-17-asmodee-current-trade-gaps.md).
- **Buyer security:** A recently appeared GTS-lookalike domain remains unauthenticated. Only use wholesale domains verified against established company contacts and publisher referrals.

## Immediate next tasks
1. Verify a live US ordering path from an authenticated domain for additional **Asheville** games: Ctrl, Freehand, Dulce, Smug Owls expansion packs. Do not mistake 2021 Alliance history or Asmodee Canada for current US stock.
2. Follow the **official** GTS distributor website only and independently validate manufacturer/location. Never use or send buyers to an unverified lookalike site for accounts, identification, payment, or stock claims.
3. Verify account-specific US stock for Asmodee catalog titles **Critter Kitchen (CA05-GAMS-EN)**, **Sandcastles (PANSANDCORE)**, **Beasts (PANBEASTCORE)**, Boxtop Pinball: Haunted House (PANBTPHH) and The Wolves (PAN202203). Critter Kitchen and the other documented stock-risk products must stay out of automatic starter shelves; an active catalog listing cannot override first-party consumer-stock contradictions. Check Art Society and Dabble next.
4. Enable GitHub Pages and check the live website on Safari; the PDF is already independently downloadable from the repository. Pilot actual retailer buying tasks.
