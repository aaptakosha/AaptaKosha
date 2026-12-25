#!/usr/bin/env python3
"""Builds the study-note infographics into apps/web/public/notes/img/ (SVG + 2x PNG twin).

Original artwork, drawn from the note text only. Run from the repo root:
    python3 packages/content/scripts/note-images/build.py
Needs resvg-py (`pip install resvg-py`; resvg shapes Devanagari conjuncts correctly, cairosvg
does not) + Pillow, and the fonts Noto Sans Devanagari / DejaVu Sans in ~/.fonts or system fonts.
The PNG twin is what the mobile app loads (React Native has no built-in SVG support).
"""
import math
import sys
from pathlib import Path

import resvg_py

sys.path.insert(0, str(Path(__file__).parent))
from svglib import DOSHA, INK, LINE, MUTED, P, WARN, Svg, text_width  # noqa: E402

OUT = Path(__file__).resolve().parents[4] / "apps/web/public/notes/img"


# ---------------------------------------------------------------- रोगनिदान 04
def rn04_kriyakala():
    stages = [
        ("सञ्चय", "collects — दोष builds up in its own seat", "teal", None),
        ("प्रकोप", "excites — ready to overflow", "saffron", "= कोप of वाग्भट (अ. हृ. सू. १२/२४)"),
        ("प्रसर", "spreads — leaves its seat", "saffron", None),
        ("स्थानसंश्रय", "settles at a site in the body", "purple", "सम्मूर्च्छना of दोष with दूष्य"),
        ("व्यक्ति", "disease appears", "red", None),
        ("भेद", "complications / chronic form", "red", None),
    ]
    row, top = 112, 140
    s = Svg(800, top + row * 6 + 40, "षट्क्रियाकाल — six stages of disease",
            "Vertical timeline of Sushruta's six kriyakala stages: सञ्चय, प्रकोप, प्रसर, स्थानसंश्रय, व्यक्ति, भेद.")
    s.header("षट्क्रियाकाल — six stages of disease", "सुश्रुत, सु. सू. २१ · the order in which disease develops")
    for i, (name, en, col, note) in enumerate(stages):
        c = P[col]
        y = top + i * row
        cx = 82
        if i < 5:
            s.line(cx, y + 34, cx, y + row + 2, LINE, 6)
        s.circle(cx, y + 34, 30, fill=c[0])
        s.text(cx, y + 45, "१२३४५६"[i], 30, "#fff", bold=True, anchor="middle")
        s.rect(130, y, 630, row - 18, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(152, y + 42, name, 32, c[2], bold=True, maxw=230)
        s.text(152, y + 78, en, 23, INK, maxw=590)
        if note:
            s.text(740, y + 40, note, 20, c[2], anchor="end", maxw=330)
    return s


def rn04_dosha_bheda():
    s = Svg(800, 1010, "62 दोषभेद — counting दोष combinations",
            "Tree of the 62 dosha variants: 25 by increase, 25 by decrease, 12 mixed; with प्रकृत सम 63.")
    s.header("62 दोषभेद (दोषविकल्प)", "each दोष can be वृद्ध (up), सम (normal) or क्षीण (down)")

    def band(y, h, col, title, count):
        c = P[col]
        s.rect(30, y, 740, h, fill=c[1], stroke=c[0], sw=2, rx=16)
        s.text(54, y + 46, title, 30, c[2], bold=True, maxw=560)
        s.circle(712, y + 36, 32, fill=c[0])
        s.text(712, y + 47, str(count), 30, "#fff", bold=True, anchor="middle")

    def chip(x, y, w, h, col, big, line1, line2=None):
        c = P[col]
        s.rect(x, y, w, h, fill="#fff", stroke=c[0], sw=2, rx=12)
        s.text(x + w / 2, y + 44, big, 34, c[0], bold=True, anchor="middle")
        s.text(x + w / 2, y + 78, line1, 22, INK, anchor="middle", maxw=w - 16)
        if line2:
            s.text(x + w / 2, y + 106, line2, 19, MUTED, anchor="middle", maxw=w - 16)

    # वृद्धि
    y = 135
    band(y, 300, "red", "वृद्धि only (increase)", 25)
    cw = 220
    xs = [54, 54 + cw + 16, 54 + 2 * (cw + 16)]
    chip(xs[0], y + 80, cw, 122, "red", "3", "one दोष up")
    chip(xs[1], y + 80, cw, 122, "red", "9", "two दोष up", "3 equal + 6 unequal")
    chip(xs[2], y + 80, cw, 122, "red", "13", "all three up", "see below")
    s.text(400, y + 238, "13 = 1 all equal + 3 one-dominant", 21, P["red"][2], anchor="middle", maxw=700)
    s.text(400, y + 268, "+ 3 two-dominant + 6 all-unequal", 21, P["red"][2], anchor="middle", maxw=700)
    # क्षय
    y = 455
    band(y, 150, "blue", "क्षय only (decrease)", 25)
    s.text(54, y + 92, "mirror image of वृद्धि — one, two or all three down", 23, INK, maxw=620)
    s.text(54, y + 128, "3 + 9 + 13 = 25", 26, P["blue"][2], bold=True, maxw=620)
    # mixed
    y = 625
    band(y, 250, "purple", "Mixed वृद्धि + क्षय", 12)
    chip(xs[0], y + 80, cw, 122, "purple", "6", "one up, one सम,", "one down")
    chip(xs[1], y + 80, cw, 122, "purple", "3", "one up, two down")
    chip(xs[2], y + 80, cw, 122, "purple", "3", "two up, one down")
    s.text(400, y + 232, "up = वृद्ध  ·  सम = normal  ·  down = क्षीण", 20, MUTED, anchor="middle")
    # total
    y = 895
    s.rect(30, y, 740, 80, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=16)
    s.text(400, y + 38, "25 + 25 + 12 = 62", 32, P["saffron"][2], bold=True, anchor="middle")
    s.text(400, y + 68, "+ 1 प्रकृत सम (all three normal = health) = 63", 21, INK, anchor="middle", maxw=700)
    return s


def rn04_avarana():
    s = Svg(800, 700, "आवरण — वात blocked by a covering factor",
            "Normal वात moves freely; in आवरण another factor covers वात and the signs of both appear.")
    s.header("आवरण (obstruction of वात)", "वात is चल (mobile), so other factors easily cover it")
    b, g, r = P["blue"], P["green"], P["red"]
    # normal
    y = 140
    s.text(40, y + 26, "Normal", 26, g[2], bold=True)
    s.rect(30, y + 42, 740, 120, fill=g[1], stroke=g[0], sw=2, rx=16)
    s.circle(110, y + 102, 42, fill=b[0])
    s.text(110, y + 112, "वात", 28, "#fff", bold=True, anchor="middle")
    s.arrow_right(160, 470, y + 102, b[0], 5)
    s.text(490, y + 96, "moves freely,", 24, INK)
    s.text(490, y + 128, "does its work", 24, g[2], bold=True)
    s.path(f"M664,{y + 114} l10,12 l20,-24", stroke=g[0], sw=5)
    # avarana
    y = 330
    s.text(40, y + 26, "आवरण", 26, r[2], bold=True)
    s.rect(30, y + 42, 740, 170, fill=r[1], stroke=r[0], sw=2, rx=16)
    s.circle(110, y + 112, 42, fill=b[0])
    s.text(110, y + 122, "वात", 28, "#fff", bold=True, anchor="middle")
    s.arrow_right(160, 262, y + 112, b[0], 5)
    s.rect(270, y + 58, 360, 138, fill="#fff", stroke=r[0], sw=3, rx=12, extra='stroke-dasharray="10 6"')
    s.text(450, y + 88, "आवारक (covering factor)", 21, r[2], bold=True, anchor="middle", maxw=340)
    for i, w in enumerate(["कफ", "पित्त", "रक्त", "मांस"]):
        s.text(318 + i * 88, y + 128, w, 24, INK, anchor="middle")
    for i, w in enumerate(["मेद", "अन्न", "मूत्र", "…"]):
        s.text(318 + i * 88, y + 168, w, 24, INK, anchor="middle")
    s.line(682, y + 94, 718, y + 130, r[0], 7)
    s.line(718, y + 94, 682, y + 130, r[0], 7)
    # signs
    y = 560
    s.rect(30, y, 740, 110, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=16)
    s.text(54, y + 40, "Signs = signs of the आवारक + signs of blocked वात", 23, P["saffron"][2], bold=True, maxw=700)
    s.text(54, y + 78, "e.g. pain, restricted movement + heaviness or burning", 21, INK, maxw=700)
    return s


# ---------------------------------------------------------------- पदार्थविज्ञान 03
def pv03_mahabhuta():
    els = [("आकाश", "space", "purple", "अप्रतिघात", "non-resistance"),
           ("वायु", "air", "blue", "चल", "mobility"),
           ("अग्नि", "fire", "red", "उष्ण", "heat"),
           ("जल", "water", "teal", "द्रव", "fluidity"),
           ("पृथ्वी", "earth", "saffron", "खर", "hardness")]
    gunas = [("शब्द", "sound"), ("स्पर्श", "touch"), ("रूप", "form"), ("रस", "taste"), ("गन्ध", "smell")]
    s = Svg(800, 790, "पञ्चमहाभूत and their गुण — the 1-to-5 ladder",
            "Grid: each later mahabhuta carries one more sense-quality; the newest is its own quality.")
    s.header("पञ्चमहाभूत — गुण ladder", "च. शा. १/२७–२९ · each later भूत gains one more गुण")
    x0, colw, top, rowh = 190, 78, 200, 92
    for j, (g, en) in enumerate(gunas):
        cx = x0 + j * colw + colw / 2
        s.text(cx, top - 50, g, 24, INK, bold=True, anchor="middle", maxw=colw)
        s.text(cx, top - 22, en, 18, MUTED, anchor="middle", maxw=colw)
    s.text(690, top - 50, "लक्षण", 24, INK, bold=True, anchor="middle")
    s.text(690, top - 22, "mark", 18, MUTED, anchor="middle")
    for i, (name, en, col, lk, lken) in enumerate(els):
        c = P[col]
        y = top + i * rowh
        s.rect(30, y + 6, 740, rowh - 12, fill=c[1], rx=14)
        s.text(50, y + 46, name, 30, c[2], bold=True, maxw=130)
        s.text(50, y + 72, en, 19, MUTED)
        for j in range(5):
            cx = x0 + j * colw + colw / 2
            cy = y + rowh / 2
            if j < i:
                s.circle(cx, cy, 15, fill=c[0], extra='fill-opacity="0.45"')
            elif j == i:
                s.circle(cx, cy, 24, fill="#fff", stroke=c[0], sw=4)
                s.circle(cx, cy, 15, fill=c[0])
            else:
                s.circle(cx, cy, 8, fill="none", stroke=LINE, sw=2)
        s.text(690, y + 44, lk, 26, c[2], bold=True, anchor="middle", maxw=150)
        s.text(690, y + 70, lken, 18, MUTED, anchor="middle", maxw=150)
    y = top + 5 * rowh + 22
    s.circle(60, y + 14, 15, fill=MUTED, extra='fill-opacity="0.45"')
    s.text(86, y + 22, "गुण carried from earlier भूत", 21, INK)
    s.circle(452, y + 14, 22, fill="#fff", stroke=MUTED, sw=4)
    s.circle(452, y + 14, 13, fill=MUTED)
    s.text(484, y + 22, "own (special) गुण", 21, INK)
    s.text(400, y + 70, "आकाश 1 · वायु 2 · अग्नि 3 · जल 4 · पृथ्वी 5 — from sky to soil", 21, P["saffron"][2], bold=True, anchor="middle", maxw=730)
    return s


def pv03_nine_dravya():
    s = Svg(800, 600, "The nine कारणद्रव्य (च. सू. १/४८)",
            "Five mahabhuta plus kala, dik, atma and manas make nine dravya; murta and vibhu marked.")
    s.header("9 कारणद्रव्य — the nine द्रव्य", "च. सू. १/४८ · खादीन्यात्मा मनः कालो दिशश्च")
    murta, vibhu = P["green"], P["purple"]

    def tile(x, y, w, name, en, kind):
        c = murta if kind == "m" else vibhu
        s.rect(x, y, w, 120, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + w / 2, y + 52, name, 30, c[2], bold=True, anchor="middle", maxw=w - 12)
        s.text(x + w / 2, y + 86, en, 19, INK, anchor="middle", maxw=w - 12)
        s.text(x + w / 2, y + 110, "मूर्त" if kind == "m" else "विभु", 16, c[0], anchor="middle")

    s.text(40, 160, "पञ्चमहाभूत  (5)", 25, P["saffron"][2], bold=True)
    w = 136
    for i, (n, e, k) in enumerate([("पृथ्वी", "earth", "m"), ("जल", "water", "m"), ("तेजस्", "fire", "m"),
                                   ("वायु", "air", "m"), ("आकाश", "space", "v")]):
        tile(32 + i * (w + 12), 178, w, n, e, k)
    s.text(40, 352, "+ 4 more  (कदम: काल · आत्मा · दिक् · मनस्)", 25, P["saffron"][2], bold=True, maxw=720)
    w2 = 172
    for i, (n, e, k) in enumerate([("काल", "time", "v"), ("दिक्", "direction", "v"),
                                   ("आत्मा", "self", "v"), ("मनस्", "mind", "m")]):
        tile(32 + i * (w2 + 12), 370, w2, n, e, k)
    y = 520
    s.rect(32, y, 30, 30, fill=murta[1], stroke=murta[0], sw=2, rx=6)
    s.text(74, y + 24, "मूर्त — limited, can move", 21, INK)
    s.rect(400, y, 30, 30, fill=vibhu[1], stroke=vibhu[0], sw=2, rx=6)
    s.text(442, y + 24, "विभु — all-pervading", 21, INK)
    s.text(400, y + 64, "न्याय-वैशेषिक view · 5 + 4 = 9", 19, MUTED, anchor="middle")
    return s


# ---------------------------------------------------------------- क्रियाशारीर 02
def ks02_srotas():
    s = Svg(800, 1180, "स्रोतस् by function — the 13 of चरक with मूलस्थान",
            "Channels grouped as intake, dhatu-carrying, mala-carrying and special, each with its root site.")
    s.header("स्रोतस् by function", "चरक, च. वि. ५/८ · second line = मूलस्थान (root site)")

    def group(y, h, col, title, sub):
        c = P[col]
        s.rect(30, y, 740, h, fill=c[1], stroke=c[0], sw=2, rx=16)
        s.text(52, y + 42, title, 28, c[2], bold=True, maxw=420)
        s.text(748, y + 42, sub, 20, c[2], anchor="end", maxw=300)

    def card(x, y, w, name, root, col, h=104):
        c = P[col]
        s.rect(x, y, w, h, fill="#fff", stroke=c[0], sw=2, rx=12)
        s.text(x + w / 2, y + 40, name, 27, c[2], bold=True, anchor="middle", maxw=w - 10)
        if root:
            s.text(x + w / 2, y + 78, root, 20, INK, anchor="middle", maxw=w - 10)

    # Intake
    y = 135
    group(y, 190, "teal", "Intake", "enters the body")
    w = 224
    for i, (n, r) in enumerate([("प्राणवह", "हृदय, महास्रोतस्"), ("उदकवह", "तालु, क्लोम"), ("अन्नवह", "आमाशय, वाम पार्श्व")]):
        card(48 + i * (w + 14), y + 66, w, n, r, "teal")
    # Dhatu
    y = 345
    group(y, 330, "green", "धातु-carrying", "nourishment, in order")
    dh = [("रसवह", "हृदय, दश धमनी"), ("रक्तवह", "यकृत्, प्लीहा"), ("मांसवह", "स्नायु, त्वक्"), ("मेदोवह", "वृक्क, वपावहन"),
          ("अस्थिवह", "मेद, जघन"), ("मज्जवह", "अस्थि, सन्धि"), ("शुक्रवह", "वृषण, शेफ")]
    w = 160
    for i, (n, r) in enumerate(dh[:4]):
        x = 48 + i * (w + 22)
        card(x, y + 66, w, n, r, "green")
        if i < 3:
            s.arrow_right(x + w + 2, x + w + 20, y + 118, P["green"][0], 3)
    for i, (n, r) in enumerate(dh[4:]):
        x = 48 + (i + 0.5) * (w + 22)
        card(x, y + 196, w, n, r, "green")
        if i < 2:
            s.arrow_right(x + w + 2, x + w + 20, y + 248, P["green"][0], 3)
    # wrap arrow from मेदोवह down-left to अस्थिवह
    s.path(f"M{48 + 3 * (w + 22) + w / 2:g},{y + 172:g} L{48 + 3 * (w + 22) + w / 2:g},{y + 184:g} "
           f"L{48 + 0.5 * (w + 22) + w / 2:g},{y + 184:g} L{48 + 0.5 * (w + 22) + w / 2:g},{y + 186:g}",
           stroke=P["green"][0], sw=3)
    ax = 48 + 0.5 * (w + 22) + w / 2
    s.path(f"M{ax - 7:g},{y + 184:g} L{ax:g},{y + 195:g} L{ax + 7:g},{y + 184:g} Z", fill=P["green"][0], stroke=P["green"][0], sw=1)
    # Mala
    y = 695
    group(y, 190, "saffron", "मल-carrying", "elimination")
    w = 224
    for i, (n, r) in enumerate([("मूत्रवह", "बस्ति, वङ्क्षण"), ("पुरीषवह", "पक्वाशय, स्थूलगुद"), ("स्वेदवह", "मेद, लोमकूप")]):
        card(48 + i * (w + 14), y + 66, w, n, r, "saffron")
    # Special
    y = 905
    group(y, 170, "purple", "Special", "described separately")
    card(48, y + 62, 224, "मनोवह", "mind (whole body)", "purple", 92)
    card(286, y + 62, 224, "आर्तववह", "menstrual (women)", "purple", 92)
    card(524, y + 62, 224, "स्तन्यवह", "breast milk (women)", "purple", 92)
    s.text(400, 1124, "3 intake + 7 धातु + 3 मल = 13", 28, P["saffron"][2], bold=True, anchor="middle")
    return s


# ---------------------------------------------------------------- क्रियाशारीर 03
def ks03_zones():
    s = Svg(800, 790, "त्रिदोष — zones of dominance in the body (अ. हृ. सू. १/८)",
            "Body divided at heart and navel: कफ above the heart, पित्त between heart and navel, वात below the navel.")
    s.header("त्रिदोष — zones in the body", "अ. हृ. सू. १/८ · they pervade the whole body, but dominate here")
    k, p, v = P[DOSHA["कफ"]], P[DOSHA["पित्त"]], P[DOSHA["वात"]]
    # silhouette geometry (centre x=170)
    cx = 170
    body = (f"M{cx},140 a46,46 0 1,1 -0.1,0 Z "  # head (circle drawn via arc)
            f"M{cx-24},228 L{cx+24},228 L{cx+24},246 C{cx+70},250 {cx+92},262 {cx+96},300 "
            f"L{cx+112},470 C{cx+114},486 {cx+92},490 {cx+88},474 L{cx+74},330 "
            f"L{cx+72},500 L{cx+64},700 L{cx+14},700 L{cx+4},520 L{cx-4},520 L{cx-14},700 L{cx-64},700 "
            f"L{cx-72},500 L{cx-74},330 L{cx-88},474 C{cx-92},490 {cx-114},486 {cx-112},470 "
            f"L{cx-96},300 C{cx-92},262 {cx-70},250 {cx-24},246 Z")
    s.defs.append(f'<clipPath id="bodyclip"><path d="{body}"/></clipPath>')
    heart_y, navel_y = 335, 455
    s.add('<g clip-path="url(#bodyclip)">')
    s.rect(0, 120, 340, heart_y - 120, fill=k[0], rx=0, extra='fill-opacity="0.75"')
    s.rect(0, heart_y, 340, navel_y - heart_y, fill=p[0], rx=0, extra='fill-opacity="0.75"')
    s.rect(0, navel_y, 340, 300, fill=v[0], rx=0, extra='fill-opacity="0.75"')
    s.add("</g>")
    s.path(body, stroke=INK, sw=2.5)
    for yy, lab in [(heart_y, "हृद् heart"), (navel_y, "नाभि navel")]:
        s.line(40, yy, 300, yy, INK, 2.5, extra='stroke-dasharray="8 6"')
    s.path(f"M{cx},{heart_y - 8} c-14,-10 -16,-24 -6,-26 c4,-1 6,2 6,5 c0,-3 2,-6 6,-5 c10,2 8,16 -6,26 Z", fill="#fff")
    s.circle(cx, navel_y + 14, 6, fill="#fff")
    s.text(cx, heart_y + 30, "हृद् (heart)", 19, "#fff", bold=True, anchor="middle")
    s.text(cx, navel_y + 44, "नाभि (navel)", 19, "#fff", bold=True, anchor="middle")
    # cards
    cards = [
        ("कफ", k, "above the heart", "prime seat: उरस् (chest)", "beginning (आदि) of life,", "day, night and meal"),
        ("पित्त", p, "heart to navel", "prime seat: नाभि (navel)", "middle (मध्य) of life,", "day, night and meal"),
        ("वात", v, "below the navel", "prime seat: पक्वाशय (colon)", "end (अन्त) of life,", "day, night and meal"),
    ]
    for i, (name, c, zone, seat, t1, t2) in enumerate(cards):
        y = 140 + i * 196
        s.rect(330, y, 440, 178, fill=c[1], stroke=c[0], sw=2, rx=16)
        s.rect(330, y, 12, 178, fill=c[0], rx=6)
        s.text(362, y + 46, name, 34, c[2], bold=True)
        s.text(480, y + 44, zone, 23, INK, maxw=280)
        s.text(362, y + 86, seat, 22, c[2], bold=True, maxw=396)
        s.text(362, y + 122, "dominates the " + t1, 20, INK, maxw=396)
        s.text(362, y + 150, t2, 20, INK, maxw=396)
    s.text(400, 756, "Colon – Navel – Chest: वात – पित्त – कफ, bottom to top", 21, P["saffron"][2], bold=True, anchor="middle", maxw=740)
    return s


def ks03_ritu():
    W, H = 800, 860
    s = Svg(W, H, "ऋतु – रस – दोष cycle through the year",
            "Wheel of six seasons with dominant taste and the चय, प्रकोप, प्रशम of each dosha.")
    s.header("ऋतु – रस – दोष cycle", "dominant रस: अ. हृ. सू. ३ · चय–प्रकोप–प्रशम: अ. हृ. सू. १२")
    cx, cy = 400, 445
    r0, r1, r2 = 62, 112, 228
    # season, english, rasa, events, half
    seasons = [
        ("शिशिर", "late winter", "तिक्त", [("कफ", "चय")]),
        ("वसन्त", "spring", "कषाय", [("कफ", "प्रकोप")]),
        ("ग्रीष्म", "summer", "कटु", [("वात", "चय"), ("कफ", "प्रशम")]),
        ("वर्षा", "rains", "अम्ल", [("वात", "प्रकोप"), ("पित्त", "चय")]),
        ("शरद्", "autumn", "लवण", [("पित्त", "प्रकोप"), ("वात", "प्रशम")]),
        ("हेमन्त", "early winter", "मधुर", [("पित्त", "प्रशम")]),
    ]

    def pt(r, deg):
        a = math.radians(deg - 90)
        return cx + r * math.cos(a), cy + r * math.sin(a)

    def wedge(ra, rb, d1, d2, fill, stroke="#fff"):
        x1, y1 = pt(rb, d1)
        x2, y2 = pt(rb, d2)
        x3, y3 = pt(ra, d2)
        x4, y4 = pt(ra, d1)
        large = 1 if d2 - d1 > 180 else 0
        s.path(f"M{x1:.1f},{y1:.1f} A{rb},{rb} 0 {large},1 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} "
               f"A{ra},{ra} 0 {large},0 {x4:.1f},{y4:.1f} Z", fill=fill, stroke=stroke, sw=3)

    # halves: आदान = शिशिर, वसन्त, ग्रीष्म (0–180°, right); विसर्ग = वर्षा, शरद्, हेमन्त (180–360°, left)
    wedge(r0, r1, 0, 180, P["saffron"][0])
    wedge(r0, r1, 180, 360, P["teal"][0])
    s.text(cx + 87, cy + 4, "आदान", 19, "#fff", bold=True, anchor="middle", extra=f'transform="rotate(90 {cx+87} {cy})"')
    s.text(cx - 87, cy + 4, "विसर्ग", 19, "#fff", bold=True, anchor="middle", extra=f'transform="rotate(-90 {cx-87} {cy})"')
    s.circle(cx, cy, r0 - 3, fill="#fff", stroke=LINE, sw=2)
    s.text(cx, cy - 6, "ऋतु", 26, INK, bold=True, anchor="middle")
    s.text(cx, cy + 22, "6 seasons", 15, MUTED, anchor="middle")
    for i, (name, en, rasa, ev) in enumerate(seasons):
        d1, d2 = i * 60, (i + 1) * 60
        soft = P["saffron"][1] if i < 3 else P["teal"][1]
        wedge(r1, r2, d1, d2, soft)
        mx, my = pt((r1 + r2) / 2 + 4, (d1 + d2) / 2)
        s.text(mx, my - 18, name, 27, INK, bold=True, anchor="middle", maxw=150)
        s.text(mx, my + 8, en, 16, MUTED, anchor="middle", maxw=150)
        s.text(mx, my + 36, rasa, 22, P["saffron"][2] if i < 3 else P["teal"][2], bold=True, anchor="middle")
        # event chips outside
        ex, ey = pt(r2 + 74, (d1 + d2) / 2)
        n = len(ev)
        for j, (dosha, state) in enumerate(ev):
            c = P[DOSHA[dosha]]
            label = f"{dosha} {state}"
            w = 150
            yy = ey - n * 21 + j * 44
            strong = state == "प्रकोप"
            s.rect(ex - w / 2, yy, w, 38, fill=c[0] if strong else c[1], stroke=c[0], sw=2, rx=19)
            s.text(ex, yy + 27, label, 21, "#fff" if strong else c[2], bold=True, anchor="middle", maxw=w - 12)
    # direction arrow on outer rim
    ax, ay = pt(r2 + 10, 0)
    s.path(f"M{ax-14:.1f},{ay-9:.1f} L{ax+2:.1f},{ay:.1f} L{ax-14:.1f},{ay+9:.1f}", fill=MUTED, stroke=MUTED, sw=1)
    # legend
    y = H - 92
    for i, (name, col) in enumerate([("वात", "blue"), ("पित्त", "red"), ("कफ", "green")]):
        s.circle(60 + i * 120, y, 12, fill=P[col][0])
        s.text(80 + i * 120, y + 8, name, 21, P[col][2], bold=True)
    s.text(420, y + 8, "चय collects · प्रकोप flares · प्रशम subsides", 19, INK, maxw=360)
    s.text(400, y + 44, "read clockwise · आदान = शिशिर–ग्रीष्म · विसर्ग = वर्षा–हेमन्त", 17, MUTED, anchor="middle", maxw=740)
    return s


# ---------------------------------------------------------------- क्रियाशारीर 05 (पित्त)
# Five पित्त types: red shades only (rule: वात blue, पित्त red, कफ green; no orange).
PITTA_SHADES = [
    ("#c0392b", "#fbe6e2", "#8e2a1f"),  # deep red
    ("#d9534f", "#fcebea", "#9e2f2b"),  # red
    ("#a93226", "#f9e3e0", "#7a2219"),  # dark red
    ("#8e3423", "#f6e2dd", "#6b2519"),  # maroon
    ("#b2452f", "#fbe9e4", "#8e3423"),  # brick (= P["red"])
]


def ks05_pitta_types():
    s = Svg(800, 800, "पित्त के पाँच भेद — five types of पित्त (अ. हृ. सू. १२/१०–१४)",
            "Body outline with five labelled cards in red and orange shades: आलोचक in the eye, साधक in the heart, "
            "रञ्जक in the stomach (liver–spleen per सुश्रुत), पाचक between stomach and large intestine, भ्राजक in the skin.")
    s.header("पित्त के पाँच भेद — five types", "स्थान (site) and कर्म (action) of each · अ. हृ. सू. १२/१०–१४", color="red")
    s.add('<g fill="#f3e9dc" stroke="#cdbba5" stroke-width="2" transform="translate(0 26)">'
          '<circle cx="400" cy="150" r="48"/><rect x="385" y="194" width="30" height="24"/>'
          '<path d="M330 216 Q400 206 470 216 L488 300 L478 470 Q400 490 322 470 L312 300 Z"/>'
          '<path d="M330 220 L282 300 L262 420 L280 424 L304 320 L334 270 Z"/>'
          '<path d="M470 220 L518 300 L538 420 L520 424 L496 320 L466 270 Z"/>'
          '<path d="M330 466 L340 700 L380 700 L392 488 Z"/>'
          '<path d="M470 466 L460 700 L420 700 L408 488 Z"/></g>')
    # (name, gloss, lines, card x, card y, card h, dot x, dot y, shade)
    cards = [
        ("आलोचक", "the perceiver", ["स्थान: दृक् — eye", "कर्म: रूपालोचन — sees form"], 20, 128, 104, 418, 168, 0),
        ("साधक", "the accomplisher", ["स्थान: हृदय — heart", "कर्म: बुद्धि, मेधा, अभिमान →", "achieves desired goals"], 530, 196, 124, 418, 288, 1),
        ("रञ्जक", "the colourer", ["स्थान: आमाशय (अ. हृ.)", "यकृत्–प्लीहा (सु.)", "कर्म: रसरञ्जन — रस → रक्त"], 20, 262, 124, 385, 356, 4),
        ("पाचक", "the digester", ["स्थान: पक्वामाशयमध्य", "कर्म: digests food, splits", "सार–किट्ट; supports other 4"], 530, 384, 124, 410, 411, 2),
        ("भ्राजक", "the giver of shine", ["स्थान: त्वक् — skin", "कर्म: lustre, complexion;", "digests अभ्यङ्ग, लेप (सु.)"], 20, 452, 124, 352, 560, 3),
    ]
    for name, gloss, lines, x, y, h, dx, dy, k in cards:
        c = PITTA_SHADES[k]
        ex = x + 250 if x < 400 else x
        s.line(ex, y + h / 2, dx, dy, c[0], 2.5, extra='stroke-dasharray="6 4"')
        s.circle(dx, dy, 9, fill=c[0], stroke="#fff", sw=2.5)
        s.rect(x, y, 250, h, fill="#fff", stroke=c[0], sw=2.5)
        s.rect(x, y, 250, 36, fill=c[0], rx=12)
        s.rect(x, y + 20, 250, 16, fill=c[0], rx=0)
        head = f"{name} ({gloss})"
        s.text(x + 14, y + 27, head, 19 if text_width(head, 19, True) <= 226 else 17, "#fff", bold=True, maxw=226)
        for j, ln in enumerate(lines):
            s.text(x + 14, y + 62 + j * 24, ln, 17, INK, maxw=226)
    r = P["red"]
    s.rect(20, 604, 760, 160, fill=r[1], stroke=r[0], sw=1.5)
    notes = [
        "पाचक = “head office”: it sits in the gut and gives strength (बलदान) to the other four.",
        "पाचक has given up liquidity (त्यक्तद्रवत्व) — so it is called अनल (fire).",
        "Prime site of पित्त (अ. हृ. सू. १२/२): नाभि — navel region.",
        "रञ्जक site differs: आमाशय (अष्टाङ्गहृदय) vs यकृत्–प्लीहा (सुश्रुत).",
    ]
    for j, ln in enumerate(notes):
        s.text(40, 638 + j * 28, ln, 18, INK, maxw=720)
    s.text(40, 752, "Sources: अ. हृ. सू. १२/२, १२/१०–१४ · सु. सू. २१/१०", 15, MUTED, maxw=600)
    return s


def ks05_pitta_gunas():
    W, H = 800, 680
    s = Svg(W, H, "पित्त के गुण — qualities of पित्त, normal work and signs of excess",
            "Seven गुण of पित्त (अ. हृ. सू. १/११), each in a red or orange shade, with its work in health and the signs when पित्त increases.")
    s.header("पित्त के गुण — qualities of पित्त", "normal work and signs when पित्त increases · अ. हृ. सू. १/११", color="red")
    rows = [
        ("उष्ण", "hot", "body heat, digestion", "burning, heat intolerance"),
        ("तीक्ष्ण", "sharp", "sharp hunger, quick grasp", "ulcers, anger, extra hunger"),
        ("द्रव", "liquid", "digestive juices, sweat", "loose stools, bleeding"),
        ("सर", "flowing", "easy passage of stool", "diarrhoea, spreading"),
        ("सस्नेह", "slightly oily", "soft, smooth skin", "oily skin"),
        ("लघु", "light", "lightness, alertness", "poor sleep, thinning"),
        ("विस्र", "fleshy smell", "normal body smell", "strong body odour"),
    ]
    shades = [PITTA_SHADES[i % len(PITTA_SHADES)] for i in (0, 3, 1, 2, 4, 0, 3)]
    y0 = 128
    s.text(40, y0 + 22, "गुण (quality)", 19, INK, bold=True)
    s.text(282, y0 + 22, "in health", 19, INK, bold=True)
    s.text(530, y0 + 22, "when increased", 19, P["red"][2], bold=True)
    for i, (g, en, ok, bad) in enumerate(rows):
        c = shades[i]
        y = y0 + 40 + i * 60
        s.rect(30, y, 740, 50, fill="#fff", stroke=LINE, sw=1.5, rx=10)
        s.rect(30, y, 230, 50, fill=c[0], rx=10)
        s.text(46, y + 34, g, 24, "#fff", bold=True)
        s.text(150, y + 33, en, 17, "#fff", maxw=104)
        s.text(280, y + 32, ok, 17, INK, maxw=220)
        s.text(512, y + 32, "→", 17, MUTED)
        s.text(536, y + 32, bad, 17, P["red"][2], maxw=226)
    s.text(40, 614, "उष्ण, तीक्ष्ण, द्रव are in all three lists (अ. हृ., च., सु.). चरक adds रस कटु–अम्ल.", 17, INK, bold=True, maxw=720)
    s.text(40, 644, "Sources: अ. हृ. सू. १/११ · च. सू. १/६० · सु. सू. २१/११", 15, MUTED, maxw=600)
    return s


VATA_SHADES = [
    ("#2f62b2", "#e7eefa", "#234b8a"),  # blue (= P["blue"])
    ("#1f4e96", "#e3ebf8", "#173b72"),  # navy
    ("#3d7cc9", "#e8f0fb", "#2a5a96"),  # mid blue
    ("#2a6fa8", "#e4eff8", "#1f5582"),  # steel blue
    ("#4a69bd", "#eaeefa", "#34509a"),  # indigo-blue
]


def ks04_vata_types():
    s = Svg(800, 800, "वात के पाँच भेद — five types of वात (अ. हृ. सू. १२/४–९)",
            "Body outline with five labelled cards in shades of blue: प्राण in the head, उदान in the chest, "
            "व्यान in the heart moving through the whole body, समान near अग्नि in the कोष्ठ, अपान in the pelvis.")
    s.header("वात के पाँच भेद — five types", "स्थान (site) and कर्म (action) of each · अ. हृ. सू. १२/४–९", color="blue")
    s.add('<g fill="#eef2f8" stroke="#b9c6da" stroke-width="2" transform="translate(0 26)">'
          '<circle cx="400" cy="150" r="48"/><rect x="385" y="194" width="30" height="24"/>'
          '<path d="M330 216 Q400 206 470 216 L488 300 L478 470 Q400 490 322 470 L312 300 Z"/>'
          '<path d="M330 220 L282 300 L262 420 L280 424 L304 320 L334 270 Z"/>'
          '<path d="M470 220 L518 300 L538 420 L520 424 L496 320 L466 270 Z"/>'
          '<path d="M330 466 L340 700 L380 700 L392 488 Z"/>'
          '<path d="M470 466 L460 700 L420 700 L408 488 Z"/></g>')
    # व्यान moves through the whole body: dashed blue outline around the figure
    s.add('<ellipse cx="400" cy="420" rx="150" ry="300" fill="none" stroke="#3d7cc9" stroke-width="2" '
          'stroke-dasharray="3 7" opacity="0.7"/>')
    cards = [
        ("प्राण", "life breath", ["स्थान: मूर्धा; moves उरस्, कण्ठ", "कर्म: holds बुद्धि, हृदय, इन्द्रिय,", "चित्त; breathing, swallowing"], 20, 112, 124, 400, 168, 0),
        ("व्यान", "the pervader", ["स्थान: हृदय; whole body, fast", "कर्म: गति, flexion–extension,", "blinking; most actions"], 530, 196, 124, 418, 300, 2),
        ("उदान", "the upward", ["स्थान: उरस्; moves नासा,", "नाभि, गल", "कर्म: speech, effort, strength,", "complexion, memory"], 20, 262, 148, 380, 268, 1),
        ("समान", "the balancer", ["स्थान: near अग्नि, in कोष्ठ", "कर्म: takes in, digests,", "separates, releases food"], 530, 384, 124, 405, 404, 3),
        ("अपान", "the downward", ["स्थान: अपान, श्रोणि, वस्ति,", "मेढ्र, ऊरु", "कर्म: expels शुक्र, आर्तव, शकृत्,", "मूत्र, गर्भ"], 20, 440, 148, 400, 486, 4),
    ]
    for name, gloss, lines, x, y, h, dx, dy, k in cards:
        c = VATA_SHADES[k]
        ex = x + 250 if x < 400 else x
        s.line(ex, y + h / 2, dx, dy, c[0], 2.5, extra='stroke-dasharray="6 4"')
        s.circle(dx, dy, 9, fill=c[0], stroke="#fff", sw=2.5)
        s.rect(x, y, 250, h, fill="#fff", stroke=c[0], sw=2.5)
        s.rect(x, y, 250, 36, fill=c[0], rx=12)
        s.rect(x, y + 20, 250, 16, fill=c[0], rx=0)
        head = f"{name} ({gloss})"
        s.text(x + 14, y + 27, head, 19 if text_width(head, 19, True) <= 226 else 17, "#fff", bold=True, maxw=226)
        for j, ln in enumerate(lines):
            s.text(x + 14, y + 62 + j * 24, ln, 17, INK, maxw=226)
    b = P["blue"]
    s.rect(20, 604, 760, 160, fill=b[1], stroke=b[0], sw=1.5)
    notes = [
        "Head to pelvis: प्राण (मूर्धा), उदान (उरस्), व्यान (हृदय), समान (कोष्ठ), अपान (श्रोणि).",
        "व्यान is seated in the हृदय but moves through the whole body (dotted line).",
        "Prime site of वात (अ. हृ. सू. १२/१): पक्वाशय — the large intestine.",
        "चरक (च. सू. १२/८): वायु is तन्त्रयन्त्रधर — it holds the body-machine together.",
    ]
    for j, ln in enumerate(notes):
        s.text(40, 638 + j * 28, ln, 18, INK, maxw=720)
    s.text(40, 752, "Sources: अ. हृ. सू. १२/१, १२/४–९ · च. सू. १२/८", 15, MUTED, maxw=600)
    return s


# ---------------------------------------------------------------- संस्कृत 01 (Paper I, Chapter 1)
def sn01_varna_sthana():
    """Varna grid: rows = उच्चारणस्थान, columns = स्वर / five वर्ग positions / अन्तःस्थ / ऊष्म (ल. सि. कौ. on पा. १/१/९)."""
    s = Svg(800, 900, "वर्ण, उच्चारणस्थान और प्रयत्न — the Sanskrit sound chart",
            "Grid of Sanskrit sounds: five rows by place of articulation (कण्ठ, तालु, मूर्धा, दन्त, ओष्ठ) and "
            "columns for vowels, the five consonants of each वर्ग with their बाह्य प्रयत्न, semivowels and sibilants.")
    s.header("वर्ण-चार्ट — स्थान × प्रयत्न", "rows: उच्चारणस्थान (place) · columns: प्रयत्न (effort) · ल. सि. कौ., पा. १/१/९")
    cols = [("स्वर", 92), ("१", 70), ("२", 70), ("३", 70), ("४", 70), ("५", 70), ("अन्तःस्थ", 92), ("ऊष्म", 82)]
    x0, labw = 30, 104
    xs = []
    x = x0 + labw
    for _, w in cols:
        xs.append(x)
        x += w
    top = 132
    # column header: प्रयत्न of each वर्ग position
    heads = [("विवृत", ""), ("अघोष", "अल्पप्राण"), ("अघोष", "महाप्राण"), ("घोष", "अल्पप्राण"), ("घोष", "महाप्राण"),
             ("घोष", "अनुनासिक"), ("ईषत्स्पृष्ट", ""), ("ईषद्विवृत", "")]
    tint = [P["teal"], P["saffron"], P["saffron"], P["purple"], P["purple"], P["purple"], P["teal"], P["teal"]]
    for i, ((name, w), (h1, h2)) in enumerate(zip(cols, heads)):
        c = tint[i]
        s.rect(xs[i] + 2, top, w - 4, 96, fill=c[1], stroke=c[0], sw=1.5, rx=10)
        s.text(xs[i] + w / 2, top + 30, name, 22, c[2], bold=True, anchor="middle", maxw=w - 8)
        s.text(xs[i] + w / 2, top + 58, h1, 14, INK, anchor="middle", maxw=w - 6)
        if h2:
            s.text(xs[i] + w / 2, top + 80, h2, 14, INK, anchor="middle", maxw=w - 6)
    rows = [
        ("कण्ठ", "कण्ठ्य", ["अ आ", "क", "ख", "ग", "घ", "ङ", "—", "ह"]),
        ("तालु", "तालव्य", ["इ ई", "च", "छ", "ज", "झ", "ञ", "य", "श"]),
        ("मूर्धा", "मूर्धन्य", ["ऋ ॠ", "ट", "ठ", "ड", "ढ", "ण", "र", "ष"]),
        ("दन्त", "दन्त्य", ["ऌ", "त", "थ", "द", "ध", "न", "ल", "स"]),
        ("ओष्ठ", "ओष्ठ्य", ["उ ऊ", "प", "फ", "ब", "भ", "म", "व*", "—"]),
    ]
    rh, y = 78, top + 108
    for k, (place, adj, cells) in enumerate(rows):
        fill = "#ffffff" if k % 2 == 0 else "#f7f3ea"
        s.rect(x0, y, labw + sum(w for _, w in cols), rh - 6, fill=fill, stroke=LINE, sw=1.5, rx=10)
        s.text(x0 + 14, y + 32, place, 24, P["saffron"][2], bold=True, maxw=labw - 18)
        s.text(x0 + 14, y + 58, adj, 15, MUTED, maxw=labw - 18)
        for i, cell in enumerate(cells):
            w = cols[i][1]
            col = MUTED if cell == "—" else INK
            s.text(xs[i] + w / 2, y + 47, cell, 30 if len(cell) <= 2 else 26, col, bold=cell != "—", anchor="middle", maxw=w - 8)
        y += rh
    # footer notes
    y += 8
    t = P["teal"]
    s.rect(x0, y, 740, 212, fill=t[1], stroke=t[0], sw=1.5)
    notes = [
        "ए ऐ — कण्ठ + तालु · ओ औ — कण्ठ + ओष्ठ · *व — दन्त + ओष्ठ (दन्तोष्ठ्य).",
        "५th column (ङ ञ ण न म): own place + नासिका. अनुस्वार — नासिका only.",
        "विसर्ग — कण्ठ · जिह्वामूलीय (before क ख) — जिह्वामूल · उपध्मानीय (before प फ) — ओष्ठ.",
        "आभ्यन्तर प्रयत्न: स्पर्श (क…म) स्पृष्ट · य र ल व ईषत्स्पृष्ट · श ष स ह ईषद्विवृत · स्वर विवृत.",
        "बाह्य: खर् (columns १, २ + श ष स) = विवार, श्वास, अघोष; हश् (३, ४, ५ + ह य व र ल) = संवार, नाद, घोष.",
        "अल्पप्राण = columns १, ३, ५ + य व र ल · महाप्राण = columns २, ४ + श ष स ह.",
    ]
    for j, ln in enumerate(notes):
        s.text(x0 + 16, y + 34 + j * 31, ln, 17, INK, maxw=708)
    s.text(x0, y + 240, "Sources: ल. सि. कौ., पा. १/१/९ की वृत्ति · पा. शि. १६ (ह joined to ५th letters/अन्तःस्थ = उरस्य)",
           14, MUTED, maxw=600)
    return s


def sn01_pratyahara():
    """The 14 माहेश्वरसूत्र with इत् letters marked, and how अच् / हल् are read off (पा. १/१/७१)."""
    sutras = [("अ इ उ", "ण्"), ("ऋ ऌ", "क्"), ("ए ओ", "ङ्"), ("ऐ औ", "च्"), ("ह य व र", "ट्"), ("ल", "ण्"),
              ("ञ म ङ ण न", "म्"), ("झ भ", "ञ्"), ("घ ढ ध", "ष्"), ("ज ब ग ड द", "श्"),
              ("ख फ छ ठ थ च ट त", "व्"), ("क प", "य्"), ("श ष स", "र्"), ("ह", "ल्")]
    rh, top = 46, 140
    s = Svg(800, top + rh * 14 + 250, "माहेश्वरसूत्र and प्रत्याहार — how अच् and हल् are formed",
            "The fourteen Maheshvara sutras listed with the final इत् letter of each set apart, and brackets showing "
            "that अच् runs from अ to the च् of the fourth sutra and हल् from ह to the ल् of the fourteenth.")
    s.header("माहेश्वरसूत्र और प्रत्याहार", "last letter of each सूत्र = इत् (marker) · आदिरन्त्येन सहेता (पा. १/१/७१)")
    sa, pu, te = P["saffron"], P["purple"], P["teal"]
    for i, (letters, it) in enumerate(sutras):
        y = top + i * rh
        s.circle(62, y + 18, 17, fill=sa[0])
        s.text(62, y + 25, "१२३४५६७८९"[i] if i < 9 else ["१०", "११", "१२", "१३", "१४"][i - 9], 16, "#fff", bold=True, anchor="middle")
        s.rect(92, y, 400, rh - 8, fill="#fff", stroke=LINE, sw=1.5, rx=10)
        w = s.text(110, y + 27, letters, 23, INK, bold=True, maxw=300)
        s.rect(110 + w + 12, y + 5, 44, 28, fill=pu[1], stroke=pu[0], sw=1.5, rx=8)
        s.text(110 + w + 34, y + 26, it, 20, pu[2], bold=True, anchor="middle")
    # brackets
    def bracket(i1, i2, x, label, sub, col):
        y1, y2 = top + i1 * rh + 4, top + i2 * rh + rh - 12
        s.path(f"M{x},{y1} L{x+16},{y1} L{x+16},{y2} L{x},{y2}", stroke=col[0], sw=3)
        ym = (y1 + y2) / 2
        s.rect(x + 30, ym - 34, 230, 68, fill=col[1], stroke=col[0], sw=2, rx=12)
        s.text(x + 46, ym - 4, label, 24, col[2], bold=True, maxw=200)
        s.text(x + 46, ym + 22, sub, 16, INK, maxw=206)
    bracket(0, 3, 506, "अच् = all स्वर", "अ (सूत्र १) … च् (सूत्र ४)", te)
    bracket(4, 13, 506, "हल् = all व्यञ्जन", "ह (सूत्र ५) … ल् (सूत्र १४)", sa)
    y = top + 14 * rh + 14
    s.rect(30, y, 740, 210, fill=pu[1], stroke=pu[0], sw=1.5)
    lines = [
        "Rule: first letter + a later इत् = name of that letter and all letters in between (not the इत्).",
        "यण् = य व र ल (ह य व र ट् · ल ण्) · एच् = ए ओ ऐ औ · इक् = इ उ ऋ ऌ.",
        "झश् = झ भ घ ढ ध ज ब ग ड द · खर् = ख फ छ ठ थ च ट त क प श ष स.",
        "ण् comes twice (सूत्र १ and ६), so अण्/इण् depend on which ण् is meant.",
        "The अ in ह, य, व, र … is only for saying them; the अ in ल (लण्) is itself an इत्.",
    ]
    for j, ln in enumerate(lines):
        s.text(48, y + 36 + j * 34, ln, 17, INK, maxw=704)
    return s



# ---------------------------------------------------------------- रचना शारीर 01
def rs01_shadanga():
    """Draft schematic (faculty check): षडङ्ग 4+1+1 boxes, सुश्रुत/चरक terms (note.rs.01 §6)."""
    s = Svg(800, 700, "षडङ्ग शरीर — 4 + 1 + 1 (draft schematic)",
            "Schematic boxes: head-with-neck, trunk, two arms and two legs; Sushruta and Charaka terms.")
    s.header("षडङ्ग शरीर — 4 + 1 + 1", "four limbs · one trunk · one head (schematic boxes, not anatomy)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    pu, sa, te = P["purple"], P["saffron"], P["teal"]
    s.rect(310, 140, 180, 92, fill=pu[1], stroke=pu[0], sw=2, rx=14)
    s.text(400, 182, "शिरोग्रीव", 32, pu[2], bold=True, anchor="middle")
    s.text(400, 210, "head + neck", 18, INK, anchor="middle")
    s.line(400, 232, 400, 268, MUTED, 4)
    s.rect(280, 268, 240, 132, fill=sa[1], stroke=sa[0], sw=2, rx=14)
    s.text(400, 318, "अन्तराधि", 36, sa[2], bold=True, anchor="middle")
    s.text(400, 350, "मध्य (सुश्रुत)", 20, INK, anchor="middle")
    s.text(400, 378, "thorax abdomen pelvis back", 15, MUTED, anchor="middle")
    for x in (56, 574):
        s.rect(x, 268, 170, 84, fill=te[1], stroke=te[0], sw=2, rx=14)
        s.text(x + 85, 306, "बाहु", 32, te[2], bold=True, anchor="middle")
        s.text(x + 85, 334, "ऊर्ध्व शाखा", 18, INK, anchor="middle")
    s.line(226, 310, 280, 310, MUTED, 4)
    s.line(520, 310, 574, 310, MUTED, 4)
    for x in (96, 534):
        s.rect(x, 452, 170, 84, fill=te[1], stroke=te[0], sw=2, rx=14)
        s.text(x + 85, 490, "सक्थि", 32, te[2], bold=True, anchor="middle")
        s.text(x + 85, 518, "अधः शाखा", 18, INK, anchor="middle")
    s.line(330, 400, 240, 452, MUTED, 4)
    s.line(470, 400, 580, 452, MUTED, 4)
    s.rect(56, 566, 688, 92, fill="#fff", stroke=sa[0], sw=2, rx=14)
    s.text(400, 604, "४ शाखा  +  १ मध्य / अन्तराधि  +  १ शिर / शिरोग्रीव  =  षडङ्ग", 25, sa[2], bold=True, anchor="middle")
    s.text(400, 636, "चरक: बाहु ×2 | सक्थि ×2 | अन्तराधि | शिरोग्रीव — 4-1-1", 19, INK, anchor="middle")
    return s


def rs01_shava_samshodhana_flow():
    """Draft schematic (faculty check): सुश्रुत's five शव-संशोधन steps (note.rs.01 §9, सु. शा. ५/४९)."""
    steps = [
        ("चयन", "समस्तगात्र | अविषोपहत | अदीर्घव्याधि | अवर्षशत", "intact · not poisoned · no long disease · under 100"),
        ("आँत खाली करना", "निःसृष्टान्त्रपुरीष", "intestines emptied of faeces"),
        ("लपेटना + पिंजरा", "मुञ्ज / वल्कल / कुश / शण | पञ्जरस्थ", "wrap in one of these · inside a cage"),
        ("नदी में कोथन — सप्तरात्र", "आवहन्ती आपगा | अप्रकाश देश", "flowing river, shaded place · seven nights"),
        ("अवघर्षण + निरीक्षण", "उशीर / बाल / वेणु / बल्वज कूँची | शनैः शनैः | चक्षुषा", "gentle scraping · observe by eye"),
    ]
    s = Svg(800, 672, "शव-संशोधन — Sushruta's five steps (draft schematic)",
            "Flow: selection, emptying intestines, wrapping in a cage, seven nights softening in a river, gentle scraping and observation.")
    s.header("शव-संशोधन — पाँच चरण", "सु. शा. ५/४९ — कोथन से अवघर्षण तक, काटने का वर्णन नहीं")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    sa, te = P["saffron"], P["teal"]
    for i, (title, sub, gloss) in enumerate(steps):
        y = 136 + i * 86
        cy = y + 36
        if i != 4:
            s.line(68, cy - 2, 68, y + 86, LINE, 6)
        s.circle(68, cy, 28, fill=sa[0])
        s.text(68, cy + 10, "१२३४५"[i], 28, "#fff", bold=True, anchor="middle")
        s.rect(116, y, 648, 74, fill=te[1], stroke=te[0], sw=2, rx=12)
        s.text(138, y + 32, title, 26, te[2], bold=True)
        s.text(138, y + 60, sub, 20, INK)
        s.text(746, y + 32, gloss, 15, MUTED, anchor="end")
    s.rect(30, 570, 740, 52, fill=sa[1], stroke=sa[0], sw=2, rx=12)
    s.text(400, 604, "फल: त्वचा आदि बाह्य + आभ्यन्तर अङ्ग-प्रत्यङ्ग — चक्षुषा दृष्ट", 22, sa[2], bold=True, anchor="middle")
    return s


# ---------------------------------------------------------------- रचना शारीर 02-05 (Batch A schematics)
def rs02_paribhasha_numbers():
    """Draft schematic (faculty check): seven paribhasha counts (note.rs.02, सु. शा. ५/६)."""
    items = [("कण्डरा", "16"), ("जाल", "16"), ("कूर्च", "6"), ("रज्जु", "4"),
             ("सेवनी", "7"), ("सङ्घात", "14"), ("सीमन्त", "14")]
    cols = [P["purple"], P["teal"], P["saffron"], P["green"], P["blue"], P["purple"], P["saffron"]]
    s = Svg(800, 520, "परिभाषा शारीर — संख्या schematic (draft)",
            "Seven tiles with Sushruta counts: kandara 16, jala 16, kurcha 6, rajju 4, sevani 7, sanghata 14, simanta 14.")
    s.header("परिभाषा — संख्या स्मरण", "सु. शा. ५/६ · 16-16-6-4-7-14-14")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    # first row 4 tiles, second row 3 tiles centred
    positions = [(40, 150), (220, 150), (400, 150), (580, 150), (130, 320), (310, 320), (490, 320)]
    for (term, num), (x, y), c in zip(items, positions, cols):
        s.rect(x, y, 160, 140, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 80, y + 52, term, 30, c[2], bold=True, anchor="middle", maxw=140)
        s.text(x + 80, y + 108, num, 44, INK, bold=True, anchor="middle")
    s.text(400, 500, "सूत्र: 16 - 16 - 6 - 4 - 7 - 14 - 14", 20, MUTED, anchor="middle")
    return s


def rs03_garbha_months():
    """Draft schematic (faculty check): Sushruta month sequence (note.rs.03, सु. शा. ३/१८, ३०)."""
    steps = [("कलल", "1st month"), ("घन", "2nd month — solid mass"), ("पाँच पिण्डक", "3rd — buds"),
             ("दौहृद", "4th month"), ("मन", "5th — more awake"), ("बुद्धि", "6th month"),
             ("अङ्ग स्पष्टतर", "7th — parts clearer"), ("ओज अस्थिर", "8th — ojas unstable")]
    s = Svg(800, 760, "गर्भ — मासानुमासिक वृद्धि schematic (draft)",
            "Sushruta month sequence boxes: kalala, ghana, five pindaka, dauhrida, mana, buddhi, clearer parts, unstable ojas.")
    s.header("गर्भवृद्धि — मासक्रम", "सुश्रुत - सु. शा. ३/१८, ३० (schematic boxes)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    sa, te = P["saffron"], P["teal"]
    for i, (title, sub) in enumerate(steps):
        y = 140 + i * 72
        if i != 7:
            s.line(68, y + 26, 68, y + 72, LINE, 5)
        s.circle(68, y + 26, 24, fill=sa[0])
        s.text(68, y + 34, "१२३४५६७८"[i], 24, "#fff", bold=True, anchor="middle")
        s.rect(116, y, 644, 58, fill=te[1], stroke=te[0], sw=2, rx=12)
        s.text(138, y + 38, title, 26, te[2], bold=True, maxw=280)
        s.text(740, y + 38, sub, 18, MUTED, anchor="end", maxw=360)
    return s


def rs04_asthi_distribution():
    """Draft schematic (faculty check): Sushruta distribution of 300 (note.rs.04, सु. शा. ५/१८-१९)."""
    s = Svg(800, 590, "अस्थि — सुश्रुत वितरण schematic (draft)",
            "Sushruta distribution blocks: limbs 120, trunk 117, above clavicle 63, total 300.")
    s.header("अस्थि-वितरण — 300", "सुश्रुत - सु. शा. ५/१८-१९ (blocks, not a skeleton)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    rows = [("शाखा", "120", "30 × 4", P["teal"], 460), ("कोष्ठ", "117", "trunk", P["saffron"], 448),
            ("ऊर्ध्वजत्रु", "63", "above clavicle", P["purple"], 242)]
    y = 170
    for label, num, sub, c, w in rows:
        s.rect(40, y, w, 72, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 46, label, 28, c[2], bold=True, maxw=160)
        s.text(62 + w - 34, y + 46, num, 32, INK, bold=True, anchor="end")
        s.text(62, y + 96, sub, 17, MUTED, maxw=300)
        y += 104
    s.rect(40, y + 6, 720, 54, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 42, "120 + 117 + 63 = 300", 26, INK, bold=True, anchor="middle")
    return s


def rs05_sandhi_eight():
    """Draft schematic (faculty check): eight sandhi shape-type names (note.rs.05, सु. शा. ५/२७)."""
    names = ["कोर", "उलूखल", "सामुद्ग", "प्रतर", "तुन्नसेवनी", "वायसतुण्ड", "मण्डल", "शङ्खावर्त"]
    cols = [P["purple"], P["teal"], P["saffron"], P["green"], P["blue"], P["purple"], P["teal"], P["saffron"]]
    s = Svg(800, 520, "सन्धि — आठ आकृति-भेद schematic (draft)",
            "Eight name tiles for Sushruta's eight joint shape types; names only, not joint drawings.")
    s.header("सन्धि — आठ आकृति-भेद", "सु. शा. ५/२७ · नाम ही आकृति बताते हैं")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    for i, (name, c) in enumerate(zip(names, cols)):
        col = i % 4
        row = i // 4
        x = 40 + col * 185
        y = 160 + row * 150
        s.rect(x, y, 165, 120, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 82, y + 56, name, 25, c[2], bold=True, anchor="middle", maxw=145)
        s.text(x + 82, y + 92, str(i + 1), 20, MUTED, anchor="middle")
    s.text(400, 500, "कोर - उलूखल - सामुद्ग - प्रतर - तुन्नसेवनी - वायसतुण्ड - मण्डल - शङ्खावर्त", 18, MUTED, anchor="middle", maxw=720)
    return s



# ---------------------------------------------------------------- रचना शारीर 06-08, 10 (Batch B schematics)
def rs06_snayu_900():
    """Draft schematic (faculty check): snayu 900 distribution (note.rs.06, सु. शा. ५/२९)."""
    s = Svg(800, 600, "स्नायु — 900 वितरण schematic (draft)",
            "Sushruta distribution blocks: limbs 600, trunk 230, above neck 70, total 900.")
    s.header("स्नायु-वितरण — 900", "सुश्रुत, सु. शा. ५/२९ (blocks, not anatomy)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    rows = [("शाखा", "600", "150 × 4 limbs", P["teal"], 460), ("कोष्ठ", "230", "कटि 60, पृष्ठ 80, पार्श्व 60, उरस् 30", P["saffron"], 300),
            ("ऊर्ध्वजत्रु", "70", "ग्रीवा 36, मूर्धा 34", P["purple"], 170)]
    y = 165
    for label, num, sub, c, w in rows:
        s.rect(40, y, w, 66, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 43, label, 27, c[2], bold=True, maxw=180)
        s.text(62 + w - 26, y + 45, num, 30, INK, bold=True, anchor="end")
        s.text(62, y + 92, sub, 17, MUTED, maxw=620)
        y += 112
    s.rect(40, y + 4, 720, 56, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 42, "600 + 230 + 70 = 900", 27, INK, bold=True, anchor="middle")
    return s


def rs07_peshi_500():
    """Draft schematic (faculty check): peshi counts Sushruta 500 vs Charaka 400 (note.rs.07)."""
    s = Svg(800, 590, "पेशी — 500 / 400 गणना schematic (draft)",
            "Sushruta blocks: limbs 400, trunk 66, above neck 34, total 500; Charaka states 400.")
    s.header("पेशी-सङ्ख्या — 500 बनाम 400", "सुश्रुत 500, चरक 400 (गणना-भेद; blocks, not anatomy)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    rows = [("शाखा", "400", "प्रत्येक शाखा 100", P["teal"], 520), ("कोष्ठ", "66", "trunk", P["saffron"], 210),
            ("ऊर्ध्वजत्रु", "34", "above neck", P["purple"], 150)]
    y = 165
    for label, num, sub, c, w in rows:
        s.rect(40, y, w, 64, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 42, label, 26, c[2], bold=True, maxw=170)
        s.text(62 + w - 24, y + 44, num, 29, INK, bold=True, anchor="end")
        s.text(62, y + 90, sub, 17, MUTED, maxw=560)
        y += 108
    s.rect(40, y + 2, 720, 64, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 40, "सुश्रुत 400 + 66 + 34 = 500, चरक = 400", 24, INK, bold=True, anchor="middle", maxw=700)
    return s


def rs08_kesha_danta_nakha():
    """Draft schematic (faculty check): kesha-danta-nakha pitrja/parthiva/prakriti tiles (note.rs.08)."""
    s = Svg(800, 560, "केश-दन्त-नख — मुख्य लक्षण schematic (draft)",
            "Tiles: pitrja and parthiva nature, vata roughness, pitta early greying, asthisara thick nails and teeth.")
    s.header("केश, दन्त, नख — मुख्य लक्षण", "पितृज, पार्थिव, प्रकृति-सार (tiles, not anatomy)")
    s.text(760, 58, "DRAFT — faculty check", 15, MUTED, anchor="end")
    tiles = [
        ("पितृज", "स्थिर भाव", "सु. शा. ३/३३", P["purple"]),
        ("पार्थिव", "स्थूल, स्थिर, कठिन", "च. शा. ७/१६", P["saffron"]),
        ("वात-प्रकृति", "परुष केश-नख-दन्त", "च. वि. ८/९८", P["blue"]),
        ("पित्त-प्रकृति", "शीघ्र पलित-खालित्य", "च. वि. ८/९७", P["red"]),
    ]
    for i, (big, mid, ref, c) in enumerate(tiles):
        col = i % 2
        row = i // 2
        x = 40 + col * 372
        y = 150 + row * 145
        s.rect(x, y, 348, 118, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 24, y + 48, big, 28, c[2], bold=True, maxw=300)
        s.text(x + 24, y + 82, mid, 20, INK, maxw=300)
        s.text(x + 324, y + 82, ref, 16, MUTED, anchor="end")
    y = 452
    s.rect(40, y, 720, 62, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 41, "अस्थिसार: स्थूल अस्थि, नख, दन्त", 24, INK, bold=True, anchor="middle")
    return s


DEV = {0: "०", 1: "१", 2: "२", 3: "३", 4: "४", 5: "५", 6: "६", 7: "७", 8: "८", 9: "९"}


def rs10_pramana_anjali():
    """Anguli totals and the anjali ladder (note.rs.10)."""
    s = Svg(1800, 1400, "प्रमाण — अङ्गुलि, अञ्जलि",
            "Charaka 84, Sushruta 120 and Vagbhata 3.5 hasta, with the descending anjali ladder from 10 to 1.",
            design=(900, 700))
    s.header("प्रमाण — अङ्गुलि, अञ्जलि", "स्वाङ्गुलि / स्वाञ्जलि अनुपात")
    s.add('<g transform="translate(50.0,20.0) scale(1)">')
    chips = [("चरक", "८४", "अङ्गुलि-पर्व", P["teal"]), ("सुश्रुत", "१२०", "अङ्गुल", P["saffron"]), ("वाग्भट", "३ १/२", "हस्त", P["purple"])]
    for i, (who, num, unit, c) in enumerate(chips):
        x = 40 + i * 248
        # a rule under each name, not a card: the three totals sit on the page as text
        s.text(x + 112, 178, who, 21, c[2], bold=True, anchor="middle")
        s.text(x + 112, 218, num, 38, INK, bold=True, anchor="middle")
        s.text(x + 112, 242, unit, 17, MUTED, anchor="middle")
        s.line(x + 30, 258, x + 194, 258, c[0], 3)
    s.text(40, 306, "अञ्जलि-सीढ़ी: जल १० से मज्जा १ तक, फिर १/२", 23, P["blue"][2], bold=True)
    vals = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    labels = ["जल", "रस", "रक्त", "पुरीष", "श्लेष्मा", "पित्त", "मूत्र", "वसा", "मेद", "मज्जा"]
    base = 500
    for i, (v, lab) in enumerate(zip(vals, labels)):
        x = 52 + i * 70
        h = v * 15
        c = P["teal"]   # one colour: the bar height already carries the value, and blue is वात's
        s.rect(x, base - h, 52, h, fill=c[1], stroke=c[0], sw=2, rx=8)
        s.text(x + 26, base - h - 10, DEV[int(v)] if False else "".join(DEV[int(d)] for d in str(v)), 20, c[2], bold=True, anchor="middle")
        s.text(x + 26, base + 28, lab, 16, INK, anchor="middle", maxw=64)
    s.line(40, base, 760, base, LINE, 3)
    s.text(400, 575, "मस्तिष्क, शुक्र, श्लैष्मिक ओज = १/२ अञ्जलि", 17, MUTED, anchor="middle")
    s.line(180, 608, 620, 608, LINE, 3)
    s.text(400, 644, "चरक ८४ अङ्गुलि = वाग्भट ३ १/२ हस्त (१ हस्त = २४ अङ्गुलि)", 18, INK, bold=True, anchor="middle", maxw=700)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 11-14 (Batch C schematics)
def rs11_ashaya_seven():
    """Draft schematic (faculty check): seven ashaya tiles plus garbhashaya (note.rs.11, सु. शा. ५/८)."""
    names = [("वाताशय", P["blue"]), ("पित्ताशय", P["red"]), ("श्लेष्माशय", P["teal"]),
             ("रक्ताशय", P["purple"]), ("आमाशय", P["saffron"]), ("पक्वाशय", P["green"]),
             ("मूत्राशय", P["blue"])]
    s = Svg(900, 700, "कोष्ठ और आशय — गणना schematic (draft)",
            "Seven ashaya name tiles, Charaka 15 koshthanga note, and garbhashaya as the eighth in women.")
    s.header("कोष्ठ और आशय — गणना", "सुश्रुत 7 आशय - चरक 15 कोष्ठाङ्ग")
    s.add('<g transform="translate(50.0,40.0) scale(1)">')
    for i, (name, c) in enumerate(names):
        col = i % 4
        row = i // 4
        x = 40 + col * 185
        y = 150 + row * 140
        s.rect(x, y, 165, 110, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 82, y + 52, name, 26, c[2], bold=True, anchor="middle", maxw=150)
        s.text(x + 82, y + 86, str(i + 1), 19, MUTED, anchor="middle")
    s.rect(40, 438, 720, 58, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, 474, "गर्भाशय: 8वां, स्त्रियों में — पित्ताशय और पक्वाशय के बीच", 22, INK, bold=True, anchor="middle", maxw=700)
    s.text(400, 540, "वाग्भट क्रम: रक्त, कफ, आम, पित्त, पक्व, वायु, मूत्र", 19, MUTED, anchor="middle", maxw=720)
    s.add("</g>")
    return s


def rs12_sira_700():
    """The 700 by region, and the four वर्ण the सिरा take (सु. शा. ७/१८, ७/२०–२१; note.rs.12 §3, §6)."""
    s = Svg(1800, 1400, "सिरा — ७०० का वितरण और दोष-वार वर्ण",
            "Bar chart of the 700 vessels by region (400 shakha, 136 koshtha, 164 urdhvajatro), and the four colours with the dosha each belongs to.",
            design=(900, 700))
    s.header("सिरा — ७०० और चार वर्ण", "सु. शा. ७/२०–२१ वितरण · ७/१८ वर्ण")
    s.add('<g transform="translate(50.0,20.0) scale(1)">')
    # upper half: the distribution as a bar chart, since the numbers are a relation
    zones = [("शाखा", 400, "चारों शाखाओं में, प्रति शाखा १००"), ("कोष्ठ", 136, "मध्य देह"),
             ("ऊर्ध्वजत्रु", 164, "जत्रु से ऊपर")]
    base_y, bar_max, row = 330, 360, 60
    s.line(40, base_y, 840, base_y, LINE, 3)
    for i, (name, v, note) in enumerate(zones):
        y = 118 + i * row
        w = bar_max * v / 400.0
        s.rect(230, y, w, 40, fill=P["teal"][1], stroke=P["teal"][0], rx=8)
        s.text(216, y + 29, name, 21, INK, bold=True, anchor="end", maxw=170)
        s.text(230 + w + 12, y + 29, "".join(DEV[int(d)] for d in str(v)), 21, P["teal"][2], bold=True)
        s.text(230, y + 58, note, 15, MUTED, maxw=420)
    s.text(400, 372, "४०० + १३६ + १६४ = ७००", 20, INK, bold=True, anchor="middle")
    # lower half: the four वर्ण, the दोष in its own colour, the colour in words only
    s.line(40, 404, 840, 404, LINE, 2)
    s.text(40, 442, "वर्ण — दोष-प्राधान्य का चिह्न (सु. शा. ७/१८)", 19, MUTED, bold=True)
    varna = [("वात", "अरुण, वायु से पूर्ण", "blue"),
             ("पित्त", "उष्ण और नील", "red"),
             ("कफ", "गौर, शीत, स्थिर", "green"),
             ("रक्त", "रोहिणी, न अति उष्ण न अति शीत", "teal")]
    for i, (dosha, words, col) in enumerate(varna):
        y = 486 + i * 48
        s.rect(40, y - 22, 7, 26, fill=P[col][0], stroke="none", rx=3)
        s.text(62, y, dosha, 21, P[col][2], bold=True, maxw=110)
        s.text(200, y, words, 19, INK, maxw=620)
    s.add("</g>")
    return s


def rs13_dhamani_24():
    """Draft schematic (faculty check): dhamani 24 in three directions (note.rs.13, सु. शा. ९/४)."""
    s = Svg(900, 700, "धमनी — 24 और तीन दिशाएँ schematic (draft)",
            "Three direction blocks from the nabhi: upgoing 10, downgoing 10, transverse 4, total 24.")
    s.header("धमनी — 24, तीन दिशाएँ", "सुश्रुत, सु. शा. ९/४ (blocks, not anatomy)")
    s.add('<g transform="translate(50.0,20.0) scale(1)">')
    chips = [("ऊर्ध्वगामी", "10", "ऊपर की ओर", P["teal"]), ("अधोगामी", "10", "नीचे की ओर", P["saffron"]),
             ("तिर्यग्गामी", "4", "तिरछी दिशा में", P["purple"])]
    for i, (name, num, sub, c) in enumerate(chips):
        x = 40 + i * 248
        s.rect(x, 145, 224, 128, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 112, 186, name, 26, c[2], bold=True, anchor="middle", maxw=205)
        s.text(x + 112, 230, num, 38, INK, bold=True, anchor="middle")
        s.text(x + 112, 260, sub, 17, MUTED, anchor="middle")
    s.rect(40, 300, 720, 58, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, 337, "कुल 24 — नाभि से उत्पन्न", 26, INK, bold=True, anchor="middle")
    rows = [("ऊर्ध्वगा-अधोगा", "हृदय या पित्ताशय में 30 शाखाएँ", P["blue"]),
            ("तिर्यग्गा", "रोमकूप-मुख: स्वेद बाहर, अभ्यङ्ग भीतर", P["green"])]
    y = 385
    for label, sub, c in rows:
        s.rect(40, y, 720, 86, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 38, label, 25, c[2], bold=True, maxw=300)
        s.text(62, y + 64, sub, 19, INK, maxw=680)
        y += 104
    s.add("</g>")
    return s


def rs14_srotas_13():
    """Draft schematic (faculty check): Charaka 13 srotas groups (note.rs.14, च. वि. ५/७-८)."""
    s = Svg(900, 700, "स्रोतस् — 13 समूह schematic (draft)",
            "Charaka 13 srotas in three groups: intake 3, dhatu 7, mala 3; Sushruta 11 pairs of yogavaha.")
    s.header("स्रोतस् — 13 समूह", "चरक, च. वि. ५/७-८")
    s.add('<g transform="translate(50.0,5.0) scale(1)">')
    groups = [("प्रवेश (3)", "प्राण, उदक, अन्न", P["teal"]),
              ("धातु (7)", "रस, रक्त, मांस, मेद, अस्थि, मज्जा, शुक्र", P["saffron"]),
              ("मल (3)", "मूत्र, पुरीष, स्वेद", P["purple"])]
    y = 150
    for label, names, c in groups:
        s.rect(40, y, 720, 104, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 44, label, 27, c[2], bold=True, maxw=260)
        s.text(62, y + 82, names, 22, INK, maxw=680)
        y += 128
    s.rect(40, y + 6, 720, 58, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 42, "चरक 13 — सुश्रुत 11 युग्म योगवाह", 25, INK, bold=True, anchor="middle", maxw=700)
    s.add("</g>")
    return s




# ---------------------------------------------------------------- रचना शारीर 15-18 (Batch D schematics)
def rs15_kala_seven():
    """Seven kala in Sushruta's order (note.rs.15, सु. शा. ४/५-२१)."""
    names = [("मांसधरा", "१", P["teal"]), ("रक्तधरा", "२", P["red"]),
             ("मेदोधरा", "३", P["saffron"]), ("श्लेष्मधरा", "४", P["blue"]),
             ("पुरीषधरा", "५", P["purple"]), ("पित्तधरा", "६", P["green"]),
             ("शुक्रधरा", "७", P["teal"])]
    s = Svg(900, 700, "सप्त कला — क्रम",
            "Seven kala name tiles in Sushruta's order, with the dhatu-kala-ashaya definition and the 5-7 check line.")
    s.header("सप्त कला — क्रम", "सुश्रुत, सु. शा. ४/५-२१")
    s.add('<g transform="translate(50.0,30.0) scale(1)">')
    for i, (name, num, c) in enumerate(names):
        col = i % 4
        row = i // 4
        x = 40 + col * 185
        y = 150 + row * 140
        s.rect(x, y, 165, 110, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 82, y + 50, name, 23, c[2], bold=True, anchor="middle", maxw=155)
        s.text(x + 82, y + 84, num, 19, MUTED, anchor="middle")
    s.rect(40, 438, 720, 58, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, 474, "कला = धातु और आशय के बीच की मर्यादा — न धातु, न आशय", 21, INK, bold=True, anchor="middle", maxw=700)
    s.text(400, 540, "क्रम-जाँच: 5 पुरीषधरा, 6 पित्तधरा, 7 शुक्रधरा — जो सर्वशरीरव्यापिनी है", 19, MUTED, anchor="middle", maxw=720)
    s.add("</g>")
    return s


def rs16_panchapanchaka():
    """Draft schematic (faculty check): panchapanchaka five rows (note.rs.16, च. सू. ८/८-१२)."""
    s = Svg(900, 700, "पञ्चपञ्चक — पाँच पंक्तियाँ schematic (draft)",
            "Five rows of five: indriya, dravya, adhisthana, artha, buddhi, from Charaka Sutrasthana 8.")
    s.header("पञ्चपञ्चक — पाँच पंक्तियाँ", "चरक, च. सू. ८/८-१२")
    s.add('<g transform="translate(50.0,0.0) scale(1)">')
    rows = [("इन्द्रिय", "चक्षु, श्रोत्र, घ्राण, रसन, स्पर्शन", P["teal"]),
            ("द्रव्य", "ख, वायु, ज्योतिः, आपः, भूः", P["saffron"]),
            ("अधिष्ठान", "अक्षिणी, कर्णौ, नासिके, जिह्वा, त्वक्", P["purple"]),
            ("अर्थ", "शब्द, स्पर्श, रूप, रस, गन्ध", P["blue"]),
            ("बुद्धि", "चक्षुर्बुद्धि आदि — क्षणिक, निश्चयात्मक", P["green"])]
    y = 145
    for label, names, c in rows:
        s.rect(40, y, 720, 84, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 38, label, 25, c[2], bold=True, maxw=240)
        s.text(62, y + 66, names, 20, INK, maxw=680)
        y += 100
    s.add("</g>")
    return s


def rs17_twacha_seven():
    """Draft schematic (faculty check): Sushruta seven tvacha ladder (note.rs.17, सु. शा. ४/४)."""
    s = Svg(900, 700, "सप्त त्वचा — प्रमाण सीढ़ी schematic (draft)",
            "Seven Sushruta skin layers as rows with vrihi fractions and disease seats, outermost to deepest.")
    s.header("सप्त त्वचा — प्रमाण सीढ़ी", "सुश्रुत, सु. शा. ४/४ (rows, not histology)")
    s.add('<g transform="translate(67.4,2.7) scale(0.956522)">')
    rows = [("अवभासिनी", "1/18 व्रीहि — सिध्म", P["teal"]),
            ("लोहिता", "1/16 व्रीहि — तिलकालक, व्यङ्ग", P["blue"]),
            ("श्वेता", "1/12 व्रीहि — चर्मदल, मषक", P["purple"]),
            ("ताम्रा", "1/8 व्रीहि — किलास, कुष्ठ", P["saffron"]),
            ("वेदिनी", "1/5 व्रीहि — कुष्ठ, विसर्प", P["green"]),
            ("रोहिणी", "1 व्रीहि — ग्रन्थि, अर्बुद, गलगण्ड", P["teal"]),
            ("मांसधरा", "2 व्रीहि — भगन्दर, विद्रधि, अर्श", P["red"])]
    y = 140
    for name, sub, c in rows:
        s.rect(40, y, 720, 56, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(62, y + 37, name, 23, c[2], bold=True, maxw=260)
        s.text(340, y + 37, sub, 20, INK, maxw=400)
        y += 68
    s.text(400, y + 34, "चरक: 6 त्वचाएँ, रोग-आधारित नामों से", 19, MUTED, anchor="middle")
    s.add("</g>")
    return s


def rs18_marma_107():
    """Draft schematic (faculty check): 107 marma classification sums (note.rs.18, सु. शा. ६/३-८)."""
    s = Svg(900, 700, "मर्म — 107 के योग schematic (draft)",
            "Four classification sums each totalling 107: kshetra, rachana, parinama and pramana.")
    s.header("मर्म — 107 के योग", "सुश्रुत, सु. शा. ६/३-८")
    s.add('<g transform="translate(50.0,10.0) scale(1)">')
    rows = [("क्षेत्र", "44 + 12 + 14 + 37 = 107", P["teal"]),
            ("रचना", "11 + 41 + 27 + 8 + 20 = 107", P["saffron"]),
            ("परिणाम", "19 + 33 + 3 + 44 + 8 = 107", P["purple"]),
            ("प्रमाण", "29 + 16 + 4 + 4 + 54 = 107", P["blue"])]
    y = 150
    for label, eq, c in rows:
        s.rect(40, y, 720, 92, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 58, label, 28, c[2], bold=True, maxw=220)
        s.text(740, y + 58, eq, 27, INK, bold=True, anchor="end", maxw=480)
        y += 112
    s.text(400, y + 28, "प्रत्येक वर्गीकरण का योग 107", 21, MUTED, anchor="middle")
    s.add("</g>")
    return s



# ---------------------------------------------------------------- रचना शारीर 10 (visual pass)
def rs10_pramana_measures():
    """The four measures on one body: उत्सेध, विस्तार, आयाम, परिणाह (note.rs.10 §5, च. वि. ८/११७)."""
    # House page: 900 x 700 authored, rendered at x2 = 1800 x 1400, and the header lands on
    # the house grid (title 116, sub 184, rule 220, margins 80). The body keeps its own
    # coordinates inside one translate, so a figure migrates by moving the group, not by
    # re-typing every number.
    s = Svg(1800, 1400, "चार माप — उत्सेध, विस्तार, आयाम, परिणाह",
            "Labelled outline: vertical height उत्सेध, arm span विस्तार, full length आयाम, head circumference परिणाह.",
            design=(900, 700))
    s.header("चार माप — एक ही देह पर", "च. वि. ८/११७: उत्सेधविस्तारायामैर्यथाक्रमम्; परिणाह गोल अङ्गों का")
    s.add('<g transform="translate(50,40)">')
    c = P["teal"]; b = P["blue"]; p_ = P["purple"]; g = P["green"]
    # body outline
    s.circle(400, 168, 34, fill=c[1], stroke=c[0], sw=3)
    s.rect(352, 208, 96, 176, fill=c[1], stroke=c[0], sw=3, rx=26)
    s.line(352, 236, 268, 300, c[0], 16)   # left arm
    s.line(448, 236, 532, 300, c[0], 16)   # right arm
    s.line(378, 384, 360, 502, c[0], 18)   # left leg
    s.line(422, 384, 440, 502, c[0], 18)   # right leg
    # विस्तार across the chest (arm to arm)
    s.line(268, 318, 532, 318, b[0], 4, 'stroke-dasharray="9 7"')
    s.line(268, 306, 268, 330, b[0], 4); s.line(532, 306, 532, 330, b[0], 4)
    s.text(258, 318, "विस्तार", 21, b[2], bold=True, anchor="end")
    # उत्सेध beside the head
    s.line(300, 134, 300, 202, p_[0], 4); s.line(288, 134, 312, 134, p_[0], 4); s.line(288, 202, 312, 202, p_[0], 4)
    s.text(286, 176, "उत्सेध", 21, p_[2], bold=True, anchor="end")
    # आयाम full length
    s.line(600, 134, 600, 502, g[0], 4); s.line(588, 134, 612, 134, g[0], 4); s.line(588, 502, 612, 502, g[0], 4)
    s.text(618, 322, "आयाम", 22, g[2], bold=True)
    # परिणाह round the head
    s.circle(400, 168, 52, stroke=c[0], sw=3, extra='stroke-dasharray="6 6"')
    s.text(468, 152, "परिणाह", 20, c[2], bold=True)
    # footer rules
    s.line(40, 512, 760, 512, g[0], 3)
    s.text(58, 544, "चरक: आयाम = विस्तार (लम्बाई = फैलाव)", 19, g[2], bold=True, maxw=690)
    s.text(58, 570, "उदर १० विस्तार / १२ आयाम  |  उरः २४ विशाल / १२ उत्सेध  |  शिरः १६ उत्सेध / ३२ परिणाह", 17, INK, maxw=690)
    s.add("</g>")
    return s


def rs10_pramana_flow():
    """प्रमाण-परीक्षा का क्रम: measure to prognosis (note.rs.10 §11; सु. सू. ३५/१२, १४-१५)."""
    s = Svg(1800, 1400, "प्रमाण-परीक्षा का क्रम",
            "Five steps from taking the measure with one's own finger to the prognosis of आयु and बल.",
            design=(900, 700))
    s.header("प्रमाण-परीक्षा का क्रम", "माप से निष्कर्ष तक — सु. सू. ३५/१२, १४–१५; च. वि. ८/११७")
    s.add('<g transform="translate(50.0,110.0) scale(1)">')
    steps = [("१", "इकाई तय", "अपनी अङ्गुलि,\nअपनी अञ्जलि", "teal"),
             ("२", "चार माप", "उत्सेध / विस्तार\nआयाम / परिणाह", "teal"),
             ("३", "तुलना", "आयाम = विस्तार\n(चरक)", "teal"),
             ("४", "श्रेणी", "युक्त / मध्यम\nहीन / अधिक", "teal"),
             ("५", "फल", "आयु / बल / ओज\nवित्त", "teal")]
    xs = [90 + i * 160 for i in range(5)]
    s.line(60, 150, 760, 150, LINE, 4)
    for i, (num, head, sub, col) in enumerate(steps):
        cc = P[col]
        x = xs[i]
        s.circle(x, 150, 26, fill=cc[0])
        s.text(x, 159, num, 22, "#fff", bold=True, anchor="middle")
        s.text(x, 238, head, 26, cc[2], bold=True, anchor="middle", maxw=150)
        for j, line in enumerate(sub.split("\n")):
            s.text(x, 282 + j * 30, line, 15, INK, anchor="middle", maxw=152)
    s.line(60, 430, 760, 430, LINE, 3)
    s.text(400, 484, "नाप नहीं, श्रेणी उत्तर है — सुश्रुत का प्रयोजन आयु-ज्ञान है", 17, MUTED, anchor="middle", maxw=720)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 11 (visual pass)
def rs11_ashaya_ladder():
    """The seven आशय in वाग्भट's order, chest to pelvis, with गर्भाशय eighth (note.rs.11 §6)."""
    s = Svg(1800, 1400, "आशय-सीढ़ी — वाग्भट का क्रम",
            "Seven receptacles from blood at the top to urine at the bottom, uterus as the eighth between pitta and pakva.",
            design=(900, 700))
    s.header("आशय-सीढ़ी — वाग्भट का क्रम", "अ. हृ. शा. ३/१०–१२, सु. शा. ५/८, ऊपर से नीचे")
    s.add('<g transform="translate(50.0,0.0) scale(1)">')
    # colour carries meaning here: a दोष seat takes its own दोष colour (कफ green, पित्त red,
    # वात blue), the non-दोष seats are neutral teal, and गर्भाशय is purple because it is the
    # eighth and only in women. No dosha colour is used as decoration.
    rows = [("रक्ताशय", "रक्त", "यकृत्-प्लीहा", "teal"),
            ("श्लेष्माशय", "कफ", "वक्ष — फुप्फुस", "green"),
            ("आमाशय", "आम", "आमाशय", "teal"),
            ("पित्ताशय", "पित्त", "ग्रहणी क्षेत्र", "red"),
            ("गर्भाशय", "स्त्रियों में अष्टम", "पित्त और पक्व के बीच", "purple"),
            ("पक्वाशय", "पक्व", "स्थूलान्त्र", "teal"),
            ("वाताशय", "वायु", "पेल्विक कोलन-गुद", "blue"),
            ("मूत्राशय", "मूत्र", "बस्ति", "teal")]
    top, row = 132, 58
    for i, (name, dose, seat, col) in enumerate(rows):
        c = P[col]
        y = top + i * row
        dashed = name == "गर्भाशय"
        # a colour bar and a rule, not a card: the ladder is one column of names on a spine
        s.rect(60, y, 7, row - 14, fill=c[0], stroke="none", rx=3)
        s.text(84, y + 34, name, 24, c[2], bold=True, maxw=280)
        s.text(376, y + 34, dose, 20, INK, maxw=190)
        s.text(566, y + 34, seat, 18, MUTED, maxw=250)
        extra = 'stroke-dasharray="7 5"' if dashed else ''
        s.line(60, y + row - 10, 840, y + row - 10, LINE, 2, extra)
    s.text(400, 626, "सात आशय सबमें, गर्भाशय अष्टमः स्त्रीणाम् — केवल स्त्रियों में", 19, P["purple"][2], bold=True, anchor="middle", maxw=760)
    s.add("</g>")
    return s


def rs11_utpatti_map():
    """Which organ comes from which material (सु. शा. ४/२५-३१), note.rs.11 §8."""
    s = Svg(1800, 1400, "उत्पत्ति-चक्र — अङ्ग और उसकी सामग्री",
            "Eight organs paired with the material Sushruta derives them from: blood, froth, waste, essence.",
            design=(900, 700))
    s.header("उत्पत्ति — कौन किससे", "सु. शा. ४/२५–३१, युग्म याद रखें, सिद्धान्त नहीं")
    s.add('<g transform="translate(50.0,40.0) scale(1)">')
    pairs = [("यकृत्, प्लीहा", "शोणित"),
             ("फुप्फुस", "शोणित का फेन"),
             ("उण्डुक", "शोणित का किट्ट"),
             ("आन्त्र, गुद, बस्ति", "रक्त-श्लेष्म प्रसाद"),
             ("जिह्वा", "कफ-शोणित-मांस सार"),
             ("हृदय", "शोणित-कफ प्रसाद"),
             ("वृक्क (२)", "रक्त-मेद प्रसाद"),
             ("वृषण (२)", "मांस-अस्र-कफ-मेद प्रसाद")]
    top, row = 140, 54
    c = P["teal"]
    for i, (organ, mat) in enumerate(pairs):
        y = top + i * row
        s.text(48, y + 30, organ, 22, INK, bold=True, maxw=300)
        s.arrow_right(360, 412, y + 21, c[0], 3)
        s.text(430, y + 30, mat, 19, c[2], maxw=380)
        s.line(40, y + row - 12, 840, y + row - 12, LINE, 2)
    s.text(400, 616, "एक ही शोणित से तीन भिन्न उत्पत्तियाँ — सार, फेन और किट्ट", 18, MUTED, anchor="middle", maxw=760)
    s.text(400, 654, "शोणित, रक्त और असृक् — एक ही रक्त के तीन शब्द; प्रसाद और सार — एक ही अर्थ", 16, MUTED, anchor="middle", maxw=800)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 12 (visual pass)
def rs12_sira_avedhya():
    """700 split by region and the 98 अवेध्य inside them (सु. शा. ७/२०-२१, note.rs.12 §6)."""
    s = Svg(900, 700, "अवेध्य सिरा — ९८ का क्षेत्र-वार नक्शा",
            "Three regions with their vessel counts and the non-puncturable vessels inside each: 16, 32, 50.")
    s.header("अवेध्य सिरा — ९८ कहाँ हैं", "सु. शा. ७/२०–२१, ४०० + १३६ + १६४ = ७००")
    s.add('<g transform="translate(50.0,95.0) scale(1)">')
    cols = [("शाखा", "४०० सिरा", "१६ अवेध्य", "प्रति शाखा ४", "teal"),
            ("कोष्ठ", "१३६ सिरा", "३२ अवेध्य", "श्रोणि ८, पार्श्व २, पृष्ठ ४, उदर ४, वक्ष १४", "saffron"),
            ("ऊर्ध्वजत्रु", "१६४ सिरा", "५० अवेध्य", "ग्रीवा १६, मुख २०, ललाट-शङ्ख-मूर्धा १४", "purple")]
    w = 226
    for i, (name, total, av, sub, col) in enumerate(cols):
        c = P[col]
        x = 40 + i * (w + 26)
        s.rect(x, 132, w, 176, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + w / 2, 168, name, 26, c[2], bold=True, anchor="middle")
        s.text(x + w / 2, 200, total, 21, INK, anchor="middle")
        s.text(x + w / 2, 248, av, 30, c[2], bold=True, anchor="middle")
        for j, line in enumerate(sub.split(", ")):
            s.text(x + w / 2, 276 + j * 20, line, 15, MUTED, anchor="middle", maxw=w - 16)
    s.rect(240, 340, 320, 62, fill=P["red"][1], stroke=P["red"][0], sw=3, rx=16)
    s.text(400, 484, "१६ + ३२ + ५० = ९८", 30, P["red"][2], bold=True, anchor="middle")
    s.text(400, 394, "अवेध्य सिरा कुल", 16, MUTED, anchor="middle")
    s.text(400, 440, "ये लगभग सभी मर्म-क्षेत्र में पड़ती हैं — सिरावेध से पहले यही सूची देखी जाती है", 17, INK, anchor="middle", maxw=730)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 13 (visual pass)
def rs13_dhamani_karma():
    """24 धमनी in three directions and what each group carries (सु. शा. ९/४-९, note.rs.13 §5-6)."""
    s = Svg(900, 700, "धमनी — २४ का विभाजन और कर्म",
            "Ten upward to the heart and thirty branches, ten downward through the pitta seat, four across to the hair follicles.")
    s.header("धमनी — २४ का विभाजन और कर्म", "सु. शा. ९/३–९, सभी नाभि-प्रभवा, हृदय पर ऊर्ध्वगा ३०")
    s.add('<g transform="translate(50.0,70.0) scale(1)">')
    groups = [("ऊर्ध्वगा", "१० से ३०", "इन्द्रिय-विषय, श्वास, जृम्भा, क्षुत्, हास्य, वाक्, रोदन", "blue"),
              ("अधोगा", "१०", "वात, मूत्र, पुरीष, शुक्र, आर्तव; पित्ताशय में रस-विवेचन", "saffron"),
              ("तिर्यग्गा", "४", "रोमकूपों में: स्वेद बाहर, लेप अंदर, स्पर्श-ज्ञान", "teal")]
    top, row = 132, 104
    for i, (name, num, karma, col) in enumerate(groups):
        c = P[col]
        y = top + i * row
        s.rect(40, y, 200, row - 22, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(140, y + 34, name, 26, c[2], bold=True, anchor="middle")
        s.text(140, y + 62, num, 20, INK, anchor="middle")
        s.rect(252, y, 508, row - 22, fill="#fff", stroke=c[0], sw=2, rx=12)
        words, line, out = karma.split(" "), "", []
        for w in words:
            if len(line) + len(w) > 44:
                out.append(line); line = w
            else:
                line = (line + " " + w).strip()
        out.append(line)
        for j, ln in enumerate(out[:2]):
            s.text(272, y + 34 + j * 24, ln, 18, INK, maxw=470)
    s.text(400, 480, "चरक: २०० धमनी (च. शा. ७/१४), हृदय से १० महामूल (च. सू. ३०/३) — संख्या और मूल अलग-अलग आचार्यों के", 17, MUTED, anchor="middle", maxw=740)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 14 (visual pass)
def rs14_srotas_mula():
    """चरक's thirteen स्रोतस् with their मूल, in three bands (च. वि. ५/८, note.rs.14 §5)."""
    s = Svg(900, 700, "स्रोतस् और उनके मूल",
            "Thirteen channels in three bands with the root pair of each: intake, dhatu and mala.")
    s.header("स्रोतस् और उनके मूल", "च. वि. ५/८, तेरह स्रोतस् तीन वर्गों में")
    s.add('<g transform="translate(50.0,0.0) scale(1)">')
    bands = [("आहार-वाहक", "teal", [("प्राणवह", "हृदय, महास्रोतस्"), ("उदकवह", "तालुमूल, क्लोम"), ("अन्नवह", "आमाशय, वाम पार्श्व")]),
             ("धातु-वाहक", "saffron", [("रसवह", "हृदय, दश धमन्यः"), ("रक्तवह", "यकृत्, प्लीहा"), ("मांसवह", "स्नायु, त्वक्"),
                                        ("मेदोवह", "वृक्कौ, वपावहन"), ("अस्थिवह", "मेद, जघन"), ("मज्जवह", "अस्थीनि, सन्धयः"),
                                        ("शुक्रवह", "वृषणौ, शेफ")]),
             ("मल-वाहक", "purple", [("मूत्रवह", "बस्ति, वङ्क्षणौ"), ("पुरीषवह", "पक्वाशय, स्थूलगुद"), ("स्वेदवह", "मेद, लोमकूप")])]
    y = 126
    for name, col, rows in bands:
        c = P[col]
        s.text(44, y + 18, name, 19, c[2], bold=True)
        y += 30
        for i in range(0, len(rows), 2):
            pair = rows[i:i + 2]
            for j, (nm, mul) in enumerate(pair):
                x = 44 + j * 372
                s.rect(x, y, 356, 40, fill=c[1], stroke=c[0], sw=2, rx=9)
                s.text(x + 14, y + 27, nm, 20, c[2], bold=True, maxw=110)
                s.text(x + 132, y + 27, mul, 17, INK, maxw=212)
            y += 46
        y += 6
    s.text(400, 636, "मूल का युग्म याद रखें: हृदय-महास्रोतस्, तालुमूल-क्लोम, यकृत्-प्लीहा, वृक्क-वपावहन", 17, MUTED, anchor="middle", maxw=730)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 15 (visual pass)
def rs15_kala_ladder():
    """Seven कला in Sushruta's order with seat and simile (सु. शा. ४/८-२१, note.rs.15 §5)."""
    s = Svg(900, 700, "सप्त कला — क्रम, स्थान, उपमा या भेद",
            "Seven membranes in order with the seat, and either the simile Sushruta gives or the distinction he draws instead.")
    s.header("सप्त कला — क्रम, स्थान, उपमा या भेद", "सु. शा. ४/५–२१ · उपमा १, २, ४, ७ को; ३, ५, ६ में भेद या कर्म")
    s.add('<g transform="translate(50.0,25.0) scale(1)">')
    rows = [("मांसधरा", "मांस", "कीचड़ में बिस-मृणाल", "red"),
            ("रक्तधरा", "रक्त, यकृत्-प्लीहा", "क्षीरी वृक्ष से दूध", "red"),
            ("मेदोधरा", "मेद, मज्जा", "भेद: मेद, वसा, मज्जा", "saffron"),
            ("श्लेष्मधरा", "सब सन्धियाँ", "स्नेह लगी धुरी पर चक्र", "teal"),
            ("पुरीषधरा", "पक्वाशय, उण्डुक", "कर्म: उण्डुक में मल-विभाग", "green"),
            ("पित्तधरा", "पक्वाशय-द्वार", "भेद: ग्रहणी = अर्गला", "blue"),
            ("शुक्रधरा", "सर्वशरीर", "दूध में घी, ईख में रस", "purple")]
    top, row = 128, 62
    for i, (name, seat, sim, col) in enumerate(rows):
        c = P[col]
        y = top + i * row
        s.circle(62, y + 22, 17, fill=c[0])
        s.text(62, y + 29, "१२३४५६७"[i], 19, "#fff", bold=True, anchor="middle")
        s.rect(92, y, 190, 44, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(110, y + 30, name, 22, c[2], bold=True, maxw=170)
        s.text(300, y + 30, seat, 19, INK, maxw=200)
        s.text(520, y + 30, sim, 17, MUTED, maxw=250)
    s.text(400, 588, "वाग्भट: कला = धातु-आशय का क्लेद, ऊष्मा से पक्व, श्लेष्मा-स्नायु-अपरा से ढका", 17, MUTED, anchor="middle", maxw=740)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 16 (visual pass)
def rs16_indriya_bhuta():
    """Each faculty, its dominant bhuta, its seat and its object (च. सू. ८/१४, note.rs.16 §4)."""
    s = Svg(900, 700, "इन्द्रिय, प्रधान भूत, अधिष्ठान और अर्थ",
            "Five rows pairing each faculty with its dominant element, its seat and its object.")
    s.header("इन्द्रिय, भूत, अधिष्ठान, अर्थ", "च. सू. ८/८–१४, प्रत्येक इन्द्रिय पाँचों भूतों से बनी, एक प्रधान")
    s.add('<g transform="translate(50.0,95.0) scale(1)">')
    cols = [("इन्द्रिय", 44, 120), ("प्रधान भूत", 180, 130), ("अधिष्ठान", 326, 150), ("अर्थ", 492, 130), ("बुद्धि", 638, 118)]
    for name, x, w in cols:
        s.text(x, 140, name, 19, MUTED, bold=True, maxw=w)
    s.line(40, 152, 760, 152, LINE, 3)
    rows = [("चक्षु", "तेज", "अक्षिणी", "रूप", "चक्षुर्बुद्धि", "red"),
            ("श्रोत्र", "आकाश", "कर्णौ", "शब्द", "श्रोत्रबुद्धि", "blue"),
            ("घ्राण", "पृथ्वी", "नासिके", "गन्ध", "घ्राणबुद्धि", "saffron"),
            ("रसन", "जल", "जिह्वा", "रस", "रसनबुद्धि", "teal"),
            ("स्पर्शन", "वायु", "त्वक्", "स्पर्श", "स्पर्शबुद्धि", "green")]
    y = 168
    for i, (ind, bhuta, adhi, artha, buddhi, col) in enumerate(rows):
        c = P[col]
        if i % 2 == 0:
            s.rect(36, y - 6, 728, 52, fill=c[1], stroke="none", sw=0, rx=8)
        s.text(44, y + 26, ind, 22, c[2], bold=True, maxw=120)
        s.text(180, y + 26, bhuta, 20, INK, maxw=130)
        s.text(326, y + 26, adhi, 20, INK, maxw=150)
        s.text(492, y + 26, artha, 20, INK, maxw=130)
        s.text(638, y + 26, buddhi, 18, MUTED, maxw=118)
        y += 52
    s.rect(40, y + 8, 720, 44, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=10)
    s.text(60, y + 37, "मन अतीन्द्रिय है, इन्द्रिय नहीं — इन्द्रियों का नियंता (च. सू. ८/४)", 18, P["purple"][2], bold=True, maxw=690)
    s.add("</g>")
    return s


# ---------------------------------------------------------------- रचना शारीर 17 (visual pass)
def rs17_twacha_ladder():
    """Seven त्वचा with thickness in vrihi fractions and the disease seated in each (सु. शा. ४/४)."""
    s = Svg(900, 700, "सप्त त्वचा — प्रमाण और रोगाधिष्ठान",
            "Seven skin layers from the outermost one-eighteenth of a rice grain to the two-grain fleshy layer, with their diseases.")
    s.header("सप्त त्वचा — प्रमाण और रोगाधिष्ठान", "सु. शा. ४/४, मोटाई व्रीहि के भागों में")
    s.add('<g transform="translate(50.0,50.0) scale(1)">')
    rows = [("अवभासिनी", "1/18", "सिध्म, पद्मकण्टक", 22),
            ("लोहिता", "1/16", "तिलकालक, न्यच्छ, व्यङ्ग", 32),
            ("श्वेता", "1/12", "चर्मदल, अजगल्ली, मषक", 44),
            ("ताम्रा", "1/8", "किलास, कुष्ठ", 62),
            ("वेदिनी", "1/5", "कुष्ठ, विसर्प", 90),
            ("रोहिणी", "1", "ग्रन्थि, अपची, अर्बुद, श्लीपद", 120),
            ("मांसधरा", "2", "भगन्दर, विद्रधि, अर्श", 152)]
    top = 130
    for i, (name, num, dis, h) in enumerate(rows):
        col = ["red", "saffron", "green", "blue", "teal", "purple", "red"][i]
        c = P[col]
        y = top + i * 58
        s.rect(40, y, 108, h, fill=c[1], stroke=c[0], sw=2, rx=6)
        s.text(150, y + 30, name, 21, c[2], bold=True, maxw=170)
        s.text(330, y + 30, num, 20, INK, maxw=70)
        s.text(410, y + 30, dis, 17, MUTED, maxw=340)
    s.text(40, 546, "प्रमाण मांसल स्थानों का है, ललाट और सूक्ष्म अङ्गुलियों का नहीं · चरक: छह त्वचाएँ", 16, MUTED, maxw=740)
    s.add("</g>")
    return s



# ---------------------------------------------------------------- रचना शारीर 18 (figure pass)
def rs18_parinama_bhuta():
    """परिणाम x भूत x फल: the five outcome classes and the element each follows (note.rs.18 §7, सु. शा. ६/८, १६)."""
    s = Svg(900, 700, "परिणाम और भूत — पाँच वर्ग",
            "Five rows: सद्यःप्राणहर 19 आग्नेय, कालान्तरप्राणहर 33 सौम्य-आग्नेय, विशल्यघ्न 3 वायव्य, वैकल्यकर 44 सौम्य, रुजाकर 8 अग्नि-वायु.")
    s.header("परिणाम और भूत — पाँच वर्ग", "सु. शा. ६/८ (संख्या) · ६/१६ (भूत): फल वही होता है जो प्रधान भूत का स्वभाव है")
    s.add('<g transform="translate(50.0,50.0) scale(1)">')
    rows = [("सद्यःप्राणहर", "१९", "आग्नेय", "सात दिन के भीतर मरण", "red"),
            ("कालान्तरप्राणहर", "३३", "सौम्य-आग्नेय", "कुछ समय बाद मरण", "saffron"),
            ("विशल्यघ्न", "३", "वायव्य", "शल्य निकलने पर मरण", "blue"),
            ("वैकल्यकर", "४४", "सौम्य", "अङ्ग विकल होना", "green"),
            ("रुजाकर", "८", "अग्नि-वायु", "केवल पीड़ा", "purple")]
    y = 138
    # column heads
    s.text(56, y, "वर्ग", 18, MUTED, bold=True)
    s.text(300, y, "संख्या", 18, MUTED, bold=True, anchor="middle")
    s.text(452, y, "प्रधान भूत", 18, MUTED, bold=True, anchor="middle")
    s.text(636, y, "फल", 18, MUTED, bold=True, anchor="middle")
    y += 10
    for name, num, bhuta, phal, col in rows:
        c = P[col]
        y += 12
        s.rect(40, y, 720, 62, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(56, y + 30, name, 24, c[2], bold=True, maxw=240)
        s.text(56, y + 50, "", 14, MUTED)
        s.text(300, y + 40, num, 26, c[2], bold=True, anchor="middle")
        s.text(452, y + 40, bhuta, 21, INK, anchor="middle", maxw=170)
        s.text(636, y + 40, phal, 19, INK, anchor="middle", maxw=240)
        y += 62
    s.rect(40, y + 22, 720, 56, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(58, y + 48, "योग १९ + ३३ + ३ + ४४ + ८ = १०७", 20, INK, bold=True, maxw=690)
    s.text(58, y + 70, "वर्ग बदलने पर भूत बदलता है, भूत बदलने पर फल — संख्या याद रखने से पहले यही क्रम समझें", 17, MUTED, maxw=690)
    s.add("</g>")
    return s


def rs18_marma_question_chain():
    """How to answer any मर्म question: name to रचना to क्षेत्र to परिणाम to भूत, then the trap pairs (note.rs.18 §4-9)."""
    s = Svg(900, 700, "मर्म-प्रश्न का क्रम",
            "Five steps from a marma name to its outcome class, with the four trap pairs that decide most objective questions.")
    s.header("मर्म-प्रश्न का क्रम", "नाम से उत्तर तक — हर मर्म-प्रश्न इसी क्रम से हल होता है")
    s.add('<g transform="translate(50.0,30.0) scale(1)">')
    steps = [("१", "नाम", "मर्म कौन-सा?", "teal"),
             ("२", "रचना", "मांस / सिरा / स्नायु\nअस्थि / सन्धि / धमनी", "blue"),
             ("३", "क्षेत्र", "शाखा / उदर-उरः\nपृष्ठ / ऊर्ध्वजत्रु", "purple"),
             ("४", "परिणाम", "सद्यः / कालान्तर / विशल्यघ्न\nवैकल्यकर / रुजाकर", "saffron"),
             ("५", "भूत", "आग्नेय / सौम्य\nवायव्य / अग्नि-वायु", "green")]
    w, gap, x0 = 130, 18, 40
    for i, (num, head, sub, col) in enumerate(steps):
        c = P[col]
        x = x0 + i * (w + gap)
        s.rect(x, 132, w, 126, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.circle(x + w / 2, 160, 16, fill=c[0])
        s.text(x + w / 2, 167, num, 18, "#fff", bold=True, anchor="middle")
        s.text(x + w / 2, 200, head, 22, c[2], bold=True, anchor="middle", maxw=w - 10)
        for j, line in enumerate(sub.split("\n")):
            s.text(x + w / 2, 226 + j * 22, line, 15, INK, anchor="middle", maxw=w - 6)
        if i < 4:
            s.arrow_right(x + w + 3, x + w + gap - 3, 195, MUTED, 3)
    s.text(40, 296, "जहाँ उत्तर फँसता है — चार जोड़े", 21, INK, bold=True, maxw=720)
    pairs = [("हृदय", "सिरा-मर्म, मांस नहीं", "सु. शा. ६/७"),
             ("गुद", "मांस-मर्म भी, सद्यःप्राणहर भी", "सु. शा. ६/७, ९"),
             ("अपाङ्ग", "सुश्रुत: सिरा · वाग्भट: स्नायु", "सु. शा. ६/७; अ. हृ. शा. ४/४१"),
             ("सिरा / स्नायु", "४१-२७ सुश्रुत · ३७-२३ वाग्भट", "सु. शा. ६/४; अ. हृ. शा. ४/४२")]
    y = 318
    for i, (a, b, src) in enumerate(pairs):
        col = P["red" if i % 2 == 0 else "saffron"]
        s.rect(40, y, 720, 58, fill=col[1], stroke=col[0], sw=2, rx=12)
        s.text(56, y + 26, a, 21, col[2], bold=True, maxw=170)
        s.text(56, y + 47, b, 16, INK, maxw=470)
        s.text(752, y + 36, src, 15, MUTED, anchor="end", maxw=230)
        y += 64
    s.text(40, y + 16, "संख्या-प्रश्न में पहले योग जाँचें: ४४ + १२ + १४ + ३७ = १०७ और १९ + ३३ + ३ + ४४ + ८ = १०७", 17, MUTED, maxw=720)
    s.add("</g>")
    return s



# ---------------------------------------------------------------- रचना शारीर 18 (figure pass)
def rs18_marma_four_lenses():
    """The same 107 marma seen through four partitions (note.rs.18 §5-7; सु. शा. ६/४-८).

    Four rails of equal length, one per classification, segmented in proportion to its
    counts. The proportions carry the teaching; the words only name the classes.
    """
    s = Svg(900, 700, "एक ही १०७, चार दृष्टियाँ",
            "Four proportional bars, each 107 units long: रचना 11-41-27-8-20, क्षेत्र 44-12-14-37, परिणाम 19-33-3-44-8, प्रमाण 29-16-4-4-54.")
    s.header("एक ही १०७, चार दृष्टियाँ", "रचना · क्षेत्र · परिणाम · प्रमाण")
    s.add('<g transform="translate(0.0,19.0) scale(1)">')

    rows = [
        ("रचना", "सु. शा. ६/४", [("मांस", 11, "teal"), ("सिरा", 41, "blue"), ("स्नायु", 27, "purple"),
                                  ("अस्थि", 8, "green"), ("सन्धि", 20, "saffron")]),
        ("क्षेत्र", "सु. शा. ६/५", [("शाखा", 44, "teal"), ("उदर-उरः", 12, "blue"),
                                    ("पृष्ठ", 14, "purple"), ("ऊर्ध्वजत्रु", 37, "saffron")]),
        ("परिणाम", "सु. शा. ६/८", [("सद्यः", 19, "red"), ("कालान्तर", 33, "saffron"), ("विशल्यघ्न", 3, "blue"),
                                    ("वैकल्यकर", 44, "green"), ("रुजाकर", 8, "purple")]),
        ("प्रमाण", "सु. शा. ६", [("पाणितल", 29, "teal"), ("१ अङ्गुल", 16, "blue"), ("२ अङ्गुल", 4, "purple"),
                                 ("३ अङ्गुल", 4, "green"), ("½ अङ्गुल", 54, "saffron")]),
    ]
    dev = {0: "०", 1: "१", 2: "२", 3: "३", 4: "४", 5: "५", 6: "६", 7: "७", 8: "८", 9: "९"}
    def dv(n):
        return "".join(dev[int(c)] for c in str(n))

    x0, rail_w, total = 210, 650, 107
    unit = rail_w / total

    # scale: ticks every ten marma, so a segment can be read without counting its label
    ry = 152
    s.line(x0, ry, x0 + rail_w, ry, MUTED, 2)
    for v in range(0, total + 1, 10):
        tx = x0 + v * unit
        big = v in (0, 50, 100)
        s.line(tx, ry - (10 if big else 5), tx, ry, MUTED, 2)
        if v in (0, 50):
            s.text(tx, ry - 16, dv(v), 15, MUTED, anchor="middle")
    s.text(x0 + rail_w, ry - 16, dv(total), 16, MUTED, bold=True, anchor="end")

    y = 186
    tops, bottom = [], 0
    for name, src, segs in rows:
        s.text(40, y + 22, name, 25, INK, bold=True)
        s.text(40, y + 44, src, 15, MUTED)
        x = x0
        outside = []
        for label, count, col in segs:
            c = P[col]
            w = count * unit
            s.rect(x, y, w, 50, fill=c[1], stroke=c[0], sw=2, rx=6)
            if w >= 62:
                s.text(x + w / 2, y + 22, label, 16, c[2], bold=True, anchor="middle", maxw=w - 10)
                s.text(x + w / 2, y + 42, dv(count), 18, c[2], bold=True, anchor="middle")
            else:
                outside.append([x + w / 2, f"{label} {dv(count)}", c[2]])
            x += w
        anchors = ["middle"] * len(outside)
        for i in range(len(outside) - 1):
            if outside[i + 1][0] - outside[i][0] < 110:
                if anchors[i] == "middle":
                    anchors[i] = "end"
                if anchors[i + 1] == "middle":
                    anchors[i + 1] = "start"
        for (cx, label, colr), anc in zip(outside, anchors):
            lx = cx + (-6 if anc == "end" else 6 if anc == "start" else 0)
            tw = text_width(label, 15, True)
            if anc == "middle":
                lx = min(max(lx, x0 + tw / 2 + 4), x0 + rail_w - tw / 2 - 12)
            elif anc == "start" and lx + tw > x0 + rail_w - 2:
                anc, lx = "end", cx - 6
            elif anc == "end" and lx - tw < x0 + 2:
                anc, lx = "start", cx + 6
            s.line(cx, y - 12, cx, y - 2, colr, 2)
            s.text(lx, y - 16, label, 15, colr, bold=True, anchor=anc)
        tops.append(y)
        bottom = y + 50
        y += 118

    # the same start, the same end: one whole, four partitions
    for bx in (x0, x0 + rail_w):
        s.line(bx, tops[0] - 6, bx, bottom + 12, MUTED, 2, 'stroke-dasharray="5 5"')
    s.add("</g>")
    return s



# ---------------------------------------------------------------- रचना शारीर 17 (anatomical idiom)
def rs17_twacha_section():
    """A section through the skin, with a magnified inset of the five thin layers (सु. शा. ४/४).

    Drawn as a tissue block in true proportion: the five named rind layers together are a
    seventh of the depth, so they get an inset and रोहिणी and मांसधरा get the block. Labels
    name the layers and their measures; the diseases seated in each go in the caption.
    """
    s = Svg(900, 700, "त्वचा की सात परतें",
            "Skin section: five thin layers magnified in an inset, रोहिणी and मांसधरा at full depth.")
    s.header("त्वचा की सात परतें", "सु. शा. ४/४")
    s.add('<g transform="translate(0.0,10.0) scale(1)">')

    P.setdefault("brown", ("#7a5636", "#eddfc8", "#5a3d24"))

    def band_path(pts_top, pts_bot):
        d = f"M{pts_top[0][0]:.1f},{pts_top[0][1]:.1f}"
        for px, py in pts_top[1:]:
            d += f" L{px:.1f},{py:.1f}"
        for px, py in reversed(pts_bot):
            d += f" L{px:.1f},{py:.1f}"
        return d + " Z"

    def edge(xa, xb, y, amp=2.4, n=6):
        return [(xa + (xb - xa) * i / n,
                 y + (amp if i % 2 else -amp) * (1 if i % 3 else 0.5)) for i in range(n + 1)]

    cols = ["teal", "blue", "purple", "green", "saffron", "red", "brown"]
    thin = [("अवभासिनी", "१/१८", 1 / 18), ("लोहिता", "१/१६", 1 / 16), ("श्वेता", "१/१२", 1 / 12),
            ("ताम्रा", "१/८", 1 / 8), ("वेदिनी", "१/५", 1 / 5)]
    deep = [("रोहिणी", "१", 1), ("मांसधरा", "२", 2)]

    # ---- main block, true proportion
    mx0, mx1, mtop, mspan = 560, 780, 150, 400
    total = sum(u for _, _, u in thin) + sum(u for _, _, u in deep)
    k = mspan / total
    bounds = [mtop]
    for _, _, u in thin + deep:
        bounds.append(bounds[-1] + u * k)
    allrows = thin + deep
    for i, (name, meas, u) in enumerate(allrows):
        c = P[cols[i]]
        s.path(band_path(edge(mx0, mx1, bounds[i]), edge(mx0, mx1, bounds[i + 1])),
               fill=c[1], stroke="none", sw=0)
    for i in range(1, len(bounds)):
        pts = edge(mx0, mx1, bounds[i])
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}" + "".join(f" L{px:.1f},{py:.1f}" for px, py in pts[1:])
        s.path(d, fill="none", stroke=P[cols[min(i, len(cols) - 1)]][0], sw=2)

    # skin surface
    s.path(f"M{mx0},{mtop - 7}" + "".join(f" L{px:.1f},{py - 7:.1f}" for px, py in edge(mx0, mx1, mtop)[1:]),
           fill="none", stroke="#8a6a4a", sw=4)
    for i in range(10):
        hx = mx0 + 14 + i * (mx1 - mx0 - 28) / 9
        s.line(hx, mtop - 20, hx, mtop - 8, "#c2a789", 2)

    # the two deep layers, labelled on the right
    for j, (name, meas, u) in enumerate(deep):
        i = len(thin) + j
        c = P[cols[i]]
        ty = (bounds[i] + bounds[i + 1]) / 2
        s.line(mx1 - 26, ty, mx1 + 26, ty, c[0], 2)
        s.circle(mx1 + 26, ty, 3.2, fill=c[0])
        s.text(mx1 + 34, ty - 2, name, 17, c[2], bold=True)
        s.text(mx1 + 34, ty + 16, meas + " व्रीहि", 13, MUTED)

    # surface label, leader into the top band
    s.line(mx1 - 40, mtop - 6, mx1 + 24, mtop - 26, "#8a6a4a", 2)
    s.circle(mx1 - 40, mtop - 6, 3.2, fill="#8a6a4a")
    s.text(mx1 + 30, mtop - 26, "सतह", 16, "#8a6a4a", bold=True)

    # ---- inset: the five thin layers, magnified
    ix0, ix1, itop, ispan = 84, 460, 160, 330
    k2 = ispan / sum(u for _, _, u in thin)
    ib = [itop]
    for _, _, u in thin:
        ib.append(ib[-1] + u * k2)
    for i, (name, meas, u) in enumerate(thin):
        c = P[cols[i]]
        s.path(band_path(edge(ix0, ix1, ib[i], 1.8, 5), edge(ix0, ix1, ib[i + 1], 1.8, 5)),
               fill=c[1], stroke="none", sw=0)
        pts = edge(ix0, ix1, ib[i + 1], 1.8, 5)
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}" + "".join(f" L{px:.1f},{py:.1f}" for px, py in pts[1:])
        s.path(d, fill="none", stroke=c[0], sw=2)
        ty = (ib[i] + ib[i + 1]) / 2
        s.text(ix0 + 12, ty + 6, name, 18, c[2], bold=True, maxw=ix1 - ix0 - 100)
        s.text(ix1 - 12, ty + 6, meas, 15, c[2], bold=True, anchor="end")

    # inset frame + connector to the rind it magnifies
    s.rect(ix0 - 6, itop - 14, ix1 - ix0 + 12, ispan + 22, fill="none", stroke=MUTED, sw=1.5, rx=10, extra='stroke-dasharray="7 5"')
    bx = mx0 - 16
    s.line(bx, bounds[0], bx, bounds[5], MUTED, 2)
    s.line(bx - 6, bounds[0], bx + 6, bounds[0], MUTED, 2)
    s.line(bx - 6, bounds[5], bx + 6, bounds[5], MUTED, 2)
    s.line(ix1 + 6, itop - 6, bx, bounds[0], MUTED, 1.5, 'stroke-dasharray="6 4"')
    s.line(ix1 + 6, itop + ispan + 4, bx, bounds[5], MUTED, 1.5, 'stroke-dasharray="6 4"')
    s.add("</g>")
    return s



FIGS = {
    "rn-04-kriyakala": rn04_kriyakala,
    "rn-04-dosha-bheda-62": rn04_dosha_bheda,
    "rn-04-avarana": rn04_avarana,
    "pv-03-mahabhuta-guna": pv03_mahabhuta,
    "pv-03-nine-dravya": pv03_nine_dravya,
    "ks-02-srotas-overview": ks02_srotas,
    "ks-03-tridosha-zones": ks03_zones,
    "ks-03-ritu-dosha-cycle": ks03_ritu,
    "ks-04-vata-types": ks04_vata_types,
    "ks-05-pitta-types": ks05_pitta_types,
    "ks-05-pitta-gunas": ks05_pitta_gunas,
    "sn-01-varna-sthana": sn01_varna_sthana,
    "sn-01-pratyahara": sn01_pratyahara,
    "rs-01-shadanga": rs01_shadanga,
    "rs-01-shava-samshodhana-flow": rs01_shava_samshodhana_flow,
    "rs-02-paribhasha-numbers": rs02_paribhasha_numbers,
    "rs-03-garbha-months": rs03_garbha_months,
    "rs-04-asthi-distribution": rs04_asthi_distribution,
    "rs-05-sandhi-eight": rs05_sandhi_eight,
    "rs-06-snayu-900": rs06_snayu_900,
    "rs-07-peshi-500": rs07_peshi_500,
    "rs-08-kesha-danta-nakha": rs08_kesha_danta_nakha,
    "rs-10-pramana-anjali": rs10_pramana_anjali,
    "rs-10-pramana-measures": rs10_pramana_measures,
    "rs-10-pramana-flow": rs10_pramana_flow,

    "rs-11-ashaya-ladder": rs11_ashaya_ladder,
    "rs-11-utpatti-map": rs11_utpatti_map,
    "rs-12-sira-700": rs12_sira_700,

    "rs-13-dhamani-karma": rs13_dhamani_karma,
    "rs-14-srotas-13": rs14_srotas_13,
    "rs-14-srotas-mula": rs14_srotas_mula,
    "rs-15-kala-seven": rs15_kala_seven,
    "rs-15-kala-ladder": rs15_kala_ladder,
    "rs-16-panchapanchaka": rs16_panchapanchaka,
    "rs-16-indriya-bhuta": rs16_indriya_bhuta,

    "rs-18-marma-107": rs18_marma_107,

}


def raster_png(svg_path, png_path, w, h, scale=2):
    """Rasterise an SVG with headless Chrome (house rule: Chrome, never resvg)."""
    import subprocess, tempfile, shutil
    html = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    html.write(
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        "<style>html,body{margin:0;padding:0;background:transparent}img{display:block}</style></head>"
        f'<body><img src="file://{svg_path}" width="{w}" height="{h}"></body></html>'
    )
    html.close()
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        raise SystemExit("no Chrome found for rasterising")
    cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           "--allow-file-access-from-files", f"--force-device-scale-factor={scale}",
           f"--window-size={w},{h}", f"--screenshot={png_path}", f"file://{html.name}"]
    subprocess.run(cmd, check=True, capture_output=True, timeout=120)
    Path(html.name).unlink(missing_ok=True)


def main(only=None):
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGS.items():
        if only and name not in only:
            continue
        fig = fn()
        svg_path = OUT / f"{name}.svg"
        svg_path.write_text(fig.render(), encoding="utf-8")
        raster_png(svg_path, OUT / f"{name}.png", fig.w, fig.h)
        print("wrote", name)
    for w in WARN:
        print("WARN", w)


if __name__ == "__main__":
    main(sys.argv[1:])
