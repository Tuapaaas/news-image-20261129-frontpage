#!/usr/bin/env python3
"""Compose the front page for 29 November 2026 into entry.png.

Reads hero.png (the original illustration generated for this entry),
lays out a newspaper front page with the day's eight stories and a
footer of briefs, and writes a deterministic 1024x1024 PNG.
Run from the repository root:  python3 tools/render.py
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1024, 1024

PAPER = (246, 234, 208)
INK = (22, 40, 63)
ORANGE = (194, 65, 12)
TEAL = (47, 111, 106)
RED = (168, 50, 38)
GOLD = (176, 124, 30)
CHIP = (232, 214, 176)
RULE = (22, 40, 63)

FONT_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pictogram(draw, kind, x, y, s, ink, accent):
    """Draw a small original pictogram inside a s x s box at (x, y)."""
    cx, cy = x + s // 2, y + s // 2
    if kind == "ballot":
        draw.rectangle([x + 8, y + 20, x + s - 8, y + s - 6], fill=ink)
        draw.rectangle([x + 12, y + 14, x + s - 12, y + 20], fill=accent)
        draw.rectangle([x + s // 2 - 2, y + 6, x + s // 2 + 2, y + 15], fill=ink)
    elif kind == "ship":
        draw.polygon([(x + 6, y + 26), (x + s - 6, y + 26),
                      (x + s - 12, y + s - 8), (x + 12, y + s - 8)], fill=ink)
        draw.rectangle([x + 14, y + 12, x + 20, y + 26], fill=accent)
        draw.rectangle([x + 24, y + 16, x + 30, y + 26], fill=accent)
        draw.arc([x + 4, y + s - 8, x + 16, y + s - 2], 0, 180, fill=accent, width=2)
        draw.arc([x + s - 16, y + s - 8, x + s - 4, y + s - 2], 0, 180, fill=accent, width=2)
    elif kind == "drone":
        draw.ellipse([cx - 6, cy - 4, cx + 6, cy + 4], fill=ink)
        for dx, dy in ((-14, -10), (14, -10), (-14, 10), (14, 10)):
            draw.line([cx, cy, cx + dx, cy + dy], fill=ink, width=2)
            draw.ellipse([cx + dx - 5, cy + dy - 3, cx + dx + 5, cy + dy + 3],
                         outline=accent, width=2)
        draw.ellipse([cx - 2, cy + 8, cx + 2, cy + 12], fill=accent)
    elif kind == "scales":
        draw.line([cx, y + 6, cx, y + s - 8], fill=ink, width=3)
        draw.line([x + 8, y + 12, x + s - 8, y + 12], fill=ink, width=3)
        for px in (x + 8, x + s - 8):
            draw.line([px, y + 12, px - 6, y + 24], fill=ink, width=2)
            draw.line([px, y + 12, px + 6, y + 24], fill=ink, width=2)
            draw.arc([px - 8, y + 20, px + 8, y + 30], 0, 180, fill=accent, width=3)
        draw.rectangle([cx - 8, y + s - 8, cx + 8, y + s - 5], fill=ink)
    elif kind == "burst":
        pts = []
        import math
        for i in range(16):
            r = 18 if i % 2 == 0 else 8
            a = math.pi * i / 8 - math.pi / 2
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        draw.polygon(pts, fill=accent)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    elif kind == "shield":
        draw.polygon([(cx, y + 6), (x + s - 8, y + 14), (x + s - 8, y + 24),
                      (cx, y + s - 6), (x + 8, y + 24), (x + 8, y + 14)],
                     outline=ink, width=3)
        draw.ellipse([cx - 7, cy - 5, cx + 7, cy + 9], fill=accent)
    elif kind == "leaf":
        draw.polygon([(cx, y + 6), (x + s - 8, cy), (cx, y + s - 6),
                      (x + 8, cy)], fill=TEAL)
        draw.line([cx, y + 8, cx, y + s - 8], fill=PAPER, width=2)
    elif kind == "note":
        draw.ellipse([x + 10, y + s - 16, x + 22, y + s - 6], fill=ink)
        draw.line([x + 21, y + s - 11, x + 21, y + 8], fill=ink, width=3)
        draw.line([x + 21, y + 8, x + 33, y + 14], fill=ink, width=3)
        draw.ellipse([x + 28, y + s - 22, x + 38, y + s - 12], fill=accent)


STORIES_LEFT = [
    ("ELECTION", "ballot", "SPAIN VOTES — RIGHT WINS",
     "Snap election puts conservatives first; far-right Vox nears "
     "government for the first time in 50 years."),
    ("ENERGY", "ship", "MINES IN THE STRAIT OF HORMUZ",
     "Iran says two oil tankers struck naval mines as a US blockade "
     "of its shipping continues."),
]

STORIES_RIGHT = [
    ("WAR", "drone", "DRONE NIGHT OVER UKRAINE",
     "Russia says it downed 1,246 drones overnight, a near-record; "
     "strikes kill at least 10."),
    ("JUSTICE", "scales", "DUTERTE ON TRIAL",
     "Ex-president Rodrigo Duterte, 81, faces trial at the "
     "International Criminal Court in The Hague."),
    ("CONFLICT", "burst", "MYANMAR AIRSTRIKES KILL 60+",
     "Military jets strike a wedding among other targets; the toll "
     "passes sixty dead."),
    ("GULF", "shield", "PAKISTAN TROOPS TO SAUDI ARABIA",
     "Pakistan deploys troops to the kingdom after Houthi missile "
     "attacks."),
    ("CLIMATE", "leaf", "COP31 ENDS WITHOUT FOSSIL FUELS",
     "Talks in Türkiye end with a text that never names them; "
     "three nations unveil their own exit plans."),
    ("CULTURE", "note", "MIKE LOVE DIES AT 85",
     "Beach Boys frontman and co-founder, the voice behind "
     "California pop, has died."),
]

BRIEFS = [
    "Israel: Netanyahu and Eisenkot hold unity talks",
    "Afghanistan: blast near a school in Asadabad kills 10 students",
    "Taiwan votes to end its nuclear-free policy",
    "Tribunal votes 18–3 against Argentina over Falklands drilling",
]


def story_block(draw, x, y, w, kicker, icon, headline, deck, hsize=25, dsize=17):
    """One headline + deck block with kicker and pictogram; returns height."""
    chip = 46
    draw.rounded_rectangle([x, y, x + chip, y + chip], radius=8, fill=CHIP,
                           outline=INK, width=1)
    pictogram(draw, icon, x, y, chip, INK, ORANGE)
    tx = x + chip + 12
    tw = w - chip - 12
    kf = font(FONT_SANS_B, 13)
    draw.text((tx, y + 1), kicker, font=kf, fill=ORANGE)
    hf = font(FONT_SERIF_B, hsize)
    lines = wrap(draw, headline, hf, tw)
    hy = y + 20
    for ln in lines:
        draw.text((tx, hy), ln, font=hf, fill=INK)
        hy += hsize + 4
    df = font(FONT_SANS, dsize)
    dlines = wrap(draw, deck, df, tw)
    dy = hy + 2
    for ln in dlines[:2]:
        draw.text((tx, dy), ln, font=df, fill=INK)
        dy += dsize + 5
    return dy - y


def main():
    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)

    # Outer frame
    draw.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    draw.rectangle([14, 14, W - 15, H - 15], outline=INK, width=1)

    # Masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(FONT_SERIF_B, 60)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 24), title, font=tf, fill=INK)
    draw.line([70, 102, 300, 102], fill=INK, width=2)
    draw.line([W - 300, 102, W - 70, 102], fill=INK, width=2)
    draw.polygon([(W // 2, 94), (W // 2 + 8, 102), (W // 2, 110), (W // 2 - 8, 102)],
                 fill=ORANGE)

    date_line = "SUNDAY 29 NOVEMBER 2026  •  THE WORLD'S NEWS IN ONE IMAGE"
    df = font(FONT_SANS_B, 20)
    dw = draw.textlength(date_line, font=df)
    draw.text(((W - dw) / 2, 118), date_line, font=df, fill=TEAL)
    draw.line([28, 150, W - 28, 150], fill=INK, width=2)

    # Lead art: the hero illustration, square, left column
    hero = Image.open(os.path.join(HERE, "hero.png")).convert("RGB")
    hero = hero.resize((500, 500), Image.Resampling.LANCZOS)
    page.paste(hero, (28, 162))
    draw.rectangle([28, 162, 528, 662], outline=INK, width=2)

    # Caption under the art
    cap = "The globe over Europe and the Middle East."
    cf = font(FONT_SERIF, 15)
    cw = draw.textlength(cap, font=cf)
    draw.text(((28 + 528 - cw) / 2, 668), cap, font=cf, fill=INK)

    # Left-column stories under the art
    y = 700
    for kicker, icon, headline, deck in STORIES_LEFT:
        h = story_block(draw, 28, y, 500, kicker, icon, headline, deck)
        y += h + 12
        if kicker != STORIES_LEFT[-1][0]:
            draw.line([28, y - 4, 528, y - 4], fill=CHIP, width=2)

    # Right-column stories
    y = 162
    for i, (kicker, icon, headline, deck) in enumerate(STORIES_RIGHT):
        h = story_block(draw, 552, y, 444, kicker, icon, headline, deck,
                        hsize=24, dsize=16)
        y += h + 10
        if i < len(STORIES_RIGHT) - 1:
            draw.line([552, y - 3, 996, y - 3], fill=CHIP, width=2)

    # Footer briefs
    draw.line([28, 966, W - 28, 966], fill=INK, width=2)
    bf = font(FONT_SANS_B, 13)
    draw.text((28, 974), "BRIEFS", font=bf, fill=ORANGE)
    tf2 = font(FONT_SANS, 13)
    b1 = "  •  ".join(BRIEFS[:2])
    b2 = "  •  ".join(BRIEFS[2:])
    draw.text((110, 974), b1, font=tf2, fill=INK)
    draw.text((110, 991), b2, font=tf2, fill=INK)

    out = os.path.join(HERE, "entry.png")
    page.save(out, format="PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out} {W}x{H} {size} bytes")
    if size > 1048576:
        print("WARNING: over the 1 MiB gate", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
