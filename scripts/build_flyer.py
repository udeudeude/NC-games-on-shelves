#!/usr/bin/env python3
"""Build a one-page retailer handout from data/catalog.json.

Usage:
  python scripts/build_flyer.py [catalog.json] [output.pdf]

Requires reportlab. Never treats wholesale listings as live stock.
"""
import json
import sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

IDS = [
    "smug-owls", "sky-5", "dont-botch-broccoli",
    "mountain-goats-legacy", "off-with-their-heads", "a-place-for-all-my-books",
]
HOOKS = {
    "smug-owls": "Answer improbable riddles together.",
    "sky-5": "Pocket-size push-your-luck cards.",
    "dont-botch-broccoli": "A five-minute simultaneous card game.",
    "mountain-goats-legacy": "Accessible evolving dice adventure.",
    "off-with-their-heads": "Interactive reveal-and-write strategy.",
    "a-place-for-all-my-books": "Cozy book organizing for readers & gamers.",
}
DARK = HexColor("#16382E")
GREEN = HexColor("#D8E6A4")
CREAM = HexColor("#F7F7F0")
MUTED = HexColor("#4F6A5D")
BORDER = HexColor("#D8E0D7")
BLACK = HexColor("#172C25")

def setup_fonts():
    root = Path("/usr/share/fonts/truetype/dejavu")
    try:
        pdfmetrics.registerFont(TTFont("Sans", str(root / "DejaVuSans.ttf")))
        pdfmetrics.registerFont(TTFont("SansBold", str(root / "DejaVuSans-Bold.ttf")))
        pdfmetrics.registerFont(TTFont("Serif", str(root / "DejaVuSerif.ttf")))
    except Exception:
        return "Helvetica", "Helvetica-Bold", "Times-Roman"
    return "Sans", "SansBold", "Serif"

