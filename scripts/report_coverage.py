"""Build a reproducible coverage report from GDofNC's discovery roster.

The TSV is an *as-listed discovery inventory*, not a wholesale catalog.
Run: python scripts/report_coverage.py
Check: python scripts/report_coverage.py --check
"""
import argparse
import csv
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROSTER = ROOT / "research/gdofnc-published-upcoming.tsv"
CATALOG = ROOT / "data/catalog.json"
REPORT = ROOT / "research/gdofnc-coverage.md"

ASHEVILLE_PROFILES = {
    "Mike Belsole": "https://gdofnc.herokuapp.com/users/michael-belsole-iii",
    "Julio E. Nazario": "https://gdofnc.herokuapp.com/users/julio-nazario",
    "Quentin Burleson": "https://gdofnc.herokuapp.com/users/quentin-burleson",
}


def normalize(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("’", "'"))
    return " ".join("".join(c for c in s if not unicodedata.combining(c)
                    and (c.isalnum() or c.isspace())).split())


def load_roster():
    with ROSTER.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    required = {"title", "gdofnc_stage", "designers_as_listed",
                "publisher_as_listed", "source_url", "captured_date"}
    if not rows or any(set(row) != required for row in rows):
        raise ValueError("GDofNC roster schema mismatch or empty")
    if any(row["gdofnc_stage"] not in {"published", "upcoming"} for row in rows):
        raise ValueError("Unexpected stage")
    titles = [normalize(row["title"]) for row in rows]
    if len(titles) != len(set(titles)):
        raise ValueError("Duplicate GDofNC title")
    return rows


def make_report():
    rows = load_roster()
    games = json.loads(CATALOG.read_text(encoding="utf-8"))["games"]
    catalog_titles = {normalize(g["name"]) for g in games}
    covered = [r for r in rows if normalize(r["title"]) in catalog_titles]
    missing = [r for r in rows if normalize(r["title"]) not in catalog_titles]
    current = [r for r in rows if r["gdofnc_stage"] == "published"]
    regional = [r for r in missing
                if any(d.strip() in ASHEVILLE_PROFILES for d in r["designers_as_listed"].split(";"))]
    by_pub = {}
    for r in missing:
        if r["gdofnc_stage"] == "published":
            by_pub.setdefault(r["publisher_as_listed"] or "(no publisher listed)", []).append(r["title"])
    output = [
        "# GDofNC discovery coverage",
        "",
        "Generated from [the as-listed GDofNC roster](gdofnc-published-upcoming.tsv) "
        "and [the verified retailer catalog](../data/catalog.json).",
        "",
        "**Important:** GDofNC's published/upcoming classifications are not current-stock "
        "or distributor confirmations. Rows may be expansions or editions rather than "
        "standalone retail products. The roster lists only designers shown on GDofNC's "
        "index and is not exhaustive of all co-designers.",
        "",
        f"- Discovery entries from GDofNC: **{len(rows)}** "
        f"({len(current)} published, {len(rows)-len(current)} upcoming as listed).",
        f"- Direct title matches already in curated catalog: **{len(covered)}**.",
        f"- Uncurated leads: **{len(missing)}** "
        f"({sum(r['gdofnc_stage']=='published' for r in missing)} published, "
        f"{sum(r['gdofnc_stage']=='upcoming' for r in missing)} upcoming as listed).",
        "",
        "A title match is **not** equivalent to commercial verification; "
        "the curated catalog can also contain independent North Carolina publishers "
        "and multiple editions of one work.",
        "",
        "## Asheville-linked leads to research next",
        "",
        "Based on GDofNC profiles for "
        + ", ".join(f"[{d}]({url})" for d,url in ASHEVILLE_PROFILES.items())
        + ". Chapter affiliation is not always proof of current residence.",
        "",
        "| Title | Stage as listed | Designer(s) | Publisher as listed |",
        "| --- | --- | --- | --- |",
    ]
    for r in sorted(regional, key=lambda r:(r["gdofnc_stage"]!="published", r["title"].lower())):
        output.append(f"| {r['title']} | {r['gdofnc_stage']} | "
                      f"{r['designers_as_listed']} | {r['publisher_as_listed'] or 'not listed'} |")
    output += [
        "",
        "## Remaining uncurated published leads by publisher",
        "",
        "Publisher names are **as listed**, not verified current contractual relationships. "
        "Follow each title to the original publisher and a distributor's specific item listing "
        "before adding a purchasing route.",
        "",
    ]
    for publisher, titles in sorted(by_pub.items(), key=lambda item:(-len(item[1]), item[0].lower())):
        output.append(f"### {publisher} ({len(titles)})")
        output.append(", ".join(sorted(titles, key=str.lower)) + ".")
        output.append("")
    upcoming = [r for r in missing if r["gdofnc_stage"] == "upcoming"]
    output += [
        "## Uncurated upcoming leads (not yet retailer-orderable)",
        "",
        ", ".join(sorted((r["title"] for r in upcoming), key=str.lower)) + ".",
        "",
        "## Source and maintenance",
        "",
        "- Primary index: https://gdofnc.herokuapp.com/games (captured December 16, 2026).",
        "- The retailer catalog deliberately excludes unverified purchasing leads.",
        "- Revisit the index for additions and status changes. Do not infer live availability "
          "from the historical stage recorded in this ledger.",
        "",
    ]
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if report is stale")
    args = parser.parse_args()
    expected = make_report()
    if args.check:
        if not REPORT.exists() or REPORT.read_text(encoding="utf-8") != expected:
            raise SystemExit("Coverage report stale; run python scripts/report_coverage.py")
        print("Coverage report verified.")
    else:
        REPORT.write_text(expected, encoding="utf-8")
        print("Wrote", REPORT)


if __name__ == "__main__":
    main()
