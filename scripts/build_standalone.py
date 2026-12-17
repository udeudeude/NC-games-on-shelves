#!/usr/bin/env python3
"""Build a standalone retailer catalog with no dependency on a local web server."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist" / "NC-Games-On-Shelves-Offline.html"
FETCH = "fetch('./data/catalog.json')"
SHARE = "$('share').addEventListener('click',async()=>{"
MAIN = '<main class="wrap" id="catalog">'
STYLE = '\n.offline-note{padding:13px 18px;border:1px solid #e0c58f;border-radius:7px;background:#fff7df;margin:0 0 24px;font-size:14px;color:#543d17}\n@media print{.offline-note{display:none}}\n'
HOOK = ("$('share').disabled = true;\n"
        "$('share').title = 'Sharing links requires a publicly hosted catalog.';\n"
        "$('share').textContent = 'Share requires hosted catalog';\n"
        + SHARE + "\n"
        " if(new URL(window.location.href).protocol==='file:'){\n"
        "  $('shelf-message').textContent='Shelf links require a hosted catalog. Export your buyer list instead.';\n"
        "  return;\n"
        " }")


def render(index: str, catalog: str) -> str:
    data = json.loads(catalog)
    if not data.get("games") or not data.get("researchedOn"):
        raise ValueError("Catalog lacks games or snapshot date")
    for mark in (FETCH, SHARE, MAIN, "</style>", "<body>"):
        if index.count(mark) != 1:
            raise ValueError("Expected exactly one marker " + mark)
    encoded = (catalog.strip().replace("&", r"\u0026")
               .replace("<", r"\u003c").replace(">", r"\u003e")
               .replace("\u2028", r"\u2028").replace("\u2029", r"\u2029"))
    notice = ('<div class="offline-note" role="note"><strong>Offline research copy.</strong> '
              'This catalog is a snapshot dated ' + data["researchedOn"] +
              '. Game details, supplier links and the separate PDF require internet access. '
              'Verify every current price, edition and stock claim with an authenticated '
              'distributor before ordering.</div>')
    result = (index.replace(FETCH, "Promise.resolve({ok:true,json:async()=>(" + encoded + ")})")
              .replace(MAIN, MAIN + "\n" + notice)
              .replace(SHARE, HOOK)
              .replace("</style>", STYLE + "</style>")
              .replace("<body>", '<body data-catalog-mode="offline">'))
    if FETCH in result or result.count("<script>") != 1 or not result.rstrip().endswith("</body></html>"):
        raise ValueError("Offline document is malformed")
    return result


def main() -> None:
    result = render((ROOT/"index.html").read_text(encoding="utf-8"),
                    (ROOT/"data/catalog.json").read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(result, encoding="utf-8")
    print("Built", OUTPUT.relative_to(ROOT), len(result.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
