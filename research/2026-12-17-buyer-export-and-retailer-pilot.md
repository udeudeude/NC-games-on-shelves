# 2026-12-17 — Retailer export, supplier referrals, and next pilot

## Buyer workflow shipped
The catalog supports an exportable buyer research sheet for selected games. Each game generates one row per documented channel, or an explicit "No verified wholesale route" row. The CSV includes edition/product codes, age, region, publisher, supplier link, route certainty, base-game requirement, and material caveats. It is a **research sheet**, not a purchase order, wholesale price quote, supplier stock confirmation, or assurance of retailer eligibility. The CSV escapes spreadsheet formula triggers, preserves UTF-8 encoding and honors selected titles that are hidden by the current filter.

## Reverified official Runaway Parade referral (December 17)
- **Publisher's live retailer page:** https://www.runawayparade.com/retailers
- On December 17, this first-party page displayed a retail order form and a **direct Faire referral** to https://runawayparadegames.faire.com/.
- The direct referral is publisher-authenticated, but it is not a title-by-title inventory feed. Updated the Smug Owls base record's Faire link to this specific referral and qualified the general retailer inquiry route. **Neither link establishes current Smug Owls stock.**
- **The publisher's Smug Owls catalog:** https://www.runawayparade.com/shop/smug-owls-card-game shows base game, two family-friendly packs, and an adults-only Smut Owls pack. It does not establish that each is separately available to wholesale buyers.
- Investigate whether the family-friendly two-pack can be ordered as a wholesale line. Do not bundle Smut Owls into an 8+ retailer pitch.

## ACD expansion lead, not an orderable base game
- Authenticated domain: https://www.acdd.com/critter-kitchen-a-la-cart-expansion/
- The indexed ACD entry names **Critter Kitchen: A La Cart Expansion**, manufacturer Cardboard Alchemy, **SKU CA05ALACEN**, **UPC 5905965251175**, listed **MSRP $28**, and a **November 3, 2026 order-by date**.
- This is an **expansion**, not the Critter Kitchen base game. Its order-by date has passed. Its 'Preorder' category is not evidence of available stock today, and the base edition cannot be presumed to share this distribution route.
- Keep the lead in research until edition identity, actual dealer availability, and a shelf-suitable dependency explanation are confirmed.

## Prospective pilot, not an established relationship
- A feasible local test venue is The Wyvern's Tale, 347 Merrimon Ave, Asheville. Its current public information https://bio.site/TheWyvernsTale describes retail board games and dedicated demo tables and events.
- Pilot hypothesis: ask a store buyer to create a six-game shelf list and identify two titles available from their existing distributors; measure time to viable supplier requests, unsupported availability claims, and whether the buyer can print or export a usable sheet. No outreach or partnership has been initiated.

## Adversarial checks
1. Buyer: Before export, shortlisting only produced a printed set of cards; that was cumbersome for actual item-code procurement. CSV now creates an editable research sheet with channel links and SKU.
2. Reader: Users could confuse inquiry and confirmed wholesale. The export retains precise route type/certainty, flags missing routes, and says it is not a purchase order or live stock report.
3. Domain specialist: CSV cells starting with spreadsheet formulas can execute in a buyer's application. Escaped dangerous prefixes; added an executable test. Also authenticated Faire via the official publisher instead of an arbitrary search result.

## Next
Resolve the unhosted live website (GitHub Pages currently requires repository configuration); test CSV downloads in Safari and actual spreadsheet software; pursue title-level distributor details for Asheville games without conflating historical catalog entries with present stock.


## December 17 first-party retailer evidence and shelf-builder test
- Runaway Parade's [official Smug Owls retailer map](https://www.runawayparade.com/smugowlsretail), checked December 17, lists **Well Played (Asheville, NC)** among stores carrying *Smug Owls*. This is publisher-reported local retail placement, not independently reverified shelf inventory or an established project relationship. Do not present it as real-time stock or a partnership.
- Added a one-click supplier-listed starter shelf. It uses active age, region, text, and supplier filters, and replaces a shortlist only when eligible matches exist. It suggests up to six published standalone products with specific wholesale listings, excludes contested location-only ties, expansions and supplier backorder/sold-out snapshots, and cautions that listings are not stock.
- Behavioral tests exercise six-item selection, eligibility exclusions, narrower ACD-only selection, zero-match preservation and feedback reset. Actual Safari and retailer order-placement trials are still outstanding.
