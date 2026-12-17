# Publish the retailer catalog with GitHub Pages

The application is a static site: `index.html` fetches `data/catalog.json` relative to its own URL. No server code, database, build command or paid hosting is required.

## One-time publication setting

In the GitHub repository, open **Settings → Pages → Build and deployment**. Select **Deploy from a branch** as the source, choose **main** and **/(root)**, then save. This publishes the repository's root files and updates the site when subsequent commits reach `main`.

Expected address: **https://udeudeude.github.io/NC-games-on-shelves/**

[GitHub's official documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

This repository's connected GitHub actions can edit code and verify commits, but currently do not expose the repository Pages enablement setting. The site's actual public availability must be checked after configuration; do not state that it is live based only on committing source files.

## Downloadable catalog while Pages is disabled

Download [NC-Games-On-Shelves-Offline.html](../dist/NC-Games-On-Shelves-Offline.html) using GitHub's **Download raw** button, then open the saved `.html` file in a desktop browser. It embeds the game dataset, so browsing, filters, shortlists, CSV exports and supplier inquiry drafting require no local server or internet. Its banner shows a research snapshot date and stresses that prices, stock and ordering terms must be verified.

Local `file:` URLs are not shareable across devices and might disclose the buyer's private directory path. The standalone copy deliberately disables share-link creation and guards its handler; the buyer can export a CSV instead. External supplier/product/PDF links need internet. **iPhone/iPad Files and Safari have not been physically tested.** This download is an interim working resource, not a replacement for hosted web catalog testing.

`scripts/build_standalone.py` deterministically generates the file from the same `index.html` and `data/catalog.json` as the online app. GitHub Actions executes real offline interactions with all catalog network requests forbidden, checks deterministic output and publishes the verified file alongside the one-page PDF.

## Public flyer without Pages

The [one-page retailer PDF](https://raw.githubusercontent.com/udeudeude/NC-games-on-shelves/main/flyer/NC-Games-On-Shelves.pdf) has its own public raw-file address, independent of the website. After successful validation of a push to `main`, the verification workflow commits the tested binary to `flyer/` **only if the bytes changed**. The browser's PDF link points to that file even before Pages is enabled. Publication uses a token scoped to repository contents on the default branch, not pull requests. The first publishing workflow passed [run 50002276097](https://github.com/udeudeude/NC-games-on-shelves/actions/runs/50002276097) on December 17, 2026 and the PDF is present in the public repository. Still test the raw-file link on the target retailer device before mass distribution.

## Acceptance checks on the actual site

1. Load on phone and desktop. The page should show game cards, not raw JavaScript text after the footer.
2. Search for *Sky 5* and select it. Filter to ACD Distribution; it should remain.
3. Select *Tsuro* using the unfiltered view, then filter to ACD. *Tsuro* should disappear from the catalog view but remain in the saved shortlist; **Print selected games** must include it.
4. While *Tsuro* is selected but hidden by the ACD filter, choose **Download buyer list (CSV)**. Open the file in a spreadsheet and verify it contains *Tsuro*, each of its documented supplier leads, and the caveat about Calliope's unresolved North Carolina location, but not the unselected ACD games. Treat it as a research sheet, not an order.
5. Select two titles, choose **Copy shelf link**, open it in another tab or device and confirm the exact two selections reappear. When the clipboard is blocked, manually select and copy the visible link. It contains public catalog IDs, not private dealer data.
6. Cancel/finish printing and confirm the original filter view returns.
7. Open the **View one-page retailer PDF** link; confirm it displays the six-title, single-page handout without logging in to GitHub.
8. Verify that supplier links go to authentic domains and open the expected product or supplier page. Never enter dealer credentials via a domain that has not been independently authenticated.
9. Do not mistake a successful app smoke test or a title-specific wholesale listing for validated live distributor inventory.

## Automated checks

The `Verify catalog and PDF` workflow runs unit and discovery tests, validates browser JavaScript syntax, executes a JavaScript interaction smoke test, builds a one-page PDF, and confirms that it is one page. A successful workflow tests committed code and now attempts to publish a public PDF on main; it does not activate hosting or provide proof of the hosted site's performance.
