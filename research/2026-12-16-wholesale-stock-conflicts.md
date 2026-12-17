# Retail-path verification: Pandasaurus and Smug Owls expansions

Research checked **2026-12-16**. This is a dated evidence snapshot, not a live stock feed.

## Pandasaurus Direct: a useful counterexample to trusting a single stock badge

- [Pandasaurus Direct catalog export](https://pandasaurusdirect.com/pages/catalog) currently supplies SKU, barcode, wholesale price, suggested retail price, case pack, stock label, quantity, and product page. It is a first-party **retailer wholesale** source, more commercially actionable than general consumer listings.
- [Wholesale program](https://pandasaurusdirect.com/) advertises 50% of suggested retail price, case quantities, free freight at $250, and new-account review on first order. Verify terms before purchasing.
- [Distribution partner list](https://pandasaurusdirect.com/pages/international-distributors-pandasaurus-games) names ACD, Asmodee North America, and PHD in the United States. **This does not prove that any particular title is currently carried by those distributors.** The catalog app should show only title-level verified routes.
- **Sandcastles**, by GDofNC designer **Alex Cutler**: the [live wholesale export](https://pandasaurusdirect.com/pages/catalog) showed SKU `PANSANDCORE`, UPC `850059057483`, wholesale **$9.98**, MSRP **$19.95**, case pack **6**, and stock status **In stock (500+)** when checked. **However the [individual wholesale product page](https://pandasaurusdirect.com/products/sandcastles) simultaneously said “Sold out.”** This inconsistency makes immediate orderability **unverified**. A retailer should check the publisher portal before ordering rather than relying on the export. The [publisher consumer page](https://pandasaurusgames.com/products/sandcastles) and [BoardGameGeek](https://boardgamegeek.com/boardgame/469599/sandcastles) say 2–6 players, ages 8+, 20 minutes. [GDofNC's Alex Cutler profile](https://gdofnc.herokuapp.com/users/alex-cutler) identifies Wake Forest, NC (Triangle).
- **Beasts**, by GDofNC designer **Clarence Simpson**: [wholesale export](https://pandasaurusdirect.com/pages/catalog) lists SKU `PANBEASTCORE`, UPC `850059057346`, wholesale **$8.98**, MSRP **$17.95**, case pack **6**, **Backordered**. Its [wholesale product page](https://pandasaurusdirect.com/products/beasts) says “Sold out.” Do **not** recommend as immediately orderable. There is also a product-specification conflict: the wholesale page says **ages 12+, 2–6 players**; the [publisher's consumer page](https://pandasaurusgames.com/products/beasts) says **ages 8+, 2–5 players**, while the [GDofNC game listing](https://gdofnc.herokuapp.com/games/beasts) says **ages 12+, 2–5 players**. Record this contradiction and ask the publisher about the current box printing before marketing by age. Conservative public display: 12+, 2–5, with warning.
- **Ctrl** by Asheville designer Julio E. Nazario is *not* listed in the checked wholesale export (absence is **not** proof of discontinued production). [A retail product page](https://www.gamenerdz.com/ctrl) supplies SKU `PAN202007`, UPC `854382007597`, ages 7+, 2–4 players, 20 minutes, and shows a consumer add-to-cart path; a **retail listing is not a wholesale purchasing route**. Need title-level ACD/Asmodee/PHD lookup.
- This is important for the storefront interface: keep **title-level wholesale listing** separate from **current stock**, **retail availability**, and **publisher-wide distributor partnerships**.

## Asheville-designed Smug Owls expansions: family-friendly versus adults-only

- [Runaway Parade's official family-friendly two-pack](https://www.runawayparade.com/shop/p/smug-owls-card-game-expansion-family-friendly-pack) comprises **Poser Owls** and **Pompous Owls**, each with 18 cards and a cardboard owl. Publisher credits **Mike Belsole and Grace Kendall** for the expansions. Both require the **Smug Owls** base game; they are not independent game boxes.
- [Publisher shop](https://www.runawayparade.com/shop) lists individual Poser and Pompous packs ($8.99 each), and the combined family-friendly two-pack ($17.99 listed regular price; sale price subject to change).
- [Publisher retailer page](https://www.runawayparade.com/retailers) offers a retail order form and explicitly links to its [Faire storefront](https://runawayparadegames.faire.com/); [Faire brand catalog](https://external.faire.com/brand/b_eds28822xu) lists *Smug Owls Expansion Packs* as a **range**, but the source does **not** establish separate wholesale availability for each named pack. Retailers must ask before ordering named packs.
- [Smut Owls](https://www.runawayparade.com/shop) is an **adults-only** expansion and must not be grouped into a child/family selection. Treat its appropriateness separately, and only add it after verifying the publisher's recommended age and commercial route.
- Geographic attribution: [GDofNC lists Mike Belsole in its Asheville chapter](https://gdofnc.herokuapp.com/users/michael-belsole-iii). This is a designer connection, not a statement that Runaway Parade Games is headquartered in Asheville.

## Buyer-facing takeaway

1. Offer **Pandasaurus Direct** as a separate wholesale route and supplier filter, not as an inferred ACD route.
2. Display explicit conflict warnings on titles for which a first-party export and its linked product page disagree.
3. Mark expansion products as **requiring Smug Owls** in the catalog and the printable shortlist.
4. Keep **Beasts** out of the default published-product shortlist because the direct channel is backordered.
5. Investigate distributor-specific availability next, and consider a **supplier verification date** in each route's data model.