def wrap(text, font, size, width):
    words = str(text).split()
    lines, line = [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if line and pdfmetrics.stringWidth(candidate, font, size) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines

def print_lines(c, text, x, y, width, font, size, leading, max_lines=None):
    lines = wrap(text, font, size, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    c.setFont(font, size)
    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y

def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/catalog.json")
    dest = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("flyer/NC-Games-On-Shelves.pdf")
    data = json.loads(src.read_text(encoding="utf-8"))
    lookup = {g["id"]: g for g in data["games"]}
    missing = set(IDS) - set(lookup)
    if missing:
        raise ValueError(f"Missing flyer game records: {sorted(missing)}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    regular, bold, serif = setup_fonts()
    c = canvas.Canvas(str(dest), pagesize=(612, 792), pageCompression=1, invariant=1)
    c.setTitle("North Carolina Games | Retailer Starter Shelf")
    c.setAuthor("NC Games on Shelves")
    c.setFillColor(CREAM)
    c.rect(0, 0, 612, 792, stroke=0, fill=1)

    # Top band
    c.setFillColor(DARK)
    c.rect(0, 634, 612, 158, stroke=0, fill=1)
    c.setFillColor(GREEN)
    c.setFont(bold, 9)
    c.drawString(37, 750, "NORTH CAROLINA GAMES  /  FOR RETAILERS")
    c.setFillColor(HexColor("#FFFFFF"))
    c.setFont(serif, 29)
    c.drawString(36, 704, "World-class games.")
    c.setFillColor(GREEN)
    c.drawString(36, 669, "North Carolina roots.")
    c.setFillColor(HexColor("#DFEBE4"))
    c.setFont(regular, 9)
    c.drawString(37, 646, "Six researched leads with practical ordering channels. Start a local-games shelf.")

    # Buyer-facing eyebrow
    c.setFillColor(BLACK)
    c.setFont(bold, 11)
    c.drawString(37, 612, "AN EASY FIRST ASSORTMENT")
    c.setFillColor(MUTED)
    c.setFont(regular, 8)
    c.drawRightString(575, 613, f"Research checked {data.get('researchedOn', '2026-12-16')}")

    left, gap, cw, ch = 37, 14, 262, 130
    top = 594
    for i, id_ in enumerate(IDS):
        g = lookup[id_]
        col, row = i % 2, i // 2
        x = left + col * (cw + gap)
        y = top - (row + 1) * (ch + 9)
        c.setStrokeColor(BORDER)
        c.setFillColor(HexColor("#FFFFFF"))
        c.roundRect(x, y, cw, ch, 7, stroke=1, fill=1)
        c.setFillColor(MUTED)
        c.setFont(bold, 7.4)
        region = ("ASHEVILLE CHAPTER AFFILIATE" if "Asheville chapter" in g["region"] else "ASHEVILLE DESIGNER") if "Asheville" in g["region"] else (
            "NC ADDRESS ONLY - STATUS UNCLEAR" if g["connection"] == "publisher-postal" else "NC DESIGNER")
        c.drawString(x+11, y+ch-16, region)
        c.setFillColor(BLACK)
        name = g["name"].replace(": The Game of the Path", "")
        ntop = print_lines(c, name, x+11, y+ch-35, cw-22, bold, 12.0, 14, 2)
        c.setFillColor(MUTED)
        c.setFont(regular, 7.7)
        players = str(g['players'][0]) if g['players'][0] == g['players'][1] else f"{g['players'][0]}-{g['players'][1]}"
        minutes = str(g['minutes'][0]) if g['minutes'][0] == g['minutes'][1] else f"{g['minutes'][0]}-{g['minutes'][1]}"
        desc = f"{g['age']}+  |  {players} players  |  {minutes} min" if g["age"] is not None else "Age not yet verified"
        c.drawString(x+11, ntop-2, desc)
        c.setFillColor(BLACK)
        pub = print_lines(c, "Publisher: "+g["publisher"], x+11, ntop-16, cw-22, regular, 8.0, 10, 1)
        c.setFillColor(MUTED)
        c.setFont(regular, 7.4)
        price = f"MSRP ${g['msrp']}" if g["msrp"] is not None else "MSRP not yet verified"
        sku = g.get("sku") or "SKU pending"
        c.drawString(x+11, y+47, price + "  |  " + sku)
        c.setFillColor(BLACK)
        c.drawString(x+11, y+33, HOOKS[id_])
        route = g["routes"][0] if g["routes"] else None
        def short_route(name):
            if name.startswith("Runaway Parade"): return "Runaway Parade"
            if name.startswith("Faire"): return "Faire"
            if name == "Calliope retailer registration": return "Calliope direct"
            if name == "ACD Distribution": return "ACD"
            return name.replace(" Wholesale", "")
        route_text = ("Order: "+", ".join(short_route(r['name']) for r in g["routes"][:2])) if route else "Order: route still being verified"
        c.setFillColor(HexColor("#226246"))
        print_lines(c, route_text, x+11, y+16, cw-22, bold, 8, 10, 1)
        if route:
            c.linkURL(route["url"], (x+11,y+8,x+cw-9,y+27), relative=0)
        c.linkURL(g["product"], (x+6,y+32,x+cw-6,y+ch-4), relative=0)

    # Two-piece bottom band: credibility and conversion
    c.setFillColor(DARK)
    c.roundRect(37, 110, 538, 56, 7, stroke=0, fill=1)
    c.setFillColor(GREEN)
    c.setFont(bold, 10)
    c.drawString(49, 143, "Already order from ACD, Allplay or Faire?")
    c.setFillColor(HexColor("#E8F2EB"))
    c.setFont(regular, 8.2)
    c.drawString(49, 126, "Use existing wholesale channels where listed; confirm price and inventory before ordering.")

    c.setFillColor(BLACK)
    c.setFont(bold, 9.4)
    c.drawString(37, 91, "Award-winning local creativity")
    c.setFillColor(MUTED)
    c.setFont(regular, 8.2)
    c.drawString(37, 76, "Smug Owls (Asheville chapter designer): Origins Best Party/Social Game winner (2023).")
    c.drawString(37, 63, "A Place for All My Books: the standard edition is listed at ACD as SND1025.")
    c.setStrokeColor(BORDER)
    c.line(37, 49, 575, 49)
    c.setFillColor(MUTED)
    c.setFont(regular, 7.4)
    c.drawString(37, 35, "Order: acdd.com  |  allplay.com/wholesale  |  runawayparade.com/retailers  |  faire.com")
    c.drawString(37, 24, "Research & catalog: github.com/udeudeude/NC-games-on-shelves")
    c.linkURL("https://github.com/udeudeude/NC-games-on-shelves", (37,30,520,45), relative=0)
    c.save()
    print(dest)

if __name__ == "__main__":
    main()
