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

# FIGURE TEXT AND DEVANAGARI SHAPING — known limitation, read before editing labels.
# The repha in a र् + consonant cluster is formed correctly by resvg, but Noto Sans Devanagari
# anchors it high and detached from the headstroke, so at label sizes Sertoli reads like सटॉली.
# It is not a bold/regular difference (both weights are identical) and not a spelling error in the
# source string. Where a Devanagari term is itself the heading of a label, carry the Latin term in
# the parenthesis — Sertoli कोशिका (Sertoli, FSH) — so the word stays unambiguous. Body prose and
# the site's own page text (Noto Serif Devanagari) are unaffected; do not swap the figure font.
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
    """Draft schematic: षडङ्ग 4+1+1 boxes, सुश्रुत/चरक terms (note.rs.01 §6)."""
    s = Svg(800, 700, "षडङ्ग शरीर — 4 + 1 + 1 (draft schematic)",
            "Schematic boxes: head-with-neck, trunk, two arms and two legs; Sushruta and Charaka terms.")
    s.header("षडङ्ग शरीर — 4 + 1 + 1", "four limbs · one trunk · one head (schematic boxes, not anatomy)")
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
    """Draft schematic: सुश्रुत's five शव-संशोधन steps (note.rs.01 §9, सु. शा. ५/४९)."""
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
    """Draft schematic: seven paribhasha counts (note.rs.02, सु. शा. ५/६)."""
    items = [("कण्डरा", "16"), ("जाल", "16"), ("कूर्च", "6"), ("रज्जु", "4"),
             ("सेवनी", "7"), ("सङ्घात", "14"), ("सीमन्त", "14")]
    cols = [P["purple"], P["teal"], P["saffron"], P["green"], P["blue"], P["purple"], P["saffron"]]
    s = Svg(800, 520, "परिभाषा शारीर — सङ्ख्या schematic (draft)",
            "Seven tiles with Sushruta counts: kandara 16, jala 16, kurcha 6, rajju 4, sevani 7, sanghata 14, simanta 14.")
    s.header("परिभाषा — सङ्ख्या स्मरण", "सु. शा. ५/६ · 16-16-6-4-7-14-14")
    # first row 4 tiles, second row 3 tiles centred
    positions = [(40, 150), (220, 150), (400, 150), (580, 150), (130, 320), (310, 320), (490, 320)]
    for (term, num), (x, y), c in zip(items, positions, cols):
        s.rect(x, y, 160, 140, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 80, y + 52, term, 30, c[2], bold=True, anchor="middle", maxw=140)
        s.text(x + 80, y + 108, num, 44, INK, bold=True, anchor="middle")
    s.text(400, 500, "सूत्र: 16 - 16 - 6 - 4 - 7 - 14 - 14", 20, MUTED, anchor="middle")
    return s


def rs03_garbha_months():
    """Draft schematic: Sushruta month sequence (note.rs.03, सु. शा. ३/१८, ३०)."""
    steps = [("कलल", "1st month"), ("घन", "2nd month — solid mass"), ("पाँच पिण्डक", "3rd — buds"),
             ("दौहृद", "4th month"), ("मन", "5th — more awake"), ("बुद्धि", "6th month"),
             ("अङ्ग स्पष्टतर", "7th — parts clearer"), ("ओज अस्थिर", "8th — ojas unstable")]
    s = Svg(800, 760, "गर्भ — मासानुमासिक वृद्धि schematic (draft)",
            "Sushruta month sequence boxes: kalala, ghana, five pindaka, dauhrida, mana, buddhi, clearer parts, unstable ojas.")
    s.header("गर्भवृद्धि — मासक्रम", "सुश्रुत - सु. शा. ३/१८, ३० (schematic boxes)")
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
    """Draft schematic: Sushruta distribution of 300 (note.rs.04, सु. शा. ५/१८-१९)."""
    s = Svg(800, 590, "अस्थि — सुश्रुत वितरण schematic (draft)",
            "Sushruta distribution blocks: limbs 120, trunk 117, above clavicle 63, total 300.")
    s.header("अस्थि-वितरण — 300", "सुश्रुत - सु. शा. ५/१८-१९ (blocks, not a skeleton)")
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
    """Draft schematic: eight sandhi shape-type names (note.rs.05, सु. शा. ५/२७)."""
    names = ["कोर", "उलूखल", "सामुद्ग", "प्रतर", "तुन्नसेवनी", "वायसतुण्ड", "मण्डल", "शङ्खावर्त"]
    cols = [P["purple"], P["teal"], P["saffron"], P["green"], P["blue"], P["purple"], P["teal"], P["saffron"]]
    s = Svg(800, 520, "सन्धि — आठ आकृति-भेद schematic (draft)",
            "Eight name tiles for Sushruta's eight joint shape types; names only, not joint drawings.")
    s.header("सन्धि — आठ आकृति-भेद", "सु. शा. ५/२७ · नाम ही आकृति बताते हैं")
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
    """Draft schematic: snayu 900 distribution (note.rs.06, सु. शा. ५/२९)."""
    s = Svg(800, 600, "स्नायु — 900 वितरण schematic (draft)",
            "Sushruta distribution blocks: limbs 600, trunk 230, above neck 70, total 900.")
    s.header("स्नायु-वितरण — 900", "सुश्रुत, सु. शा. ५/२९ (blocks, not anatomy)")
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
    """Draft schematic: peshi counts Sushruta 500 vs Charaka 400 (note.rs.07)."""
    s = Svg(800, 590, "पेशी — 500 / 400 गणना schematic (draft)",
            "Sushruta blocks: limbs 400, trunk 66, above neck 34, total 500; Charaka states 400.")
    s.header("पेशी-सङ्ख्या — 500 बनाम 400", "सुश्रुत 500, चरक 400 (गणना-भेद; blocks, not anatomy)")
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
    """Draft schematic: kesha-danta-nakha pitrja/parthiva/prakriti tiles (note.rs.08)."""
    s = Svg(800, 560, "केश-दन्त-नख — मुख्य लक्षण schematic (draft)",
            "Tiles: pitrja and parthiva nature, vata roughness, pitta early greying, asthisara thick nails and teeth.")
    s.header("केश, दन्त, नख — मुख्य लक्षण", "पितृज, पार्थिव, प्रकृति-सार (tiles, not anatomy)")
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


def rs10_pramana_anjali():
    """Draft schematic: anguli totals and anjali ladder (note.rs.10)."""
    s = Svg(800, 620, "प्रमाण — अङ्गुलि और अञ्जलि schematic (draft)",
            "Chips for Charaka 84, Sushruta 120 and Vagbhata 3.5 hasta; descending anjali ladder from 10 to 1.")
    s.header("प्रमाण — अङ्गुलि, अञ्जलि", "स्वाङ्गुलि / स्वाञ्जलि अनुपात (bars, not a body diagram)")
    chips = [("चरक", "८४", "अङ्गुलि-पर्व", P["teal"]), ("सुश्रुत", "१२०", "अङ्गुल", P["saffron"]), ("वाग्भट", "३½", "हस्त", P["purple"])]
    for i, (who, num, unit, c) in enumerate(chips):
        x = 40 + i * 248
        s.rect(x, 140, 224, 112, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 112, 178, who, 21, c[2], bold=True, anchor="middle")
        s.text(x + 112, 218, num, 38, INK, bold=True, anchor="middle")
        s.text(x + 112, 242, unit, 17, MUTED, anchor="middle")
    s.text(40, 306, "अञ्जलि-सीढ़ी: जल 10 से मज्जा 1 तक, फिर 1/2", 23, P["blue"][2], bold=True)
    vals = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    labels = ["जल", "रस", "रक्त", "पुरीष", "श्लेष्मा", "पित्त", "मूत्र", "वसा", "मेद", "मज्जा"]
    base = 500
    for i, (v, lab) in enumerate(zip(vals, labels)):
        x = 52 + i * 70
        h = v * 15
        c = P["blue"] if i < 5 else P["teal"]
        s.rect(x, base - h, 52, h, fill=c[1], stroke=c[0], sw=2, rx=8)
        s.text(x + 26, base - h - 10, str(v), 20, c[2], bold=True, anchor="middle")
        s.text(x + 26, base + 28, lab, 16, INK, anchor="middle", maxw=64)
    s.line(40, base, 760, base, LINE, 3)
    s.text(400, 575, "मस्तिष्क, शुक्र, श्लैष्मिक ओज = 1/2 अञ्जलि", 20, MUTED, anchor="middle")
    return s


# ---------------------------------------------------------------- रचना शारीर 11-14 (Batch C schematics)
def rs11_ashaya_seven():
    """Draft schematic: seven ashaya tiles plus garbhashaya (note.rs.11, सु. शा. ५/८)."""
    names = [("वाताशय", P["blue"]), ("पित्ताशय", P["red"]), ("श्लेष्माशय", P["teal"]),
             ("रक्ताशय", P["purple"]), ("आमाशय", P["saffron"]), ("पक्वाशय", P["green"]),
             ("मूत्राशय", P["blue"])]
    s = Svg(800, 580, "कोष्ठ और आशय — गणना schematic (draft)",
            "Seven ashaya name tiles, Charaka 15 koshthanga note, and garbhashaya as the eighth in women.")
    s.header("कोष्ठ और आशय — गणना", "सुश्रुत 7 आशय - चरक 15 कोष्ठाङ्ग")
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
    return s


def rs12_sira_700():
    """Draft schematic: sira 700 distribution (note.rs.12, सु. शा. ७/२०-२१)."""
    s = Svg(800, 690, "सिरा — 700 वितरण schematic (draft)",
            "Sushruta distribution blocks: limbs 400, trunk 136, above clavicle 164, total 700; 40 root sira, 98 avedhya.")
    s.header("सिरा-वितरण — 700", "सुश्रुत, सु. शा. ७/२०-२१ (blocks, not anatomy)")
    rows = [("शाखा", "400", "limbs", P["teal"], 560), ("कोष्ठ", "136", "trunk", P["saffron"], 230),
            ("ऊर्ध्वजत्रु", "164", "above clavicle", P["purple"], 270)]
    y = 165
    for label, num, sub, c, w in rows:
        s.rect(40, y, w, 66, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(62, y + 43, label, 27, c[2], bold=True, maxw=180)
        s.text(62 + w - 26, y + 45, num, 30, INK, bold=True, anchor="end")
        s.text(62, y + 92, sub, 17, MUTED, maxw=620)
        y += 112
    s.rect(40, y + 4, 720, 56, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 42, "400 + 136 + 164 = 700", 27, INK, bold=True, anchor="middle")
    s.rect(40, y + 76, 720, 56, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, y + 112, "मूल 40 (प्रत्येक दोष 10) — अवेध्य 98 (16 + 32 + 50)", 22, INK, bold=True, anchor="middle", maxw=700)
    return s


def rs13_dhamani_24():
    """Draft schematic: dhamani 24 in three directions (note.rs.13, सु. शा. ९/४)."""
    s = Svg(800, 620, "धमनी — 24 और तीन दिशाएँ schematic (draft)",
            "Three direction blocks from the nabhi: upgoing 10, downgoing 10, transverse 4, total 24.")
    s.header("धमनी — 24, तीन दिशाएँ", "सुश्रुत, सु. शा. ९/४ (blocks, not anatomy)")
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
    return s


def rs14_srotas_13():
    """Draft schematic: Charaka 13 srotas groups (note.rs.14, च. वि. ५/७-८)."""
    s = Svg(800, 650, "स्रोतस् — 13 समूह schematic (draft)",
            "Charaka 13 srotas in three groups: intake 3, dhatu 7, mala 3; Sushruta 11 pairs of yogavaha.")
    s.header("स्रोतस् — 13 समूह", "चरक, च. वि. ५/७-८ (tiles, not anatomy)")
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
    return s




# ---------------------------------------------------------------- रचना शारीर 15-18 (Batch D schematics)
def rs15_kala_seven():
    """Draft schematic: seven kala in Sushruta order (note.rs.15, सु. शा. ४/५-२१)."""
    names = [("मांसधरा", "१", P["teal"]), ("रक्तधरा", "२", P["red"]),
             ("मेदोधरा", "३", P["saffron"]), ("श्लेष्मधरा", "४", P["blue"]),
             ("पुरीषधरा", "५", P["purple"]), ("पित्तधरा", "६", P["green"]),
             ("शुक्रधरा", "७", P["teal"])]
    s = Svg(800, 600, "सप्त कला — क्रम schematic (draft)",
            "Seven kala name tiles in order, with the 5-6 sequence and dhatu-kala-ashaya boundary note.")
    s.header("सप्त कला — क्रम", "सुश्रुत, सु. शा. ४/५-२१ (tiles, not anatomy)")
    for i, (name, num, c) in enumerate(names):
        col = i % 4
        row = i // 4
        x = 40 + col * 185
        y = 150 + row * 140
        s.rect(x, y, 165, 110, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(x + 82, y + 50, name, 23, c[2], bold=True, anchor="middle", maxw=155)
        s.text(x + 82, y + 84, num, 19, MUTED, anchor="middle")
    s.rect(40, 438, 720, 58, fill="#fff", stroke=LINE, sw=2, rx=12)
    s.text(400, 474, "धातु | कला | आशय — बीच की मर्यादा", 23, INK, bold=True, anchor="middle", maxw=700)
    s.text(400, 540, "क्रम-जाँच: 5 पुरीषधरा, 6 पित्तधरा, 7 शुक्रधरा", 20, MUTED, anchor="middle", maxw=720)
    return s


def rs16_panchapanchaka():
    """Draft schematic: panchapanchaka five rows (note.rs.16, च. सू. ८/८-१२)."""
    s = Svg(800, 660, "पञ्चपञ्चक — पाँच पंक्तियाँ schematic (draft)",
            "Five rows of five: indriya, dravya, adhisthana, artha, buddhi, from Charaka Sutrasthana 8.")
    s.header("पञ्चपञ्चक — पाँच पंक्तियाँ", "चरक, च. सू. ८/८-१२ (rows, not anatomy)")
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
    return s


def rs17_twacha_seven():
    """Draft schematic: Sushruta seven tvacha ladder (note.rs.17, सु. शा. ४/४)."""
    s = Svg(800, 690, "सप्त त्वचा — प्रमाण सीढ़ी schematic (draft)",
            "Seven Sushruta skin layers as rows with vrihi fractions and disease seats, outermost to deepest.")
    s.header("सप्त त्वचा — प्रमाण सीढ़ी", "सुश्रुत, सु. शा. ४/४ (rows, not histology)")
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
    return s


def rs18_marma_107():
    """Draft schematic: 107 marma classification sums (note.rs.18, सु. शा. ६/३-८)."""
    s = Svg(800, 640, "मर्म — 107 के योग schematic (draft)",
            "Four classification sums each totalling 107: kshetra, rachana, parinama and pramana.")
    s.header("मर्म — 107 के योग", "सुश्रुत, सु. शा. ६/३-८ (numbers, not a body map)")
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
    return s


# ---------------------------------------------------------------- क्रियाशरीर 15 आत्मा
def ks15_atma_nature():
    s = Svg(800, 552, "आत्मा — four marks of च. सू. १/५६",
            "Four marks of आत्मा — निर्विकार, नित्य, चैतन्ये कारणम् and द्रष्टा — each with the error it rules out.")
    s.header("आत्मा के चार लक्षण", "च. सू. १/५६ · हर लक्षण एक गलत उत्तर काटता है")
    rows = [
        ("निर्विकार", "कोई विकार नहीं", "शरीर या मन बदलने पर भी आत्मा नहीं बदलता", "saffron"),
        ("नित्य", "न उत्पन्न, न नष्ट", "आत्मा धातुओं का उत्पाद नहीं — जैसे ओजस् और बल", "green"),
        ("चैतन्ये कारणम्", "सत्त्व, भूतगुण और इन्द्रिय के साथ चैतन्य का कारण", "चैतन्य केवल मन का गुण नहीं", "purple"),
        ("द्रष्टा", "क्रिया देखता है, करता नहीं", "करण करते हैं; आत्मा कर्ता नहीं", "blue"),
    ]
    y = 138
    for name, says, closes, col in rows:
        c = P[col]
        s.rect(34, y, 732, 92, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(56, y + 34, name, 26, c[2], bold=True, maxw=300)
        s.text(56, y + 62, says, 20, INK, maxw=680)
        s.text(56, y + 84, "काटता है: " + closes, 17, MUTED, maxw=680)
        y += 98
    return s


def ks15_atma_karana():
    s = Svg(800, 470, "आत्मा, करण and ज्ञान",
            "Flow: आत्मा as ज्ञ and द्रष्टा, joined with करण (मन, बुद्धि, इन्द्रिय) giving ज्ञान; the three faults that stop it.")
    s.header("ज्ञान का मार्ग", "च. शा. १/५४–५५ · आत्मा करण से ही जानता है")
    a = P["saffron"]; k = P["teal"]; j = P["slate"]
    s.rect(40, 140, 200, 96, fill=a[1], stroke=a[0], sw=2, rx=14)
    s.text(140, 178, "आत्मा", 27, a[2], bold=True, anchor="middle")
    s.text(140, 208, "ज्ञ · द्रष्टा · नित्य", 19, INK, anchor="middle")
    s.arrow_right(246, 292, 188, LINE, 3)
    s.rect(298, 140, 200, 96, fill=k[1], stroke=k[0], sw=2, rx=14)
    s.text(398, 172, "करण", 27, k[2], bold=True, anchor="middle")
    s.text(398, 200, "मन · बुद्धि", 19, INK, anchor="middle")
    s.text(398, 222, "इन्द्रिय", 19, INK, anchor="middle")
    s.arrow_right(504, 550, 188, LINE, 3)
    s.rect(556, 140, 204, 96, fill=j[1], stroke=j[0], sw=2, rx=14)
    s.text(658, 178, "ज्ञान", 27, j[2], bold=True, anchor="middle")
    s.text(658, 208, "प्रवर्तते", 19, INK, anchor="middle")
    r = P["brown"]
    s.rect(40, 268, 720, 130, fill=r[1], stroke=r[0], sw=2, rx=14)
    s.text(62, 300, "करण में दोष हो तो ज्ञान नहीं होता", 23, r[2], bold=True, maxw=680)
    s.text(62, 332, "अवैमल्य — करण मलिन (सङ्क्लिष्ट दर्पण): विक्षिप्त मन, मद, मूर्च्छा", 20, INK, maxw=690)
    s.text(62, 358, "अयोग — करण का योग नहीं (दर्पण ही नहीं): बधिरता, अन्धता", 20, INK, maxw=690)
    s.text(62, 384, "उपघात — चेतस् आहत (कलुष जल): आघात, नशा, उन्माद", 20, INK, maxw=690)
    s.text(400, 428, "दोष आत्मा में नहीं, करण में है — इसीलिए चिकित्सा मन, इन्द्रिय और शरीर पर होती है", 19, MUTED, anchor="middle", maxw=740)
    return s


def ks15_atma_linga():
    s = Svg(800, 566, "जीवित and मृत — आत्मलिङ्ग",
            "Comparison of a living body where the आत्मलिङ्ग are present with a dead body where they are absent: शून्यागार and पञ्चत्व.")
    s.header("जीवित या मृत — केवल लिङ्ग से", "च. शा. १/७०–७४ · वही शरीर, आत्मलिङ्ग की उपस्थिति से परखा")
    g = P["teal"]; r = P["slate"]
    s.rect(40, 136, 344, 46, fill=g[1], stroke=g[0], sw=2, rx=12)
    s.text(212, 168, "जीवित — लिङ्ग विद्यमान", 23, g[2], bold=True, anchor="middle")
    s.rect(416, 136, 344, 46, fill=r[1], stroke=r[0], sw=2, rx=12)
    s.text(588, 168, "मृत — लिङ्ग अनुपस्थित", 23, r[2], bold=True, anchor="middle")
    rows = ["प्राणापान · निमेष", "जीवन · मनसो गति", "इन्द्रियान्तरसञ्चार", "इच्छा · द्वेष · प्रयत्न", "बुद्धि · स्मृति · धृति", "अहङ्कार · चेतना"]
    y = 190
    for t in rows:
        s.rect(40, y, 344, 40, fill="#fff", stroke=LINE, sw=1, rx=8)
        s.text(58, y + 27, t, 20, INK, maxw=310)
        s.rect(416, y, 344, 40, fill="#fff", stroke=LINE, sw=1, rx=8)
        s.text(434, y + 27, "—", 20, MUTED, maxw=310)
        y += 46
    s.rect(40, 480, 720, 58, fill=r[1], stroke=r[0], sw=2, rx=12)
    s.text(60, 516, "आत्मा के जाने पर: शरीर शून्यागार, अचेतन; केवल पाँच भूत शेष = पञ्चत्व", 20, r[2], bold=True, maxw=680)
    return s

# ---------------------------------------------------------------- क्रियाशरीर 16 निद्रा
def ks16_nidra_mechanism():
    s = Svg(800, 500, "निद्रा कैसे आती है",
            "Two accounts side by side: चरक's tired मन and इन्द्रिय withdrawing from objects, and सुश्रुत's चेतनास्थान covered by तम.")
    s.header("निद्रा कैसे आती है — दो मार्ग", "चरक मन और इन्द्रिय से देखते हैं, सुश्रुत चेतनास्थान से")
    a = P["saffron"]; t = P["teal"]
    s.rect(40, 136, 344, 40, fill=a[1], stroke=a[0], sw=2, rx=10)
    s.text(212, 163, "चरक — च. सू. २१/३५", 21, a[2], bold=True, anchor="middle")
    s.rect(416, 136, 344, 40, fill=t[1], stroke=t[0], sw=2, rx=10)
    s.text(588, 163, "सुश्रुत — सु. शा. ४/३४", 21, t[2], bold=True, anchor="middle")
    rows = [
        ("मन क्लान्त", "हृदय = चेतनास्थान"),
        ("इन्द्रिय क्लमान्वित", "उस पर तम का आच्छादन"),
        ("विषयों से निवृत्ति", "चेतना का संकोच"),
        ("निद्रा", "निद्रा प्रवेश"),
    ]
    y = 190
    for i, (l, r) in enumerate(rows):
        col = P["brown"] if i == 3 else (a if True else t)
        s.rect(40, y, 344, 46, fill="#fff", stroke=a[0] if i < 3 else P["brown"][0], sw=2, rx=10)
        s.text(58, y + 30, l, 21, INK, maxw=310)
        s.rect(416, y, 344, 46, fill="#fff", stroke=t[0] if i < 3 else P["brown"][0], sw=2, rx=10)
        s.text(434, y + 30, r, 21, INK, maxw=310)
        if i < 3:
            s.arrow_down(212, y + 48, y + 64, LINE, 2)
            s.arrow_down(588, y + 48, y + 64, LINE, 2)
        y += 64
    s.text(400, 474, "दोनों में निद्रा चेतना का विषयों से हटना है; हेतु कफ और तम — शा. पू. ६/२४", 19, MUTED, anchor="middle", maxw=740)
    return s


def ks16_nidra_types():
    s = Svg(800, 566, "निद्रा के सात भेद",
            "Seven kinds of निद्रा with the verdict of च. सू. २१/५९: भूतधात्री, अघस्य मूल, and the five counted among diseases.")
    s.header("निद्रा के सात भेद", "च. सू. २१/५८–५९ · केवल एक भूतधात्री है")
    rows = [
        ("तमोभवा", "तम से", "अघ का मूल", "red"),
        ("श्लेष्मसमुद्भवा", "कफ से", "व्याधि", "saffron"),
        ("मनःश्रमसम्भवा", "मन के श्रम से", "व्याधि", "saffron"),
        ("शरीरश्रमसम्भवा", "शरीर के श्रम से", "व्याधि", "saffron"),
        ("आगन्तुकी", "आगन्तुक कारण से", "व्याधि", "saffron"),
        ("व्याध्यनुवर्तिनी", "व्याधि के साथ", "व्याधि", "saffron"),
        ("रात्रिस्वभावप्रभवा", "रात्रि के स्वभाव से", "भूतधात्री", "green"),
    ]
    y = 134
    for name, how, verdict, col in rows:
        c = P[col]
        s.rect(34, y, 732, 46, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(54, y + 30, name, 22, c[2], bold=True, maxw=250)
        s.text(320, y + 30, how, 20, INK, maxw=220)
        s.text(744, y + 30, verdict, 20, c[2], bold=True, anchor="end", maxw=200)
        y += 52
    s.text(400, 528, "सुश्रुत के तीन: तामसी, स्वाभाविकी, वैकारिकी — अन्तिम दो चरक के रात्रि-स्वभाव और व्याधि से मिलते हैं", 17, MUTED, anchor="middle", maxw=690)
    return s


def ks16_swapna_types():
    s = Svg(800, 470, "स्वप्न के सात प्रकार",
            "Seven kinds of dream from च. इ. ५/४३ with fruit: five अफल, भाविक and दोषज फलवान्.")
    s.header("स्वप्न के सात प्रकार", "च. इ. ५/४३–४४ · केवल भाविक और दोषज फलवान्")
    y = 140
    for name, how in [("दृष्ट", "पहले देखा"), ("श्रुत", "पहले सुना"), ("अनुभूत", "पहले अनुभूत"), ("प्रार्थित", "प्रार्थना से"), ("कल्पित", "कल्पना से")]:
        s.rect(40, y, 420, 42, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
        s.text(58, y + 28, name, 21, P["saffron"][2], bold=True, maxw=140)
        s.text(196, y + 28, how, 20, INK, maxw=170)
        s.text(442, y + 28, "अफल", 19, MUTED, anchor="end", maxw=60)
        y += 48
    s.rect(516, 140, 244, 34, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=8)
    s.text(638, 163, "फलवान्", 20, P["teal"][2], bold=True, anchor="middle")
    y2 = 182
    for name, how in [("भाविक", "आगे होने का संकेत"), ("दोषज", "दोषों से उत्पन्न")]:
        s.rect(516, y2, 244, 42, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=10)
        s.text(534, y2 + 28, name, 21, P["teal"][2], bold=True, maxw=100)
        s.text(626, y2 + 28, how, 18, INK, maxw=130)
        y2 += 48
    s.text(400, 432, "दिवास्वप्न का स्वप्न, अति-ह्रस्व और अति-दीर्घ स्वप्न भी अफल — च. इ. ५/४४", 19, MUTED, anchor="middle", maxw=740)
    return s

# ---------------------------------------------------------------- क्रियाशरीर 17 रक्त धातु
def ks17_erythropoiesis():
    s = Svg(800, 470, "erythropoiesis — stages and control",
            "The red cell line from proerythroblast to erythrocyte, with the site, the hormone that drives it and the raw materials.")
    s.header("erythropoiesis", "मज्जा में छह चरण, और उन्हें चलाने वाले कारक")
    # The six stages are a maturation sequence, so the colour is a sequence: one hue stepped
    # through increasing depth. Two tints of the same hue would read as a grouping, and the
    # grouping would land in the wrong place (haemoglobin starts at basophil erythroblast).
    DEPTH = [("#faf3e8", "#8a5a2b", "#6b4420"),
             ("#f1e2c9", "#8a5a2b", "#6b4420"),
             ("#e6d0ae", "#81552a", "#63401d"),
             ("#d7b489", "#78502a", "#5c3b1a"),
             ("#bb8d58", "#6f4722", "#4a3016"),
             ("#8a5a2b", "#6b4420", "#fffdf8")]
    stages = [("proerythroblast", "प्रथम प्रतिबद्ध कोशिका"),
              ("basophil erythroblast", "haemoglobin आरम्भ"),
              ("polychromatophil", "मिश्रित रञ्जन"),
              ("orthochromatic", "केन्द्रक बाहर निकलता है"),
              ("reticulocyte", "रक्त में, १–२ दिन में परिपक्व"),
              ("erythrocyte", "परिपक्व, लगभग १२० दिन")]
    x0, y0, bw, bh, gap = 34, 138, 232, 62, 14
    for i, (name, note) in enumerate(stages):
        fillc, strokec, textc = DEPTH[i]
        row, col_i = divmod(i, 3)
        x = x0 + col_i * (bw + gap)
        y = y0 + row * (bh + 40)
        s.rect(x, y, bw, bh, fill=fillc, stroke=strokec, sw=2, rx=12)
        s.text(x + 14, y + 26, name, 15 if len(name) > 14 else 19, textc, bold=True, maxw=bw - 28)
        s.text(x + 14, y + 48, note, 16, INK if i < 5 else "#fdf6ea", maxw=bw - 28)
        if col_i < 2:
            s.arrow_right(x + bw + 1, x + bw + gap - 1, y + bh / 2, LINE, 2)
    # row 1 -> row 2 connector
    s.line(x0 + 2 * (bw + gap) + bw / 2, y0 + bh, x0 + 2 * (bw + gap) + bw / 2, y0 + bh + 14, LINE, 2)
    s.line(x0 + 2 * (bw + gap) + bw / 2, y0 + bh + 14, x0 + bw / 2, y0 + bh + 14, LINE, 2)
    s.arrow_down(x0 + bw / 2, y0 + bh + 14, y0 + bh + 40, LINE, 2)
    yb = y0 + 2 * (bh + 40) + 6
    s.rect(34, yb, 356, 86, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=12)
    s.text(52, yb + 26, "नियंत्रण", 20, P["slate"][2], bold=True)
    s.text(52, yb + 50, "ऊतकीय O₂ कमी → erythropoietin", 17, INK, maxw=326)
    s.text(52, yb + 72, "≈९०% वृक्क से, शेष यकृत् से", 17, INK, maxw=326)
    s.rect(410, yb, 356, 86, fill=P["neutral"][1], stroke=P["neutral"][0], sw=2, rx=12)
    s.text(428, yb + 26, "कच्चा माल", 20, P["neutral"][2], bold=True)
    s.text(428, yb + 50, "लोहा haem के लिए · B12-folate DNA के लिए", 17, INK, maxw=326)
    s.text(428, yb + 72, "protein, ताँबा, vitamin C और B6", 17, INK, maxw=326)
    return s


def ks17_haemostasis():
    s = Svg(800, 552, "रक्तस्राव की रोक — four steps and three pathways",
            "The four steps of haemostasis and the extrinsic, intrinsic and common pathways with the test that reads each.")
    s.header("रक्तस्राव की रोक", "चार चरण, और जमाव के तीन मार्ग")
    steps = [("१. वाहिनी संकुचन", "myogenic sphincter, TXA₂", "saffron"),
             ("२. platelet plug", "collagen + vWF → आसंजन, ADP-TXA₂ → एकत्रीकरण", "saffron"),
             ("३. जमाव", "fibrin plug को बंद कर देता है", "teal"),
             ("४. संहरण और fibrinolysis", "plasmin, tPA से सक्रिय", "purple")]
    y = 134
    for name, note, col in steps:
        c = P[col]
        s.rect(34, y, 732, 54, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(54, y + 24, name, 20, c[2], bold=True, maxw=300)
        s.text(54, y + 45, note, 17, INK, maxw=690)
        y += 60
    yb = y + 8
    s.rect(34, yb, 232, 108, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=12)
    s.text(52, yb + 28, "बाह्य मार्ग", 19, P["slate"][2], bold=True)
    s.text(52, yb + 54, "III + VII → X", 17, INK, maxw=200)
    s.text(52, yb + 78, "तेज़; PT से परीक्षित", 16, INK, maxw=200)
    s.rect(284, yb, 232, 108, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(302, yb + 28, "आन्तरिक मार्ग", 19, P["teal"][2], bold=True)
    s.text(302, yb + 54, "XII → XI → IX+VIII → X", 16, INK, maxw=200)
    s.text(302, yb + 78, "धीमा; aPTT से परीक्षित", 16, INK, maxw=200)
    s.rect(534, yb, 232, 108, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=12)
    s.text(552, yb + 28, "सामान्य मार्ग", 19, P["brown"][2], bold=True)
    s.text(552, yb + 52, "Xa + V + Ca²⁺ + PL", 16, INK, maxw=200)
    s.text(552, yb + 74, "→ thrombin → fibrin", 15, INK, maxw=205)
    s.text(552, yb + 96, "XIII स्थिर करता है", 15, INK, maxw=200)
    s.text(400, yb + 138, "vitamin K पर निर्भर: II, VII, IX, X तथा protein C और S · haemophilia A = VIII, B = IX", 16, MUTED, anchor="middle", maxw=700)
    return s


def ks17_rakta_dhatu():
    s = Svg(800, 470, "रञ्जन — from रस to रक्त",
            "The classical account: rasa reaches liver and spleen, is coloured by रञ्जक पित्त, and becomes रक्त; those organs are the root of रक्तवह स्रोतस्.")
    s.header("रञ्जन — रस से रक्त", "सु. सू. १४/४–५ · च. वि. ५/७")
    a = P["saffron"]; t = P["teal"]; g = P["brown"]
    s.rect(40, 140, 200, 88, fill=a[1], stroke=a[0], sw=2, rx=14)
    s.text(140, 178, "रस", 26, a[2], bold=True, anchor="middle")
    s.text(140, 206, "आप्य, जलीय भाग", 17, INK, anchor="middle")
    s.arrow_right(246, 292, 184, LINE, 3)
    s.rect(298, 140, 210, 88, fill=t[1], stroke=t[0], sw=2, rx=14)
    s.text(403, 174, "यकृत् · प्लीहा", 23, t[2], bold=True, anchor="middle")
    s.text(403, 202, "रञ्जक पित्त का स्थान", 17, INK, anchor="middle")
    s.arrow_right(514, 556, 184, LINE, 3)
    s.rect(562, 140, 198, 88, fill=g[1], stroke=g[0], sw=2, rx=14)
    s.text(661, 178, "रक्त", 26, g[2], bold=True, anchor="middle")
    s.text(661, 206, "विशुद्ध = रञ्जित, अविकृत", 16, INK, anchor="middle")
    s.rect(40, 258, 720, 62, fill=g[1], stroke=g[0], sw=2, rx=12)
    s.text(60, 286, "यकृत् और प्लीहा ही रक्तवह स्रोतस् के मूल हैं", 21, g[2], bold=True, maxw=680)
    s.text(60, 308, "शोणितवहानां स्रोतसां यकृन्मूलं प्लीहा च — च. वि. ५/७", 18, INK, maxw=680)
    s.rect(40, 334, 348, 96, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(58, 362, "मात्रा", 19, a[2], bold=True)
    s.text(58, 386, "रक्त = अष्ट अञ्जलि", 18, INK, maxw=310)
    s.text(58, 408, "रस = नव, उदक = दश (चरक)", 17, INK, maxw=310)
    s.rect(412, 334, 348, 96, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(430, 362, "कार्य", 19, P["teal"][2], bold=True)
    s.text(430, 386, "वर्ण, मांस-पुष्टि, जीवन (सुश्रुत)", 17, INK, maxw=310)
    s.text(430, 408, "बल, वर्ण, सुख, आयु (च. सू. २४/४)", 17, INK, maxw=310)
    return s


# ---------------------------------------------------------------- क्रियाशरीर 18 व्याधिक्षमत्व-बल-ओज
def ks18_vyadhikshamatva():
    s = Svg(800, 470, "व्याधिक्षमत्व — the two powers",
            "Chakrapani's two-fold reading of च. सू. २८/७ and the seven bodies the verse calls अव्याधिसह.")
    s.header("व्याधिक्षमत्व के दो पक्ष", "च. सू. २८/७ · रोग उत्पन्न न हो, और उत्पन्न रोग का बल रुके")
    a = P["slate"]; b = P["teal"]
    s.rect(34, 132, 356, 118, fill=a[1], stroke=a[0], sw=2, rx=14)
    s.text(52, 162, "१. रोग-अनुत्पत्ति", 22, a[2], bold=True)
    s.text(52, 190, "रोग उत्पन्न ही न हो", 18, INK, maxw=320)
    s.text(52, 214, "आधुनिक: त्वचा-श्लेष्मा अवरोध,", 16, INK, maxw=320)
    s.text(52, 236, "जन्मजात रक्षा, टीकाकरण", 16, INK, maxw=320)
    s.rect(410, 132, 356, 118, fill=b[1], stroke=b[0], sw=2, rx=14)
    s.text(428, 162, "२. रोग-बल-प्रतिघात", 22, b[2], bold=True)
    s.text(428, 190, "उत्पन्न रोग का बल रुके", 18, INK, maxw=320)
    s.text(428, 214, "आधुनिक: प्रभावी प्रतिरक्षा अनुक्रिया", 16, INK, maxw=320)
    s.text(428, 236, "और स्वस्थ होना", 16, INK, maxw=320)
    s.text(40, 282, "अव्याधिसह शरीर — सात, प्रत्येक अलग", 20, P["brown"][2], bold=True)
    items = ["अतिस्थूल", "अतिकृश", "अनिविष्ट मांस-शोणित-अस्थि", "दुर्बल"]
    items2 = ["असात्म्याहारोपचित", "अल्पाहारी", "अल्पसत्त्व"]
    x = 34
    for it in items:
        w = 176
        s.rect(x, 298, w, 40, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=8)
        s.text(x + w / 2, 324, it, 14, P["brown"][2], bold=True, anchor="middle", maxw=w - 12)
        x += w + 8
    x = 34
    for it in items2:
        w = 236
        s.rect(x, 346, w, 40, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=8)
        s.text(x + w / 2, 372, it, 16, P["brown"][2], bold=True, anchor="middle", maxw=w - 12)
        x += w + 8
    s.text(400, 418, "विपरीत शरीर व्याधिसह होते हैं · तीन निषेध: अपथ्य, दोष-बल और शरीर सब समान नहीं", 17, MUTED, anchor="middle", maxw=740)
    return s


def ks18_trividha_bala():
    s = Svg(800, 496, "त्रिविध बल — three kinds of strength",
            "सहज, कालज and युक्तिकृत बल from च. सू. ११/३६ with their source and the modern teaching parallel.")
    s.header("त्रिविध बल", "च. सू. ११/३६ · सहज, कालज, युक्तिकृत")
    rows = [("सहज", "जन्मजात; शुक्र-शोणित से", "जन्मजात प्रतिरक्षा, HLA प्रकार", "blue"),
            ("कालज", "ऋतु-विभाग और आयु से", "नवजात-वृद्ध, मौसमी संक्रमण", "saffron"),
            ("युक्तिकृत", "आहार, चेष्टा, निद्रा, रसायन", "अर्जित प्रतिरक्षा, टीका, पोषण", "green")]
    y = 136
    for name, src, modern, col in rows:
        c = P[col]
        s.rect(34, y, 150, 86, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(109, y + 42, name, 24, c[2], bold=True, anchor="middle")
        s.text(109, y + 68, "बल", 16, c[2], anchor="middle")
        s.rect(196, y, 300, 86, fill="#ffffff", stroke=c[0], sw=2, rx=12)
        s.text(212, y + 30, "स्रोत", 15, MUTED, bold=True)
        s.text(212, y + 54, src, 17, INK, maxw=272)
        s.rect(508, y, 258, 86, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(522, y + 30, "आधुनिक समानान्तर", 15, c[2], bold=True)
        s.text(522, y + 54, modern, 15, INK, maxw=232)
        y += 94
    s.text(400, 460, "सहज बल दिया नहीं जा सकता; युक्तिकृत बल ही वह है जो चिकित्सक बढ़ा सकता है", 17, MUTED, anchor="middle", maxw=740)
    return s


def ks18_oja():
    s = Svg(800, 470, "ओज — supreme essence, seat and loss",
            "ओज as the परम तेज of all dhatus, called बल by सुश्रुत, seated in the heart per च. सू. १७/७४, with its causes of loss and three stages.")
    s.header("ओज — धातुओं का परम तेज", "सु. सू. १५/१९–२० · च. सू. १७/७४ · सु. सू. १५/२३")
    g = P["purple"]
    s.rect(34, 132, 732, 74, fill=g[1], stroke=g[0], sw=2, rx=12)
    s.text(54, 162, "रस → रक्त → मांस → मेद → अस्थि → मज्जा → शुक्र", 20, g[2], bold=True, maxw=690)
    s.text(54, 190, "इन सबका जो परम तेज है वही ओज है — और उसी को बल कहा गया (सु. सू. १५/१९)", 17, INK, maxw=690)
    s.rect(34, 218, 356, 92, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=12)
    s.text(52, 246, "स्थान और रूप", 19, P["brown"][2], bold=True)
    s.text(52, 272, "हृदय में स्थित, शुद्ध, ईषत् सपीतक", 17, INK, maxw=320)
    s.text(52, 296, "उसके नाश से मनुष्य नष्ट होता है", 16, INK, maxw=320)
    s.rect(410, 218, 356, 92, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(428, 246, "क्षय के कारण", 19, P["saffron"][2], bold=True)
    s.text(428, 272, "अभिघात, धातु-क्षय, क्रोध, शोक,", 16, INK, maxw=320)
    s.text(428, 296, "चिन्ता, श्रम, क्षुधा", 16, INK, maxw=320)
    s.text(40, 340, "तीन अवस्थाएँ — क्रम में", 19, g[2], bold=True)
    st = [("१. वैक्षण्य / व्यापत्", "विचलित, किन्तु अभी नष्ट नहीं", "saffron", None),
          ("२. विस्रंस", "आश्रय से ढलकना", "teal", None),
          ("३. क्षय", "वास्तविक ह्रास", "neutral", False)]
    x = 34
    for name, note, col, arrow in st:
        c = P[col]
        fill = _hatch_fill(s, "o18", "#9a927e") if arrow is False else c[1]
        s.rect(x, 354, 232, 62, fill=fill, stroke=c[0], sw=2, rx=10)
        if arrow is False:
            s.rect(x + 7, 361, 218, 48, fill="#fffdf8", stroke="none", sw=0, rx=7)
        if arrow is not None:
            _arrow(s, x + 22, 374, arrow, c[0], 7)
            s.text(x + 40, 380, name, 18, c[2], bold=True, maxw=180)
        else:
            s.text(x + 14, 380, name, 18, c[2], bold=True, maxw=206)
        s.text(x + 14, 402, note, 15, INK, maxw=206)
        x += 244
    s.text(400, 444, "ओज और प्रतिरक्षा एक नहीं — सम्बन्ध केवल शैक्षणिक है", 16, MUTED, anchor="middle", maxw=700)
    return s



# ---------------------------------------------------------------- क्रियाशरीर 19 हृदय और रस-संवहन
def ks19_conduction():
    s = Svg(800, 500, "हृदय का चालन तन्त्र — conduction system",
            "SA node to Purkinje fibres with the intrinsic rate at each pacemaker and the ECG wave each step produces.")
    s.header("चालन तन्त्र — क्रम और वेग", "SA node से Purkinje तन्तु तक · और ECG पर उसका प्रतिबिम्ब")
    # One hue stepped through increasing depth: the rows are a sequence, so the colour is a
    # sequence too. No dosha colour appears here, and no colour carries a scale of its own.
    DEPTH = [("#f6ecdf", "#8a5a2b", "#6b4420"),
             ("#ecd7b8", "#8a5a2b", "#6b4420"),
             ("#dcbb90", "#7d5127", "#63401d"),
             ("#c2945f", "#6f4722", "#4a3016"),
             ("#8a5a2b", "#6b4420", "#fffdf8")]
    steps = [("SA node", "७०–८०/मिनट", "P तरंग"),
             ("अलिन्द पेशी", "syncytium — एक इकाई", "—"),
             ("AV node", "विलम्ब ≈ ०.१ सेकंड", "PR ०.१२–०.२०"),
             ("His bundle · शाखाएँ", "निलय में तेज़ प्रसार", "QRS ०.०६–०.१०"),
             ("Purkinje तन्तु", "१.५–४ मी/से, सबसे तेज़", "निलय-विध्रुवण पूर्ण")]
    s.text(50, 130, "चरण", 13, MUTED, bold=True)
    s.text(362, 130, "विवरण", 13, MUTED, bold=True)
    s.text(624, 130, "ECG", 13, MUTED, bold=True)
    y = 142
    for (name, rate, ecg), (fillc, strokec, textc) in zip(steps, DEPTH):
        s.rect(34, y, 300, 52, fill=fillc, stroke=strokec, sw=2, rx=10)
        s.text(50, y + 33, name, 20, textc, bold=True, maxw=270)
        s.rect(346, y, 250, 52, fill="#ffffff", stroke=strokec, sw=2, rx=10)
        s.text(362, y + 33, rate, 17, INK, maxw=220)
        s.rect(608, y, 158, 52, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=10)
        s.text(624, y + 33, ecg, 16, P["purple"][2], maxw=130)
        y += 58
    s.text(400, 476, "AV विलम्ब से अलिन्द पहले खाली होते हैं · लम्बे अनुत्क्रमण काल से tetanus नहीं होता", 16, MUTED, anchor="middle", maxw=740)
    return s


def ks19_cardiac_cycle():
    s = Svg(800, 500, "हृदय-चक्र — the cardiac cycle",
            "The five phases of the cycle at 75 per minute with valve state, the sound produced and the volume that moves.")
    s.header("हृदय-चक्र", "०.८ सेकंड का चक्र · पाँच अवस्थाएँ, चार ध्वनियाँ")
    rows = [("१. अलिन्द संकुचन", "०.१ सेकंड", "AV खुले, अर्धचन्द्र बंद", "भराव का २०–२५% · S4", "saffron"),
            ("२. समआयतनिक संकुचन", "—", "सभी बंद", "S1 — AV valve बंद", "red"),
            ("३. निष्कासन", "—", "SL खुले", "SV ≈ ७० mL", "teal"),
            ("४. समआयतनिक शिथिलन", "—", "सभी बंद", "S2 — SL valve बंद", "blue"),
            ("५. भराव और diastasis", "—", "AV खुले", "अधिकतर भराव निष्क्रिय · S3", "green")]
    y = 130
    for name, dur, valve, event, col in rows:
        c = P[col]
        s.rect(34, y, 236, 48, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(50, y + 30, name, 18, c[2], bold=True, maxw=206)
        s.rect(280, y, 190, 48, fill="#ffffff", stroke=c[0], sw=2, rx=10)
        s.text(292, y + 30, valve, 13, INK, maxw=166)
        s.rect(480, y, 286, 48, fill="#ffffff", stroke=c[0], sw=2, rx=10)
        s.text(492, y + 30, event, 14, INK, maxw=262)
        y += 54
    s.rect(34, 410, 356, 54, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=10)
    s.text(50, 434, "संकुचन ०.३ सेकंड · अनुशिथिलन ०.५ सेकंड", 16, P["purple"][2], bold=True, maxw=326)
    s.text(50, 455, "तेज़ गति पर अनुशिथिलन सबसे अधिक छोटा", 15, INK, maxw=326)
    s.rect(410, 410, 356, 54, fill=P["green"][1], stroke=P["green"][0], sw=2, rx=10)
    s.text(426, 434, "EDV १२० · ESV ५० · SV ७० mL", 16, P["green"][2], bold=True, maxw=326)
    s.text(426, 455, "निक्षेपण अंश ५५–७०% · CO ≈ ५ लीटर/मिनट", 15, INK, maxw=326)
    return s


def ks19_hridaya_rasa():
    s = Svg(800, 470, "हृदय-रस संवहन — hridaya as mahamula",
            "हृदय as the great root holding para ojas, the ten dhamanis of चरक and the twenty-four of सुश्रुत, and व्यान spreading रस by विक्षेप.")
    s.header("हृदय-रस संवहन", "च. सू. ३० · च. वि. ५/७ · च. चि. १५/३६ · सु. सू. १४/३")
    g = P["brown"]
    s.rect(280, 128, 240, 74, fill=g[1], stroke=g[0], sw=2, rx=14)
    s.text(400, 158, "हृदय", 26, g[2], bold=True, anchor="middle")
    s.text(400, 186, "महामूल · पर ओज · चेतना", 16, INK, anchor="middle")
    s.arrow_down(400, 204, 232, LINE, 3)
    s.rect(34, 236, 356, 92, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(52, 264, "चरक — दश धमनियाँ", 19, P["saffron"][2], bold=True)
    s.text(52, 290, "रसवह स्रोतस् का मूल", 17, INK, maxw=320)
    s.text(52, 314, "हृदय + दश धमनियाँ (च. वि. ५/७)", 16, INK, maxw=320)
    s.rect(410, 236, 356, 92, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(428, 264, "सुश्रुत — चौबीस धमनियाँ", 19, P["teal"][2], bold=True)
    s.text(428, 290, "१० ऊर्ध्वगामी · १० अधोगामी", 17, INK, maxw=320)
    s.text(428, 314, "४ तिर्यग्गामी (सु. सू. १४/३)", 16, INK, maxw=320)
    s.rect(34, 344, 732, 62, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=12)
    s.text(54, 372, "व्यान वायु — विक्षेप", 20, P["blue"][2], bold=True, maxw=690)
    s.text(54, 394, "युगपत् सर्वतः अजस्रम् — रस एक साथ, सब ओर, निरन्तर (च. चि. १५/३६)", 16, INK, maxw=690)
    s.text(400, 438, "धमनी ध्मान से · सिरा सरण से · स्रोतस् स्रवण से — नाम कार्य से, रचना से नहीं", 16, MUTED, anchor="middle", maxw=740)
    return s



# ---------------------------------------------------------------- क्रियाशरीर 20 मांस धातु
def ks20_sarcomere():
    s = Svg(800, 470, "sarcomere — what shortens and what does not",
            "The sarcomere from Z line to Z line with the A band, I band and H zone, and what each does during contraction.")
    s.header("पेशी-खंड", "sarcomere · Z रेखा से Z रेखा · क्या घटता है, क्या स्थिर रहता है")
    # relaxed
    y = 150
    s.text(34, y - 12, "शिथिल", 17, MUTED, bold=True)
    s.line(40, y + 20, 760, y + 20, LINE, 2)
    for zx in (60, 740):
        s.line(zx, y, zx, y + 40, INK, 3)
    s.rect(60, y + 8, 680, 24, fill=P["slate"][1], stroke=P["slate"][0], sw=1, rx=3)
    s.rect(260, y + 8, 280, 24, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=3)
    s.text(160, y + 26, "I band", 15, P["slate"][2], bold=True, anchor="middle")
    s.text(400, y + 26, "A band", 16, P["brown"][2], bold=True, anchor="middle")
    s.text(640, y + 26, "I band", 15, P["slate"][2], bold=True, anchor="middle")
    s.rect(355, y + 8, 90, 24, fill="#ffffff", stroke=INK, sw=1, rx=2)
    s.text(400, y + 26, "H", 15, INK, bold=True, anchor="middle")
    # contracted
    y2 = 240
    s.text(34, y2 - 12, "संकुचित", 17, MUTED, bold=True)
    s.line(40, y2 + 20, 760, y2 + 20, LINE, 2)
    for zx in (140, 660):
        s.line(zx, y2, zx, y2 + 40, INK, 3)
    s.rect(140, y2 + 8, 520, 24, fill=P["slate"][1], stroke=P["slate"][0], sw=1, rx=3)
    s.rect(260, y2 + 8, 280, 24, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=3)
    s.text(196, y2 + 26, "I", 15, P["slate"][2], bold=True, anchor="middle")
    s.text(400, y2 + 26, "A band — वही लम्बाई", 15, P["brown"][2], bold=True, anchor="middle", maxw=266)
    s.text(604, y2 + 26, "I", 15, P["slate"][2], bold=True, anchor="middle")
    s.text(400, y2 + 58, "H क्षेत्र सिकुड़ा", 14, MUTED, anchor="middle")
    s.rect(34, 306, 356, 92, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(52, 334, "घटते हैं", 19, P["teal"][2], bold=True)
    s.text(52, 360, "I band और H क्षेत्र", 17, INK, maxw=320)
    s.text(52, 384, "Z रेखाएँ पास आती हैं", 16, INK, maxw=320)
    s.rect(410, 306, 356, 92, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(428, 334, "स्थिर रहता है", 19, P["purple"][2], bold=True)
    s.text(428, 360, "A band — मोटे myosin की लम्बाई", 16, INK, maxw=320)
    s.text(428, 384, "filament सरकते हैं, सिकुड़ते नहीं", 16, INK, maxw=320)
    s.text(400, 434, "troponin में — T tropomyosin बाँधता, I अवरोध करता, C calcium बाँधता", 16, MUTED, anchor="middle", maxw=740)
    return s


ATP_LABEL = {"no": "ATP: नहीं चाहिए", "charged": "ATP: लगा हुआ", "yes": "ATP: चाहिए"}


def ks20_crossbridge():
    s = Svg(800, 500, "संकुचन का चक्र — excitation-contraction coupling",
            "From the nerve impulse to relaxation, with the three steps that need ATP and the site each drug acts on.")
    s.header("संकुचन का चक्र", "तन्त्रिका आवेग से पेशी-शिथिलन तक · ATP तीन बार")
    steps = [("१. आवेग और युग्मन", "T-नलिका → DHP ग्राही → ryanodine ग्राही → Ca²⁺", "no", "slate"),
             ("२. calcium बंधन", "Ca²⁺ → troponin C → tropomyosin हटता है", "no", "saffron"),
             ("३. cross-bridge और power stroke", "myosin सिरा actin को खींचता है, Pi और ADP निकलते हैं", "charged", "teal"),
             ("४. अलगाव", "नया ATP बँधता है और सिरा अलग होता है", "yes", "purple"),
             ("५. शिथिलन", "SERCA calcium को जलाशय में वापस भेजता है", "yes", "brown")]
    y = 130
    for name, detail, atp, col in steps:
        c = P[col]
        s.rect(34, y, 520, 52, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(50, y + 22, name, 18, c[2], bold=True, maxw=490)
        s.text(50, y + 43, detail, 15, INK, maxw=490)
        s.rect(566, y + 8, 200, 36, fill="#ffffff", stroke=c[0], sw=2, rx=8)
        s.text(666, y + 32, ATP_LABEL[atp], 15, c[2], bold=True, anchor="middle")
        y += 52
    s.rect(34, 400, 732, 56, fill=P["red"][1], stroke=P["red"][0], sw=2, rx=12)
    s.text(54, 424, "ATP के अभाव में सिरे जुड़े रह जाते हैं — मृत्यु-दृढ़ता", 18, P["red"][2], bold=True, maxw=690)
    s.text(54, 446, "curare ग्राही अवरोधक · neostigmine esterase अवरोधक · myasthenia: ग्राही-विरुद्ध प्रतिपिण्ड", 14, INK, maxw=690)
    return s


def ks20_mamsa_dhatu():
    s = Svg(800, 470, "मांस धातु — formation, karma and root",
            "मांस as the third dhatu from रक्त, its लेपन karma, its upadhatu and mala, and स्नायु with त्वक् as the srotas root.")
    s.header("मांस धातु", "सु. सू. १४/१० · च. वि. ५/७ · च. चि. १५/१७")
    a = P["saffron"]; g = P["brown"]
    s.rect(34, 132, 168, 70, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(118, 162, "रस", 22, a[2], bold=True, anchor="middle")
    s.text(118, 186, "प्रथम धातु", 15, INK, anchor="middle")
    s.arrow_right(206, 244, 167, LINE, 3)
    s.rect(248, 132, 168, 70, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(332, 162, "रक्त", 22, P["teal"][2], bold=True, anchor="middle")
    s.text(332, 186, "द्वितीय", 15, INK, anchor="middle")
    s.arrow_right(420, 458, 167, LINE, 3)
    s.rect(462, 132, 168, 70, fill=g[1], stroke=g[0], sw=3, rx=12)
    s.text(546, 162, "मांस", 22, g[2], bold=True, anchor="middle")
    s.text(546, 186, "तृतीय · कर्म लेपन", 15, INK, anchor="middle")
    s.arrow_right(634, 672, 167, LINE, 3)
    s.rect(676, 132, 90, 70, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(721, 162, "मेद", 20, a[2], bold=True, anchor="middle")
    s.text(721, 186, "चतुर्थ", 14, INK, anchor="middle")
    s.rect(34, 222, 356, 96, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=12)
    s.text(52, 250, "उपधातु और मल", 19, P["slate"][2], bold=True)
    s.text(52, 276, "उपधातु — वसा और छह त्वक्-स्तर", 16, INK, maxw=320)
    s.text(52, 300, "मल — ख-मल (कान, नाक, नेत्र)", 16, INK, maxw=320)
    s.rect(410, 222, 356, 96, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(428, 250, "स्रोतस् मूल", 19, P["purple"][2], bold=True)
    s.text(428, 276, "स्नायु और त्वक् (च. वि. ५/७)", 16, INK, maxw=320)
    s.text(428, 300, "पेशी स्नायु से बँधती, त्वक् से ढकी", 16, INK, maxw=320)
    s.rect(34, 334, 732, 76, fill=g[1], stroke=g[0], sw=2, rx=12)
    s.text(54, 362, "पेशी की गणना", 19, g[2], bold=True, maxw=690)
    s.text(54, 386, "सुश्रुत ५०० — ४०० शाखा, ६६ कोष्ठ, ३४ ग्रीवा से ऊर्ध्व; स्त्रियों में +२०", 16, INK, maxw=690)
    s.text(54, 406, "चरक ४०० (च. शा. ७/१४) — दोनों गणनाएँ अलग, मिलाई नहीं जानी चाहिए", 15, INK, maxw=690)
    s.text(400, 434, "क्षय में दस स्थान सूखते हैं — रौक्ष्य, तोद, सदन और धमनीशैथिल्य के साथ (सु. सू. १५)", 15, MUTED, anchor="middle", maxw=740)
    return s



# ---------------------------------------------------------------- क्रियाशरीर 21 मेद धातु
def ks21_fat_storage():
    s = Svg(800, 470, "मेद — storage and release",
            "The fed state with lipoprotein lipase under insulin, and the fasting state with hormone-sensitive lipase under the counter-regulatory hormones.")
    s.header("मेद का भंडारण और मुक्ति", "भीतर LPL · बाहर HSL")
    a = P["green"]; b = P["saffron"]
    s.rect(34, 130, 356, 130, fill=a[1], stroke=a[0], sw=2, rx=14)
    s.text(52, 158, "भोजन के बाद — भंडारण", 19, a[2], bold=True, maxw=320)
    s.text(52, 184, "insulin → LPL सक्रिय", 17, INK, maxw=320)
    s.text(52, 208, "chylomicron · VLDL से वसा-अम्ल", 16, INK, maxw=320)
    s.text(52, 232, "glycerol-3-phosphate से पुनः एस्टरीकरण", 15, INK, maxw=320)
    s.rect(410, 130, 356, 130, fill=b[1], stroke=b[0], sw=2, rx=14)
    s.text(428, 158, "उपवास · व्यायाम · तनाव — मुक्ति", 19, b[2], bold=True, maxw=320)
    s.text(428, 184, "HSL + ATGL triglyceride तोड़ते हैं", 15, INK, maxw=330)
    s.text(428, 208, "adrenaline · glucagon · cortisol", 16, INK, maxw=320)
    s.text(428, 232, "GH · thyroid — insulin रोकता है", 15, INK, maxw=320)
    s.arrow_right(392, 408, 195, LINE, 3)
    s.rect(34, 278, 356, 74, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=12)
    s.text(52, 306, "मुक्त वसा-अम्ल + glycerol", 18, P["blue"][2], bold=True, maxw=320)
    s.text(52, 332, "FFA albumin पर बँधकर ऊतकों तक जाते हैं", 15, INK, maxw=330)
    s.rect(410, 278, 356, 74, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(428, 306, "दीर्घ उपवास · अनियंत्रित मधुमेह", 17, P["purple"][2], bold=True, maxw=320)
    s.text(428, 332, "यकृत् में ketone bodies बनती हैं", 15, INK, maxw=320)
    s.text(400, 386, "वसा = ९ kcal प्रति ग्राम · carbohydrate और protein = ४ · वसा सबसे सघन भंडार", 16, MUTED, anchor="middle", maxw=740)
    s.text(400, 414, "श्वेत वसा जमा करती है · भूरी वसा UCP-1 से ऊष्मा बनाती है · आन्तरिक वसा अधिक हानिकारक", 15, MUTED, anchor="middle", maxw=740)
    return s


def ks21_sthaulya():
    s = Svg(800, 500, "स्थौल्य का चक्र — the obesity cycle",
            "Charaka's cycle: meda covers the pathways, vayu in the koshta fans agni, hunger and thirst rise, and only meda grows.")
    s.header("स्थौल्य का चक्र", "च. सू. २१/४–६ · मेद मार्ग ढकता है, अग्नि बढ़ती है, भूख बढ़ती है")
    g = P["brown"]
    boxes = [("१. अति-आहार, अव्यायाम, दिवास्वप्न", "गुरु-मधुर-शीत-स्निग्ध भोजन · बीज-स्वभाव", "saffron", None),
             ("२. मेद वृद्धि", "केवल मेद बढ़ता है, अन्य धातु नहीं", "neutral", True),
             ("३. मार्गावरोध", "मेद से स्रोतस् ढक जाते हैं", "neutral_plain", None),
             ("४. कोष्ठ में वायु, अग्नि प्रदीप्त", "आहार शीघ्र पचता है, भूख-प्यास बढ़ती है", "teal", None),
             ("५. पुनः अति-आहार", "चक्र बंद हो जाता है", "purple", None)]
    y = 132
    for name, detail, col, arrow in boxes:
        c = ("#ffffff",) + P["neutral"][1:] if col == "neutral_plain" else P[col]
        s.rect(34, y, 732, 52, fill=c[1], stroke=c[0], sw=2, rx=10)
        if arrow is not None:
            _arrow(s, 62, y + 20, arrow, c[0], 8)
            s.text(80, y + 22, name, 18, c[2], bold=True, maxw=660)
        else:
            s.text(52, y + 22, name, 18, c[2], bold=True, maxw=690)
        s.text(52, y + 43, detail, 15, INK, maxw=690)
        y += 58
    s.text(400, 452, "आठ दोष — आयु-ह्रास · जव-उपरोध · कृच्छ्र-व्यवायता · दौर्बल्य · दौर्गन्ध्य · स्वेद-आबाध · क्षुधा · पिपासा", 15, MUTED, anchor="middle", maxw=740)
    s.text(400, 476, "दुर्बलता का कारण — केवल मेद बढ़ता है, बल नहीं", 15, MUTED, anchor="middle", maxw=740)
    return s


def ks21_meda_dhatu():
    s = Svg(800, 470, "मेद धातु — karma, root and quantity",
            "मेद from मांस, its karma from सु. सू. १५, the root वृक्कौ and वपावहन, and the anjali measure against वसा.")
    s.header("मेद धातु", "सु. सू. १५ · च. वि. ५/७ · च. शा. ७/१५")
    a = P["saffron"]; g = P["purple"]
    s.rect(34, 130, 200, 66, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(134, 158, "मांस", 21, a[2], bold=True, anchor="middle")
    s.text(134, 182, "तृतीय धातु", 14, INK, anchor="middle")
    s.arrow_right(240, 288, 163, LINE, 3)
    s.rect(292, 130, 216, 66, fill=g[1], stroke=g[0], sw=4.5, rx=12)
    s.text(400, 158, "मेद", 21, g[2], bold=True, anchor="middle")
    s.text(400, 182, "मेदोधात्वग्नि से", 14, INK, anchor="middle")
    s.arrow_right(514, 562, 163, LINE, 3)
    s.rect(566, 130, 200, 66, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(666, 158, "अस्थि", 21, a[2], bold=True, anchor="middle")
    s.text(666, 182, "पंचम धातु", 14, INK, anchor="middle")
    s.rect(34, 212, 356, 104, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(52, 240, "कर्म (सु. सू. १५)", 19, P["teal"][2], bold=True)
    s.text(52, 266, "स्नेह · स्वेद · दृढ़त्व", 17, INK, maxw=320)
    s.text(52, 290, "अस्थियों की पुष्टि", 16, INK, maxw=320)
    s.text(52, 310, "उपधातु स्नायु · मल स्वेद", 15, INK, maxw=320)
    s.rect(410, 212, 356, 104, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(428, 240, "मूल (च. वि. ५/७)", 19, P["saffron"][2], bold=True)
    s.text(428, 266, "वृक्कौ और वपावहन", 18, INK, maxw=320)
    s.text(428, 290, "परिवृक्क वसा और omentum", 15, INK, maxw=320)
    s.text(428, 310, "आन्तरिक वसा के स्थान", 15, INK, maxw=320)
    s.rect(34, 330, 356, 74, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(52, 358, "प्रमाण (च. शा. ७/१५)", 18, P["purple"][2], bold=True)
    s.text(52, 384, "मेद २ अञ्जलि · वसा ३ अञ्जलि", 16, INK, maxw=320)
    n = P["neutral"]
    s.rect(410, 330, 356, 74, fill=_hatch_fill(s, "m21", "#9a927e"), stroke=n[0], sw=2, rx=12)
    s.rect(417, 337, 342, 60, fill="#fffdf8", stroke="none", sw=0, rx=9)
    _arrow(s, 436, 352, False, n[0], 7)
    s.text(452, 358, "क्षय (सु. सू. १५)", 18, n[2], bold=True)
    s.text(428, 384, "प्लीहा-वृद्धि · सन्धि-शून्यता · रौक्ष्य · मेदुर-मांस-प्रार्थना", 14, INK, maxw=320)
    s.text(400, 428, "मेद और वसा एक नहीं — वसा मांस की उपधातु है, मेद धातु", 16, MUTED, anchor="middle", maxw=740)
    return s



# ---------------------------------------------------------------- क्रियाशरीर 22 शुक्र-आर्तव
def ks22_hpo_axis():
    s = Svg(800, 470, "पुरुष-अक्ष — the male axis",
            "Pulsatile GnRH to FSH and LH, the two testicular cell types and their feedbacks, and the temperature requirement.")
    s.header("पुरुष प्रजनन-अक्ष", "GnRH → FSH/LH → Sertoli और Leydig")
    a = P["blue"]; b = P["saffron"]; c = P["green"]
    s.rect(268, 128, 264, 54, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(400, 160, "hypothalamus — GnRH", 15, a[2], bold=True, anchor="middle")
    s.arrow_down(400, 182, 208, LINE, 3)
    s.rect(268, 212, 264, 46, fill=a[1], stroke=a[0], sw=2, rx=12)
    s.text(400, 240, "pituitary — FSH · LH", 15, a[2], bold=True, anchor="middle")
    s.arrow_down(340, 258, 292, LINE, 2)
    s.arrow_down(460, 258, 292, LINE, 2)
    s.rect(34, 296, 340, 96, fill=b[1], stroke=b[0], sw=2, rx=12)
    s.text(52, 322, "Sertoli कोशिका · FSH", 18, b[2], bold=True)
    s.text(52, 346, "रक्त-वृषण अवरोध · पोषण · ABP", 15, INK, maxw=304)
    s.text(52, 368, "inhibin → FSH का नियंत्रण", 15, INK, maxw=304)
    s.text(52, 386, "शुक्राणु-निर्माण ≈ ७४ दिन", 14, INK, maxw=304)
    s.rect(410, 296, 356, 96, fill=c[1], stroke=c[0], sw=2, rx=12)
    s.text(428, 322, "Leydig कोशिका · LH", 18, c[2], bold=True)
    s.text(428, 346, "testosterone", 16, INK, maxw=320)
    s.text(428, 368, "फीडबैक → hypothalamus और pituitary (LH)", 14, INK, maxw=320)
    s.text(428, 386, "DHT (5α-reductase) · oestrogen (aromatase)", 13, INK, maxw=320)
    s.text(400, 420, "वृषण शरीर के ताप से लगभग २ °C ठंडा — cryptorchidism और ऊष्मा शुक्राणु-निर्माण बिगाड़ते हैं", 15, MUTED, anchor="middle", maxw=740)
    return s


def ks22_ovarian_cycle():
    s = Svg(800, 500, "स्त्री-चक्र — ovarian and uterine cycles together",
            "The 28-day cycle: follicular phase with FSH and oestrogen, the LH surge and ovulation at day 14, the fixed luteal phase, and the matching endometrial phases.")
    s.header("अंडाशयी और गर्भाशयी चक्र", "२८ दिन · follicular बदलती है, luteal लगभग १४ दिन स्थिर")
    # timeline
    x0, x1, y = 60, 740, 150
    s.line(x0, y, x1, y, INK, 3)
    for d, lab in [(x0, "१"), (400, "१४"), (x1, "२८")]:
        s.line(d, y - 8, d, y + 8, INK, 2)
        s.text(d, y + 30, lab, 15, MUTED, anchor="middle")
    s.text(400, y - 18, "अंडोत्सर्ग — LH सर्ज", 15, P["brown"][2], bold=True, anchor="middle")
    s.rect(60, 196, 340, 60, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(76, 220, "follicular अवस्था (१–१४)", 17, P["saffron"][2], bold=True, maxw=310)
    s.text(76, 242, "FSH → पुटिका; theca androgen, granulosa oestrogen", 11, INK, maxw=336)
    s.rect(408, 196, 332, 60, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=10)
    s.text(424, 220, "luteal अवस्था (१५–२८)", 17, P["purple"][2], bold=True, maxw=302)
    s.text(424, 242, "पीतपिण्ड — progesterone, oestrogen, inhibin", 13, INK, maxw=302)
    s.rect(60, 272, 340, 56, fill=P["brown"][1], stroke=P["brown"][0], sw=2, rx=10)
    s.text(76, 296, "गर्भाशय — proliferative (६–१४)", 16, P["brown"][2], bold=True, maxw=310)
    s.text(76, 316, "oestrogen से पुनर्रचना, ग्रंथियाँ सीधी", 14, INK, maxw=310)
    s.rect(408, 272, 332, 56, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=10)
    s.text(424, 296, "गर्भाशय — secretory (१५–२८)", 16, P["teal"][2], bold=True, maxw=302)
    s.text(424, 316, "progesterone → कुंडलित ग्रन्थि, glycogen", 13, INK, maxw=302)
    s.rect(60, 344, 680, 56, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=10)
    s.text(76, 368, "ऋतुस्राव (१–५) — progesterone-oestrogen की गिरावट से कार्यात्मक स्तर निकलता है", 16, P["slate"][2], bold=True, maxw=650)
    s.text(76, 390, "सर्पिल धमनी संकुचन और prostaglandin · hCG न मिले तो पीतपिण्ड लुप्त", 14, INK, maxw=650)
    s.text(400, 428, "चक्र २१–३५ दिन · प्रवाह २–७ दिन · रक्तस्राव ३०–४० mL · ८० mL से अधिक = menorrhagia", 15, MUTED, anchor="middle", maxw=740)
    s.text(400, 452, "अंडोत्सर्ग के चिह्न — BBT ०.३–०.५ °C वृद्धि, spinnbarkeit श्लेष्मा, मध्य-चक्र वेदना, LH किट", 14, MUTED, anchor="middle", maxw=740)
    return s


def ks22_shukra_artava():
    s = Svg(800, 470, "शुक्र और आर्तव — two seeds, two roots",
            "Shukra as the last dhatu, saumya, half an anjali with six karmas; artava from rasa, agneya, twelve to fifty, with ritukala of twelve nights.")
    s.header("शुक्र और आर्तव", "च. शा. २/४ · च. वि. ५/७ · सु. सू. १४/६ · सु. शा. ३/६")
    b = P["slate"]; r = P["brown"]
    s.rect(34, 128, 356, 118, fill=b[1], stroke=b[0], sw=2, rx=14)
    s.text(52, 156, "शुक्र — अन्तिम धातु", 19, b[2], bold=True, maxw=320)
    s.text(52, 182, "सौम्य · अर्ध अञ्जलि", 16, INK, maxw=320)
    s.text(52, 206, "कर्म — धैर्य, च्यवन, प्रीति,", 15, INK, maxw=320)
    s.text(52, 226, "देहबल, हर्ष, बीज", 15, INK, maxw=320)
    s.text(52, 242, "मूल — वृषण-शेफ (चरक) · स्तन-वृषण (सुश्रुत)", 13, INK, maxw=320)
    s.rect(410, 128, 356, 118, fill=r[1], stroke=r[0], sw=2, rx=14)
    s.text(428, 156, "आर्तव — रस से, आग्नेय", 19, r[2], bold=True, maxw=320)
    s.text(428, 182, "१२ वर्ष के बाद से ५० तक", 16, INK, maxw=320)
    s.text(428, 206, "शुद्ध — शश-रक्त या लाक्षा-रस वर्ण,", 15, INK, maxw=320)
    s.text(428, 226, "वस्त्र पर दाग न छोड़े", 15, INK, maxw=320)
    s.text(428, 242, "मूल — गर्भाशय + आर्तववाहिनी धमनियाँ", 13, INK, maxw=320)
    s.rect(34, 262, 356, 76, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(52, 290, "ऋतुकाल", 18, P["teal"][2], bold=True)
    s.text(52, 314, "आर्तव दिखने के बाद बारह रात्रि", 15, INK, maxw=320)
    s.text(52, 332, "अदृष्टार्तव ऋतु — कुछ आचार्य", 14, INK, maxw=320)
    s.rect(410, 262, 356, 76, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(428, 290, "दो पाठ", 18, P["purple"][2], bold=True)
    s.text(428, 314, "बाह्यपुष्प — दृश्य रज", 15, INK, maxw=320)
    s.text(428, 332, "अन्तःपुष्प — शुक्र से मिलने वाला बीज", 14, INK, maxw=320)
    s.rect(34, 350, 732, 56, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(54, 374, "क्षय", 17, P["saffron"][2], bold=True, maxw=690)
    s.text(54, 396, "शुक्र — मेढ्र-वृषण वेदना, मैथुन-अशक्ति, चिरात् प्रसेक · आर्तव — समय पर अभाव, अल्पता, योनि-वेदना", 13, INK, maxw=690)
    s.text(400, 434, "आर्तव आग्नेय और शुक्र सौम्य — दोनों से बना गर्भ आग्नि-सोमीय (सु. सू. १४/७)", 15, MUTED, anchor="middle", maxw=740)
    return s



# ---------------------------------------------------------------- क्रियाशरीर 23 मल-विसर्जन
def ks23_excretion_flow():
    s = Svg(800, 470, "मल-विसर्जन — the route from kidney to bladder",
            "Filtration, reabsorption, concentration and storage with the numbers that carry the chapter.")
    s.header("मल-विसर्जन का मार्ग", "१८० लीटर छनता · ९९% लौटता · १–१.५ लीटर निकलता")
    steps = [("१. छानना", "GFR १२५ mL/मिनट · शुद्ध दाब ≈ १० mmHg", "saffron"),
             ("२. पुनःशोषण", "समीपस्थ ६५% · पाश से सांद्रता", "teal"),
             ("३. स्राव और सांद्रण", "ADH, aldosterone · ५० से १२०० mOsm/L", "blue"),
             ("४. बस्ति में सञ्चय", "पहली इच्छा ≈ १५० mL · पूर्णता ३००–४०० mL", "purple"),
             ("५. त्याग", "S2–S4 प्रतिवर्त · pudendal ऐच्छिक नियंत्रण", "green")]
    y = 130
    for name, detail, col in steps:
        c = P[col]
        s.rect(34, y, 732, 52, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(52, y + 22, name, 18, c[2], bold=True, maxw=690)
        s.text(52, y + 43, detail, 15, INK, maxw=690)
        y += 58
    s.text(400, 452, "oliguria < ४०० mL · anuria < १०० mL · polyuria > ३ लीटर · SG १.००३–१.०३० · pH ≈ ६", 15, MUTED, anchor="middle", maxw=740)
    return s


def ks23_mala_three():
    s = Svg(800, 470, "तीन मल — karma, root and measure",
            "पुरीष, मूत्र and स्वेद with the karma सु. सू. १५ gives each, their srotas roots and the anjali measure.")
    s.header("तीन मल", "सु. सू. १५ · च. वि. ५/८ · च. शा. ७/१५")
    rows = [("पुरीष", "उपस्तम्भ · वायु-अग्नि धारण", "पक्वाशय + गुद", "७ अञ्जलि", "saffron"),
            ("मूत्र", "बस्तिपूरण · विक्लेदन", "बस्ति + वङ्क्षण / शेफ", "४ अञ्जलि", "blue"),
            ("स्वेद", "क्लेद · त्वक्सौकुमार्य", "मेद + लोमकूप", "दश अञ्जलि उदक में", "green")]
    y = 132
    for name, karma, root, meas, col in rows:
        c = P[col]
        s.rect(34, y, 110, 96, fill=c[1], stroke=c[0], sw=3, rx=12)
        s.text(89, y + 56, name, 20, c[2], bold=True, anchor="middle")
        s.rect(152, y, 250, 96, fill="#ffffff", stroke=c[0], sw=2, rx=10)
        s.text(166, y + 26, "कर्म", 13, MUTED, bold=True)
        s.text(166, y + 48, karma, 14, INK, maxw=222)
        s.rect(410, y, 220, 96, fill="#ffffff", stroke=c[0], sw=2, rx=10)
        s.text(424, y + 26, "स्रोतस् मूल", 13, MUTED, bold=True)
        s.text(424, y + 48, root, 14, INK, maxw=192)
        s.rect(638, y, 128, 96, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(652, y + 26, "प्रमाण", 13, c[2], bold=True)
        s.text(652, y + 48, meas, 13, INK, maxw=100)
        y += 104
    s.text(400, 448, "मल केवल मल नहीं — सामान्य मात्रा में वह शरीर को सँभालता है; वृद्धि और क्षय दोनों रोग देते हैं", 15, MUTED, anchor="middle", maxw=740)
    return s



# --------------------------------------------------------------------- क्रिया 24
def ks24_vision_optics():
    s = Svg(800, 480, "दृष्टि का प्रकाशिक तन्त्र",
            "The refractive surfaces with their powers, the near triad, and the age change that gives presbyopia.")
    s.header("दृष्टि का प्रकाशिक तन्त्र", "कुल ५९–६० D · स्वच्छमण्डल ४०–४३ D स्थिर · lens १५–२० D परिवर्ती")
    NEU = ("#8a8578", "#f3f1ea", "#5a564c")
    stages = [("प्रकाश", "किरणें भीतर", "neutral"),
              ("स्वच्छमण्डल", "४०–४३ D · स्थिर", "saffron"),
              ("परितारिका", "प्रकाश का नियंत्रण", "blue"),
              ("lens", "१५–२० D · परिवर्ती", "saffron"),
              ("दृष्टिपटल", "प्रतिबिम्ब बनता है", "purple")]
    for i, (name, sub, col) in enumerate(stages):
        c = P[col] if col in P else NEU; x = 34 + i * 150
        s.rect(x, 132, 132, 92, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(x + 66, 168, name, 17, c[2], bold=True, anchor="middle")
        s.text(x + 66, 194, sub, 12, INK, anchor="middle", maxw=120)
        if i < 4:
            s.arrow_right(x + 132, x + 148, 178, LINE, 2)
    s.text(40, 258, "निकट दृष्टि का त्रिक — तीनों एक साथ, तीसरी तन्त्रिका से", 15, MUTED, bold=True)
    triad = [("समायोजन", ["पक्ष्माभि संकुचन", "निलम्बन शिथिल → lens उत्तल"], "saffron"),
             ("परितारिका संकुचन", "प्रकाश कम कर के प्रतिबिम्ब की गहराई बढ़ाता है", "blue"),
             ("अभिसरण", "दोनों नेत्र भीतर की ओर, एक बिन्दु पर", "teal")]
    for i, (name, body, col) in enumerate(triad):
        c = P[col]; x = 34 + i * 250
        s.rect(x, 272, 232, 74, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(x + 14, 296, name, 15, c[2], bold=True)
        if isinstance(body, list):
            for k, ln in enumerate(body):
                s.text(x + 14, 318 + k * 19, ln, 12, INK, maxw=204)
        else:
            s.text(x + 14, 322, body, 12, INK, maxw=204)
    s.text(400, 386, "४० वर्ष के बाद lens की लोच घटती है — समीप बिन्दु दूर होता जाता है, यही presbyopia है", 14, MUTED, anchor="middle", maxw=740)
    s.text(400, 420, "स्वच्छमण्डल शक्ति नहीं बदल सकता; समायोजन केवल lens का काम है", 14, MUTED, anchor="middle", maxw=740)
    return s


def ks24_hearing_path():
    s = Svg(800, 516, "श्रवण का मार्ग",
            "Sound from the pinna to the organ of Corti with the middle-ear pressure gain, the place principle on the basilar membrane, and the two bedside tests.")
    s.header("श्रवण का मार्ग", "२०–२०,००० Hz · मध्य कान का दाब-लाभ ≈ २० गुना")
    chain = [("ध्वनि तरंग", "२०–२०,००० Hz", "slate"),
             ("कर्णपटह", "बड़ा क्षेत्रफल", "saffron"),
             ("अस्थियाँ", "malleus · incus · stapes", "purple"),
             ("अण्डाकार खिड़की", "छोटा क्षेत्रफल → दाब बढ़ता है", "teal"),
             ("कर्णावर्त · Corti-अंग", "K+ endolymph से भीतर", "brown")]
    y = 132
    for i, (name, sub, col) in enumerate(chain):
        c = P[col]
        s.rect(34, y, 300, 54, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(48, y + 24, name, 15, c[2], bold=True)
        s.text(48, y + 44, sub, 12, INK, maxw=272)
        if i < 4:
            s.arrow_down(184, y + 54, y + 66, LINE, 2)
        y += 66
    s.text(356, 152, "तानवाला सिद्धान्त — कम्पन कहाँ अधिक", 15, MUTED, bold=True)
    s.rect(360, 166, 406, 34, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=8)
    s.text(372, 189, "आधार — संकरा व कठोर · ऊँचे स्वर (उच्च आवृत्ति)", 12, INK, maxw=384)
    s.rect(360, 210, 406, 70, fill=P["slate"][1], stroke=P["slate"][0], sw=2, rx=8)
    s.text(372, 236, "शिखर — चौड़ा व लचीला", 13, P["slate"][2], bold=True)
    s.text(372, 260, "नीचे स्वर (कम आवृत्ति)", 12, INK)
    tests = [("चालक बाधा", "रिन्ने ऋणात्मक · वेबर बाधित कान की ओर", "saffron"),
             ("संवेदी-तन्त्रिका बाधा", "रिन्ने धनात्मक · वेबर स्वस्थ कान की ओर", "brown")]
    for i, (name, body, col) in enumerate(tests):
        c = P[col]; yy = 322 + i * 62
        s.rect(356, yy, 410, 54, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(370, yy + 22, name, 14, c[2], bold=True)
        s.text(370, yy + 42, body, 12, INK, maxw=382)
    s.text(400, 478, "मध्य कान वायु से तरल में जाते ध्वनि का लगभग ९९% परावर्तन रोकता है — क्षेत्रफल और liver मिलकर", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks24_sleep_architecture():
    s = Svg(800, 470, "रात की निद्रा की बनावट",
            "A night of sleep as a step trace through the stages, the ninety-minute cycles with N3 early and REM toward morning, and the two processes that drive it.")
    s.header("रात की निद्रा की बनावट", "९० मिनट के ४–६ चक्र · N3 पहले भाग में, REM प्रातः की ओर")
    # Stage labels carry no colour: the graph holds the structure, and five hues on a five-item
    # list would imply each stage owns a colour that means something somewhere else.
    rows = [("जागना", 150), ("N1", 190), ("N2", 230), ("N3", 270), ("REM", 310)]
    for name, yy in rows:
        s.line(96, yy, 748, yy, LINE, 1)
        s.text(34, yy + 5, name, 13, INK, bold=True)
    steps = [(96, 150), (130, 190), (170, 230), (215, 270), (275, 230), (305, 310), (345, 230),
             (390, 270), (450, 230), (480, 310), (525, 230), (585, 310), (640, 190), (720, 150)]
    d = "M%d,%d" % steps[0]
    prev = steps[0]
    for x, yy in steps[1:]:
        d += " L%d,%d L%d,%d" % (x, prev[1], x, yy)
        prev = (x, yy)
    d += " L748,%d" % prev[1]
    s.path(d, fill="none", stroke=P["slate"][0], sw=3)
    for hx, lab in [(96, "०"), (250, "२"), (400, "४"), (555, "६"), (720, "८")]:
        s.text(hx, 330, lab, 12, MUTED, anchor="middle")
    s.text(742, 330, "घंटे", 12, MUTED, anchor="start")
    s.text(400, 348, "एक रात — पहला भाग गहरा (N3), अन्त की ओर REM लम्बा होता जाता है", 13, MUTED, anchor="middle", maxw=720)
    two = [("circadian", "SCN प्रकाश से · रात में pineal melatonin", "slate"),
           ("homeostatic", "जागने पर adenosine बढ़ता · caffeine उसका अवरोधक", "saffron")]
    for i, (name, body, col) in enumerate(two):
        c = P[col]; x = 34 + i * 380
        s.rect(x, 362, 356, 58, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(x + 14, 384, name, 14, c[2], bold=True)
        s.text(x + 14, 404, body, 12, INK, maxw=328)
    s.text(400, 444, "orexin का नाश → narcolepsy · REM में कंकाल-पेशी शिथिलता और स्वप्न", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks25_vata_sites():
    s = Svg(800, 430, "वात के स्थान",
            "The six seats of वात at Ashtanga Hridaya Sutra 12/1, with पक्वाशय as the prime seat and the reason it matters clinically.")
    s.header("वात के स्थान", "अ. हृ. सू. १२/१ · छह स्थान, इनमें प्रधान पक्वाशय")
    prime = P["saffron"]
    s.rect(34, 132, 220, 108, fill=prime[1], stroke=prime[0], sw=3, rx=12)
    s.text(144, 166, "पक्वाशय", 20, prime[2], bold=True, anchor="middle")
    s.text(144, 190, "प्रधान स्थान", 13, prime[2], anchor="middle")
    s.text(144, 216, "पक्वाधान", 13, INK, anchor="middle")
    rest = [("कटि", "", "blue"), ("सक्थि", "", "teal"), ("श्रोत्र", "कर्ण", "purple"),
            ("अस्थि", "", "green"), ("स्पर्शनेन्द्रिय", "त्वक्", "red")]
    for i, (name, en, col) in enumerate(rest):
        c = P[col]; x = 272 + (i % 3) * 172; y = 132 + (i // 3) * 62
        s.rect(x, y, 160, 52, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(x + 80, y + 24, name, 15, c[2], bold=True, anchor="middle")
        s.text(x + 80, y + 42, en, 11, MUTED, anchor="middle")
    s.text(40, 268, "इसीलिए बस्ति प्रधान चिकित्सा है", 15, MUTED, bold=True)
    s.rect(34, 280, 732, 66, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=10)
    s.text(48, 304, "बस्ति पक्वाशय में दिया जाता है — दोष का प्रधान स्थान ही उसकी चिकित्सा का द्वार बनता है", 14, INK, maxw=704)
    s.text(48, 330, "सामान्य क्षेत्र — नाभि के नीचे (अ. हृ. सू. १/७)", 13, MUTED)
    s.text(400, 384, "वात अपने स्थान से ही चलता है — स्थान जाने बिना कर्म समझ में नहीं आता", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks25_vata_gunas():
    s = Svg(800, 508, "वात के गुण",
            "Six gunas in Ashtanga Hridaya and the seventh, vishada, that Charaka adds, each with its normal work and its effect in excess.")
    s.header("वात के गुण", "अष्टाङ्गहृदय में छह (अ. हृ. सू. १/११) · चरक में सातवाँ विशद (च. सू. १/५९)")
    rows = [("रूक्ष", "", "आर्द्रता सोखता है, मल को कड़ा करता है", "रूक्ष त्वचा, मलावरोध"),
            ("लघु", "", "हल्कापन और स्फूर्ति", "कृशता, अनिद्रा"),
            ("शीत", "", "ऊष्मा का संतुलन", "कम्प, उष्णता की इच्छा"),
            ("खर", "", "—", "फटी त्वचा, रूखा स्वर"),
            ("सूक्ष्म", "", "सूक्ष्मतम स्रोतसों में प्रवेश", "शीघ्र सर्वत्र फैलना"),
            ("चल", "", "समस्त गति", "कम्प, भ्रम, अस्थिरता")]
    s.text(40, 124, "गुण", 12, MUTED, bold=True)
    s.text(156, 124, "सामान्य कार्य", 12, MUTED, bold=True)
    s.text(560, 124, "अधिक होने पर", 12, MUTED, bold=True)
    y = 134
    for name, en, work, excess in rows:
        s.rect(34, y, 108, 40, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=8)
        s.text(88, y + 18, name, 15, P["blue"][2], bold=True, anchor="middle")
        s.text(88, y + 34, en, 10, MUTED, anchor="middle")
        s.text(156, y + 25, work, 13, INK, maxw=380)
        s.text(560, y + 25, excess, 13, P["red"][2], maxw=210)
        y += 46
    s.rect(34, y + 6, 732, 44, fill=P["green"][1], stroke=P["green"][0], sw=2, rx=8)
    s.text(48, y + 34, "विशद — अचिक्कण · चरक का सातवाँ गुण; अधिक होने पर सूखापन और चटकन", 13, INK, maxw=704)
    s.text(400, 492, "गुण ही लक्षण का कारण हैं — वृद्धि में हर चिह्न किसी गुण से निकलता है", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks25_vata_five_types():
    s = Svg(800, 500, "वात के पाँच भेद",
            "The five divisions of vata with seat, direction of movement and work, as Ashtanga Hridaya Sutra 12/4 to 12/9 gives them.")
    s.header("वात के पाँच भेद", "अ. हृ. सू. १२/४–९ · एक वायु, स्थान और कर्म से पाँच नाम")
    rows = [("प्राण", "मूर्धा", "उरस्, कण्ठ", "भीतर", "बुद्धि-हृदय-इन्द्रिय-चित्त धारण; ष्ठीवन, क्षवथु, उद्गार, निःश्वास, अन्नप्रवेश", "blue"),
            ("उदान", "उरस्", "नासा, नाभि, गल", "ऊपर", "वाक्प्रवृत्ति, प्रयत्न, ऊर्जा, बल, वर्ण, स्मृति", "teal"),
            ("व्यान", "हृदय", "सम्पूर्ण देह", "बाहर", "गति, अपक्षेपण, उत्क्षेप, निमेष-उन्मेष — प्रायः सब क्रियाएँ", "purple"),
            ("समान", "अग्नि के समीप", "कोष्ठ", "मध्य", "अन्न ग्रहण, पचन, विवेचन, मुञ्चन", "green"),
            ("अपान", "अपान प्रदेश", "श्रोणि, वस्ति, मेढ्र, ऊरु", "नीचे", "शुक्र, आर्तव, शकृत्, मूत्र, गर्भ का निष्क्रमण", "red")]
    y = 128
    for name, seat, moves, direction, karma, col in rows:
        c = P[col]
        s.rect(34, y, 96, 62, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(82, y + 30, name, 16, c[2], bold=True, anchor="middle")
        s.text(82, y + 50, direction, 11, MUTED, anchor="middle")
        s.text(142, y + 22, "स्थान: " + seat, 12, INK, maxw=230)
        s.text(142, y + 44, "गति: " + moves, 12, MUTED, maxw=230)
        s.rect(384, y, 382, 62, fill="#ffffff", stroke=c[0], sw=2, rx=8)
        s.text(396, y + 36, karma, 12, INK, maxw=358)
        y += 68
    s.text(400, 484, "दिशा ही पहचान है — भीतर, ऊपर, बाहर, मध्य, नीचे", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks26_kapha_sites():
    s = Svg(800, 470, "कफ के स्थान",
            "The ten seats of kapha at Ashtanga Hridaya Sutra 12/3 with उरस् as the prime seat, and the zone above the heart.")
    s.header("कफ के स्थान", "अ. हृ. सू. १२/३ · दस स्थान, इनमें प्रधान उरस् (सुतरामुरः)")
    prime = P["green"]
    s.rect(34, 132, 200, 108, fill=prime[1], stroke=prime[0], sw=3, rx=12)
    s.text(134, 164, "उरस्", 20, prime[2], bold=True, anchor="middle")
    s.text(134, 188, "प्रधान स्थान", 13, prime[2], anchor="middle")
    s.text(134, 212, "सुतरामुरः", 13, INK, anchor="middle")
    rest = ["कण्ठ", "शिर", "क्लोम", "पर्व", "आमाशय", "रस", "मेद", "घ्राण", "जिह्वा"]
    for i, name in enumerate(rest):
        x = 252 + (i % 3) * 182; y = 132 + (i // 3) * 40
        s.rect(x, y, 172, 32, fill="#ffffff", stroke=P["green"][0], sw=1.5, rx=8)
        s.text(x + 86, y + 21, name, 13, INK, anchor="middle")
    s.rect(34, 260, 732, 62, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=10)
    s.text(48, 284, "क्षेत्र — हृदय के ऊपर (अ. हृ. सू. १/८)", 14, INK, maxw=704)
    s.text(48, 308, "क्षेत्र और प्रधान स्थान अलग प्रश्न हैं — क्षेत्र 'हृदय के ऊपर', प्रधान स्थान 'उरस्'", 13, MUTED)
    s.text(400, 372, "क्लोम की पहचान पर मतभेद है — उसे अनिश्चित ही कहा जाना चाहिए", 13, MUTED, anchor="middle", maxw=740)
    s.text(400, 410, "कफ शरीर में व्याप्त है, किन्तु आश्रय ऊपर के भाग में लेता है", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks26_kapha_gunas():
    s = Svg(800, 470, "कफ के गुण",
            "Vagbhata's seven gunas and Charaka's seven, with the four they share and the three each holds alone.")
    s.header("कफ के गुण", "वाग्भट सात (अ. हृ. सू. १/११) · चरक सात (च. सू. १/५९–६१)")
    s.rect(34, 130, 340, 44, fill=P["green"][1], stroke=P["green"][0], sw=2, rx=8)
    s.text(204, 158, "अष्टाङ्गहृदय — सात", 15, P["green"][2], bold=True, anchor="middle")
    s.rect(410, 130, 356, 44, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=8)
    s.text(588, 158, "चरक — सात", 15, P["blue"][2], bold=True, anchor="middle")
    left = ["स्निग्ध", "शीत", "गुरु", "मन्द", "श्लक्ष्ण", "मृत्स्न", "स्थिर"]
    right = ["गुरु", "शीत", "मृदु", "स्निग्ध", "मधुर", "स्थिर", "पिच्छिल"]
    shared = {"गुरु", "शीत", "स्निग्ध", "स्थिर"}
    for i in range(7):
        y = 186 + i * 34
        for x, name, col in [(34, left[i], "green"), (410, right[i], "blue")]:
            c = P[col]
            fill = c[1] if name in shared else "#ffffff"
            s.rect(x, y, 160, 28, fill=fill, stroke=c[0], sw=1.5, rx=6)
            s.text(x + 80, y + 19, name, 13, INK, anchor="middle")
    s.text(204, 452, "साझा — गुरु, शीत, स्निग्ध, स्थिर (भरे हुए)", 12, MUTED, anchor="middle")
    s.text(588, 452, "मृदु, मधुर, पिच्छिल केवल चरक में", 12, MUTED, anchor="middle")
    return s


def ks26_kapha_five_types():
    s = Svg(800, 460, "कफ के पाँच भेद",
            "The five divisions of kapha with seat and work, following Ashtanga Hridaya Sutra 12/16 to 12/18.")
    s.header("कफ के पाँच भेद", "अ. हृ. सू. १२/१६–१८ · नाम ही कर्म है")
    rows = [("अवलम्बक", "उरस्", "त्रिक और हृदय का अवलम्बन; अम्बुकर्म", "green"),
            ("क्लेदक", "आमाशय", "अन्न-सङ्घात का क्लेदन — भोजन को भिगोना", "saffron"),
            ("बोधक", "जिह्वा", "रस-बोध — स्वाद की अनुभूति", "blue"),
            ("तर्पक", "शिर", "इन्द्रियों का तर्पण — पोषण", "purple"),
            ("श्लेषक", "सन्धि", "सन्धियों का संश्लेषण — बाँधना और चिकनाहट", "teal")]
    y = 132
    for name, seat, karma, col in rows:
        c = P[col]
        s.rect(34, y, 128, 52, fill=c[1], stroke=c[0], sw=2, rx=10)
        s.text(98, y + 32, name, 15, c[2], bold=True, anchor="middle")
        s.rect(174, y, 110, 52, fill="#ffffff", stroke=c[0], sw=1.5, rx=8)
        s.text(229, y + 32, seat, 13, INK, anchor="middle")
        s.rect(296, y, 470, 52, fill="#ffffff", stroke=c[0], sw=1.5, rx=8)
        s.text(310, y + 32, karma, 13, INK, maxw=444)
        y += 60
    s.text(400, 444, "अ-क्ले-बो-त-श्ले — स्थान भी इसी क्रम में: उरस्, आमाशय, जिह्वा, शिर, सन्धि", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks27_asthi_chain():
    s = Svg(800, 430, "अस्थि का स्थान",
            "Bone as the fifth of the seven dhatus, fed by meda and feeding majja, with danta as its upadhatu and kesha-loma-nakha as its mala.")
    s.header("अस्थि का स्थान", "च. चि. १५/१६ · सप्त-धातु क्रम में पाँचवाँ · उपधातु दन्त, मल केश-लोम-नख")
    chain = ["रस", "रक्त", "मांस", "मेद", "अस्थि", "मज्जा", "शुक्र"]
    cw, gap, y = 96, 12, 132
    for i, name in enumerate(chain):
        x = 34 + i * (cw + gap)
        hero = name == "अस्थि"
        c = P["teal"]
        s.rect(x, y, cw, 56, fill=c[1] if hero else "#ffffff", stroke=c[0] if hero else LINE,
               sw=3 if hero else 1.5, rx=10)
        s.text(x + cw / 2, y + 36, name, 17 if hero else 15,
               c[2] if hero else INK, bold=hero, anchor="middle", maxw=cw - 8)
        if i < 6:
            s.arrow_right(x + cw + 1, x + cw + gap - 1, y + 28, MUTED, 2)
    s.text(34, y + 84, "पोषक — मेद", 13, MUTED)
    s.text(766, y + 84, "पोष्य — मज्जा", 13, MUTED, anchor="end")
    s.text(400, y + 84, "अस्थि दोनों ओर से जुड़ी है — वह बनती भी है और बनाती भी है", 13, MUTED, anchor="middle", maxw=520)
    # two side-products
    s.rect(34, 252, 356, 104, fill=P["teal"][1], stroke=P["teal"][0], sw=2, rx=12)
    s.text(50, 280, "उपधातु — दन्त", 16, P["teal"][2], bold=True, maxw=324)
    s.text(50, 306, "अस्थि के साथ रहने वाला सहायक ऊतक,", 13, INK, maxw=324)
    s.text(50, 328, "मल नहीं — इसलिए उसका वर्ग अलग है", 13, MUTED, maxw=324)
    s.rect(410, 252, 356, 104, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(426, 280, "मल — केश, लोम, नख", 16, P["saffron"][2], bold=True, maxw=324)
    s.text(426, 306, "निर्माण के समय अलग होने वाले भाग;", 13, INK, maxw=324)
    s.text(426, 328, "क्षय में इनका शदन लक्षण बनता है", 13, MUTED, maxw=324)
    s.text(400, 386, "श्रेष्ठ कर्म धारण (अ. हृ. सू. ११/४) — पूरण मज्जा का कर्म है", 13, MUTED, anchor="middle", maxw=740)
    s.text(400, 410, "स्थान पाँचवाँ, पर क्रम में वही कर्म-सङ्ख्या पाँचवीं है", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks27_asthi_vata():
    s = Svg(800, 480, "अस्थि-वात अपवाद",
            "The general ashraya-ashrayi rule, and the one exception: bone and vata move in opposite directions because bone grows from tarpana.")
    s.header("अस्थि-वात अपवाद", "अ. हृ. सू. ११/२६–२७ · आश्रय का नियम और उसका उलटा")
    s.rect(34, 130, 732, 84, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=12)
    s.text(50, 160, "सामान्य नियम — आश्रय और आश्रयी साथ बढ़ते और साथ घटते हैं", 16, P["blue"][2], bold=True, maxw=700)
    s.text(50, 190, "आश्रय ↑ → आश्रयी ↑ · आश्रय ↓ → आश्रयी ↓ (अ. हृ. सू. ११/२६ के बाद का सामान्य तर्क)", 13, INK, maxw=700)
    # two panels
    s.rect(34, 240, 356, 168, fill=P["green"][1], stroke=P["green"][0], sw=2, rx=12)
    s.text(50, 270, "तर्पण — स्निग्ध, गुरु", 16, P["green"][2], bold=True, maxw=324)
    s.text(50, 296, "कफ जैसा उपाय, इसलिए वात का शमन", 13, INK, maxw=324)
    s.rect(50, 312, 150, 38, fill="#ffffff", stroke=P["green"][0], sw=1.5, rx=8)
    s.text(125, 337, "अस्थि ↑", 15, P["green"][2], bold=True, anchor="middle")
    s.rect(218, 312, 150, 38, fill="#ffffff", stroke=P["blue"][0], sw=1.5, rx=8)
    s.text(293, 337, "वात ↓", 15, P["blue"][2], bold=True, anchor="middle")
    s.text(50, 380, "यही वृद्धि की दिशा है", 13, MUTED, maxw=324)
    s.rect(410, 240, 356, 168, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=12)
    s.text(426, 270, "रूक्ष, लघु, खर", 16, P["blue"][2], bold=True, maxw=324)
    s.text(426, 296, "वात जैसा उपाय, इसलिए अस्थि का शोष", 13, INK, maxw=324)
    s.rect(426, 312, 150, 38, fill="#ffffff", stroke=P["blue"][0], sw=1.5, rx=8)
    s.text(501, 337, "अस्थि ↓", 15, P["blue"][2], bold=True, anchor="middle")
    s.rect(594, 312, 150, 38, fill="#ffffff", stroke=P["blue"][0], sw=1.5, rx=8)
    s.text(669, 337, "वात ↑", 15, P["blue"][2], bold=True, anchor="middle")
    s.text(426, 380, "यही क्षय की दिशा है", 13, MUTED, maxw=324)
    s.text(400, 436, "अ. हृ. सू. ११/२७ — प्रायो वृद्धिर्हि तर्पणात् · अस्थिमारुतयोर्नैवं", 13, MUTED, anchor="middle", maxw=740)
    s.text(400, 460, "इसीलिए अस्थि-क्षय वात-वृद्धि के साथ चलता है, वात-क्षय के साथ नहीं", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks27_asthi_vriddhi_kshaya():
    s = Svg(800, 500, "अस्थि — वृद्धि और क्षय",
            "Vriddhi signs from Ashtanga Hridaya Sutra 11/11 and kshaya signs from 11/19, whose second half belongs to majja.")
    s.header("अस्थि — वृद्धि और क्षय", "वृद्धि अ. हृ. सू. ११/११ · क्षय ११/१९ (एक श्लोक में अस्थि और मज्जा)")
    _dir_head(s, 34, 130, 356, 46, True, "वृद्धि — अधिक होने पर", 16, "k27")
    _dir_head(s, 410, 130, 356, 46, False, "क्षय — घटने पर", 16, "k27")

    def row(x, y, w, col, head, body, soft=False):
        c = P[col]
        s.rect(x, y, w, 62, fill=c[1] if soft else "#ffffff", stroke=c[0], sw=1.5, rx=10)
        s.text(x + 14, y + 26, head, 15, c[2], bold=True, maxw=w - 28)
        s.text(x + 14, y + 48, body, 13, INK, maxw=w - 28)

    row(34, 190, 356, "neutral", "अध्यस्थि", "अस्थि पर अस्थि — ढाँचे से अधिक कठोर ऊतक")
    row(34, 260, 356, "neutral", "अधिदन्त", "सङ्ख्या से अधिक दाँत")
    row(410, 190, 356, "neutral", "अस्थितोद", "अस्थि में चुभने-बेधने जैसा दर्द — धारण टूटना")
    row(410, 260, 356, "neutral", "शदन", "दन्त, केश और नख का गिरना-टूटना — मल का शदन")
    s.rect(410, 334, 356, 34, fill=P["purple"][1], stroke=P["purple"][0], sw=1.5, rx=8)
    s.text(588, 356, "उसी श्लोक का दूसरा आधा — मज्जा-क्षय", 14, P["purple"][2], bold=True, anchor="middle", maxw=340)
    row(410, 378, 356, "purple", "सौषिर्य · भ्रम · तिमिर-दर्शन", "अस्थियों की गुहा खाली रह जाना; चक्कर और धुँधला दिखना", soft=True)
    s.rect(34, 334, 356, 78, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(50, 360, "पहचान का आधार", 15, P["saffron"][2], bold=True, maxw=324)
    s.text(50, 382, "अस्थि का कर्म धारण टूटता है,", 13, INK, maxw=324)
    s.text(50, 402, "मज्जा का कर्म पूरण टूटता है", 13, INK, maxw=324)
    s.text(400, 478, "'मज्जनि' पर ध्यान दें — वहीं से श्लोक अस्थि से मज्जा की ओर मुड़ता है", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks28_majja_chain():
    s = Svg(800, 430, "मज्जा का स्थान",
            "Majja as the sixth of the seven dhatus, made by asthi and making shukra, with no principal upadhatu and netra-vit as its mala.")
    s.header("मज्जा का स्थान", "च. चि. १५/१६ · सप्त-धातु क्रम में छठा · उपधातु नहीं, मल नेत्र-विट्")
    chain = ["रस", "रक्त", "मांस", "मेद", "अस्थि", "मज्जा", "शुक्र"]
    cw, gap, y = 96, 12, 132
    for i, name in enumerate(chain):
        x = 34 + i * (cw + gap)
        hero = name == "मज्जा"
        c = P["purple"]
        s.rect(x, y, cw, 56, fill=c[1] if hero else "#ffffff", stroke=c[0] if hero else LINE,
               sw=3 if hero else 1.5, rx=10)
        s.text(x + cw / 2, y + 36, name, 17 if hero else 15,
               c[2] if hero else INK, bold=hero, anchor="middle", maxw=cw - 8)
        if i < 6:
            s.arrow_right(x + cw + 1, x + cw + gap - 1, y + 28, MUTED, 2)
    s.text(34, y + 84, "पोषक — अस्थि", 13, MUTED)
    s.text(766, y + 84, "पोष्य — शुक्र", 13, MUTED, anchor="end")
    s.text(400, y + 84, "मज्जा ढाँचे की गुहा भरती है और उसका सार आगे शुक्र तक पहुँचाती है", 13, MUTED, anchor="middle", maxw=520)
    s.rect(34, 252, 356, 104, fill=P["purple"][1], stroke=P["purple"][0], sw=2, rx=12)
    s.text(50, 280, "उपधातु — कोई प्रधान नहीं", 16, P["purple"][2], bold=True, maxw=324)
    s.text(50, 306, "स्रोत मज्जा को अपना सहायक ऊतक", 13, INK, maxw=324)
    s.text(50, 328, "नहीं देते — यह इस अध्याय का अपवाद है", 13, MUTED, maxw=324)
    s.rect(410, 252, 356, 104, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=12)
    s.text(426, 280, "मल — नेत्र-विट्", 16, P["saffron"][2], bold=True, maxw=324)
    s.text(426, 306, "अक्षि-स्नेह — आँख का तैलीय स्राव,", 13, INK, maxw=324)
    s.text(426, 328, "जो मज्जा के निर्माण में अलग रह जाता है", 13, MUTED, maxw=324)
    s.text(400, 386, "श्रेष्ठ कर्म पूरण (अ. हृ. सू. ११/४) — धारण अस्थि का कर्म है", 13, MUTED, anchor="middle", maxw=740)
    s.text(400, 410, "क्षय में अस्थि की गुहा खाली रह जाती है — वही सौषिर्य है", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks28_majja_puran():
    s = Svg(800, 440, "पूरण — गुहा का भरा और खाली होना",
            "Two panels: a bone whose cavity is filled by majja in the normal state, and the same bone with an empty cavity, which is saushirya in majja kshaya.")
    s.header("पूरण — गुहा का भरा और खाली होना", "अ. हृ. सू. ११/४ (पूरण) · ११/१९ (सौषिर्य, मज्जनि के बाद)")

    def bone(x, y, w, h, filled, col):
        c = P[col]
        s.rect(x, y, w, h, fill="#fffdf8", stroke=c[0], sw=3, rx=26)
        # inner cavity stops short of the caption strip so no text sits on a border
        s.rect(x + 26, y + 16, w - 52, h - 74, fill=c[1] if filled else _hatch_fill(s, "m28", "#9a927e"),
               stroke=c[0], sw=2, rx=14)
        if filled:
            for i in range(10):
                cx = x + 62 + (i % 5) * ((w - 124) / 4)
                cy = y + 48 + (i // 5) * ((h - 132) / 1)
                s.circle(cx, cy, 8, fill=c[0])
            s.text(x + w / 2, y + h - 22, "गुहा भरी — मज्जा का पूरण", 13, c[2], anchor="middle", maxw=w - 40)
        else:
            s.rect(x + w / 2 - 62, y + (h - 58) / 2 - 4, 124, 34, fill="#fffdf8", stroke="none", sw=0, rx=8)
            s.text(x + w / 2, y + (h - 58) / 2 + 22, "गुहा खाली", 18, c[2], bold=True, anchor="middle", maxw=w - 40)
            s.text(x + w / 2, y + h - 22, "सौषिर्य — मज्जा-क्षय", 13, c[2], anchor="middle", maxw=w - 40)

    bone(34, 132, 356, 200, True, "purple")
    bone(410, 132, 356, 200, False, "neutral")
    s.text(212, 356, "प्रकृत — ढाँचा और भराव दोनों ठीक", 14, P["purple"][2], bold=True, anchor="middle", maxw=340)
    _arrow(s, 470, 351, False, P["neutral"][0], 7)
    s.text(600, 356, "क्षय — ढाँचा है, भराव नहीं", 14, P["neutral"][2], bold=True, anchor="middle", maxw=300)
    s.text(400, 398, "क्षय के साथ भ्रम और तिमिर-दर्शन भी गिने गए हैं — तीनों एक ही श्लोक में", 13, MUTED, anchor="middle", maxw=740)
    s.text(400, 422, "पूरण का उलटा शब्द ही क्षय का लक्षण बन जाता है: भरा न रहना", 13, MUTED, anchor="middle", maxw=740)
    return s


def ks28_majja_vriddhi_kshaya():
    s = Svg(800, 480, "मज्जा — वृद्धि और क्षय",
            "Vriddhi signs of majja from Sutra 11/11 and kshaya signs from 11/19 after majjani, with the kapha qualities that explain the heaviness.")
    s.header("मज्जा — वृद्धि और क्षय", "वृद्धि अ. हृ. सू. ११/११ · क्षय ११/१९ (मज्जनि के बाद का आधा)")
    _dir_head(s, 34, 130, 356, 46, True, "वृद्धि — अधिक होने पर", 16, "k28")
    _dir_head(s, 410, 130, 356, 46, False, "क्षय — घटने पर", 16, "k28")

    def row(x, y, w, col, head, body, soft=False):
        c = P[col]
        s.rect(x, y, w, 62, fill=c[1] if soft else "#ffffff", stroke=c[0], sw=1.5, rx=10)
        s.text(x + 14, y + 26, head, 15, c[2], bold=True, maxw=w - 28)
        s.text(x + 14, y + 48, body, 13, INK, maxw=w - 28)

    row(34, 190, 356, "neutral", "नेत्र-गौरव", "आँखों में भारीपन — गुरु गुण का लक्षण")
    row(34, 260, 356, "neutral", "अङ्ग-गौरव", "अङ्गों में भारीपन, स्नेह और बल की वृद्धि")
    row(410, 190, 356, "neutral", "सौषिर्य", "अस्थियों की गुहा खाली — पूरण का अभाव")
    row(410, 260, 356, "neutral", "भ्रम", "चक्कर — मज्जा-क्षय का लक्षण")
    row(410, 330, 356, "neutral", "तिमिर-दर्शन", "धुँधला दिखना — मज्जनि के बाद का तीसरा लक्षण")
    s.rect(34, 330, 356, 100, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(50, 356, "गुण से लक्षण तक", 15, P["saffron"][2], bold=True, maxw=324)
    s.text(50, 380, "मज्जा कफ का आश्रय है, इसलिए", 13, INK, maxw=324)
    s.text(50, 402, "वृद्धि में गुरु-स्निग्ध भारीपन बनकर", 13, INK, maxw=324)
    s.text(50, 422, "दिखता है — याद रखने की कड़ी यही है", 13, MUTED, maxw=324)
    s.text(400, 458, "गौरव वृद्धि में है, क्षय में नहीं — यह अन्तर सबसे अधिक पूछा जाता है", 13, MUTED, anchor="middle", maxw=740)
    return s


def _footnote(s, lines, box_bottom, x=400, size=12, gap=24, maxw=740, first_gap=24):
    """Draw muted footnote lines below the last row of boxes.

    box_bottom is the y of the bottom edge of the lowest box on the figure;
    the first line is placed first_gap below it, so a footnote can never
    collide with a row whose height changes.
    """
    for k, ln in enumerate(lines):
        s.text(x, box_bottom + first_gap + gap * k, ln, size, MUTED, anchor="middle", maxw=maxw)


def _chip(s, x, y, w, h, col, label, size=13, fill="#ffffff"):
    c = P[col]
    s.rect(x, y, w, h, fill=fill, stroke=c[0], sw=1.5, rx=8)
    s.text(x + w / 2, y + h / 2 + size * 0.36, label, size, INK, anchor="middle", maxw=w - 14)


# वृद्धि and क्षय never ride on colour: वृद्धि is solid with an up arrow, क्षय is hatched with a down arrow,
# so direction survives greyscale, a photocopy and red-green colour blindness, and red/green stay free for
# dosha identity.
P.setdefault("neutral", ("#9a927e", "#f3efe4", "#4a463c"))


def _arrow(s, x, y, up, colour=MUTED, r=9):
    if up:
        s.path(f"M{x-r:g},{y+r*0.7:g} L{x:g},{y-r*0.9:g} L{x+r:g},{y+r*0.7:g} Z", fill=colour, stroke=colour, sw=1)
    else:
        s.path(f"M{x-r:g},{y-r*0.7:g} L{x:g},{y+r*0.9:g} L{x+r:g},{y-r*0.7:g} Z", fill=colour, stroke=colour, sw=1)


def _hatch_fill(s, key, colour="#9a927e"):
    pid = f"hatch-{key}"
    if not any(pid in d for d in s.defs):
        s.defs.append(
            f'<pattern id="{pid}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="{colour}" stroke-width="2.5"/></pattern>')
    return f"url(#{pid})"


def _dir_head(s, x, y, w, h, up, label, size=15, key="h"):
    n = P["neutral"]
    fill = n[1] if up else _hatch_fill(s, f"{key}{'u' if up else 'd'}")
    s.rect(x, y, w, h, fill=fill, stroke=n[0], sw=2, rx=8)
    tw = text_width(label, size, bold=True)
    s.rect(x + w / 2 + 12 - tw / 2 - 10, y + 6, tw + 20, h - 12, fill="#fffdf8" if not up else n[1], stroke="none", sw=0, rx=6)
    s.text(x + w / 2 + 12, y + h / 2 + size * 0.36, label, size, n[2], bold=True, anchor="middle", maxw=w - 56)
    _arrow(s, x + 24, y + h / 2, up, n[0], 8)


def ks25_vata_vriddhi_kshaya():
    s = Svg(800, 560, "वात — वृद्धि और क्षय",
            "Ten vriddhi chips in the left column and five kshaya chips in the right, from Ashtanga Hridaya Sutra 11/5-6 and 11/15, with two footnote lines beneath.")
    s.header("वात — वृद्धि और क्षय", "वृद्धि अ. हृ. सू. ११/५–६     क्षय ११/१५")
    s.rect(34, 126, 732, 44, fill=P["blue"][1], stroke=P["blue"][0], sw=2, rx=10)
    s.text(400, 154, "वृद्धि में वात के गुण बढ़ते हैं, क्षय में उसका कर्म घटता है", 14, INK, anchor="middle", maxw=700)
    # vriddhi
    _dir_head(s, 34, 186, 356, 40, True, "वृद्धि — दस लक्षण", 15, "k25")
    up = ["कार्श्य", "कार्ष्ण्य", "उष्णकामत्व", "कम्प", "आनाह", "शकृद्ग्रह",
          "बल-निद्रा-इन्द्रिय भ्रंश", "प्रलाप", "भ्रम", "दीनता"]
    for i, name in enumerate(up):
        x = 34 + (i % 2) * 182
        y = 236 + (i // 2) * 48
        _chip(s, x, y, 174, 40, "neutral", name, 12 if len(name) > 10 else 13)
    # kshaya
    _dir_head(s, 410, 186, 356, 40, False, "क्षय — पाँच लक्षण", 15, "k25")
    down = ["अङ्गसाद", "अल्प भाषित", "अल्प ईहित", "संज्ञामोह", "श्लेष्मवृद्धि-रोग"]
    for i, name in enumerate(down):
        y = 236 + i * 48
        _chip(s, 410, y, 356, 40, "neutral", name, 12 if len(name) > 10 else 13)
    _footnote(s, ["वृद्धि की सूची 'वृद्धस्तु कुरुतेऽनिलः' से आरम्भ होती है — उससे पहले का डेढ़ श्लोक मलों के प्राकृत कर्म का है",
                   "क्षय में वात घटता है और कफ बढ़ता है, इसलिए कफ-वृद्धि के रोग उभरते हैं"], 468)
    return s


def ks26_kapha_vriddhi_kshaya():
    s = Svg(800, 588, "कफ — वृद्धि और क्षय",
            "Ten vriddhi signs at Ashtanga Hridaya Sutra 11/7-8 and four kshaya signs at 11/16, with the guna each sign comes from.")
    s.header("कफ — वृद्धि और क्षय", "वृद्धि अ. हृ. सू. ११/७–८     क्षय ११/१६")
    s.rect(34, 126, 732, 44, fill=P["green"][1], stroke=P["green"][0], sw=2, rx=10)
    s.text(400, 154, "कफ की वृद्धि गुरु और स्निग्ध बनकर दिखती है, क्षय में शून्यता और श्लथता", 14, INK, anchor="middle", maxw=700)
    _dir_head(s, 34, 186, 356, 40, True, "वृद्धि — दस लक्षण", 15, "k26")
    up = ["अग्निमान्द्य", "प्रसेक", "आलस्य", "गौरव", "श्वैत्य", "शैत्य", "श्लथाङ्ग", "श्वास", "कास", "अतिनिद्रा"]
    for i, name in enumerate(up):
        x = 34 + (i % 2) * 182
        y = 236 + (i // 2) * 48
        _chip(s, x, y, 174, 40, "neutral", name, 13)
    _dir_head(s, 410, 186, 356, 40, False, "क्षय — चार लक्षण", 15, "k26")
    down = ["भ्रम", "श्लेष्माशय-शून्यत्व", "हृद्द्रव", "श्लथसंधिता"]
    for i, name in enumerate(down):
        y = 236 + i * 48
        _chip(s, 410, y, 356, 40, "neutral", name, 12 if len(name) > 10 else 13, fill=P["neutral"][1])
    s.rect(410, 440, 356, 92, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(426, 466, "गुण से लक्षण तक", 14, P["saffron"][2], bold=True, maxw=324)
    s.text(426, 490, "गुरु से गौरव, स्निग्ध-मृत्स्न से प्रसेक,", 12, INK, maxw=324)
    s.text(426, 510, "स्थिर से अतिनिद्रा और आलस्य", 12, INK, maxw=324)
    _footnote(s, ["वृद्धि और क्षय दोनों में", "लक्षण उसी सात गुण से निकलते हैं"], 468, x=212, maxw=330)
    _footnote(s, ["क्षय में गौरव नहीं आता — वह वृद्धि का लक्षण है"], 528)
    return s


def ks17_blood_groups():
    s = Svg(800, 520, "रक्त समूह",
            "ABO compatibility grid: which donor group can be given to which recipient, with the Rh rule beneath.")
    s.header("रक्त समूह", "ABO तन्त्र — दाता का रक्त ग्राही को कब दिया जा सकता है")
    groups = ["O", "A", "B", "AB"]
    cw, ch, x0, y0 = 110, 56, 250, 172
    s.text(x0 - 96 - 14, y0 + 2 * ch, "ग्राही", 13, MUTED, anchor="end")
    s.text(x0 + 2 * cw, y0 - 52, "दाता", 13, MUTED, anchor="middle")
    for j, g in enumerate(groups):
        s.text(x0 + j * cw + cw / 2, y0 - 22, g, 15, INK, bold=True, anchor="middle")
    ok = {("O", "O"), ("O", "A"), ("O", "B"), ("O", "AB"),
          ("A", "A"), ("A", "AB"), ("B", "B"), ("B", "AB"), ("AB", "AB")}
    for i, rec in enumerate(groups):
        y = y0 + i * ch
        s.rect(x0 - 96, y, 88, ch - 8, fill=P["blue"][1], stroke=P["blue"][0], sw=1.5, rx=8)
        s.text(x0 - 52, y + 32, rec, 15, P["blue"][2], bold=True, anchor="middle")
        for j, don in enumerate(groups):
            x = x0 + j * cw
            yes = (don, rec) in ok
            col = P["teal"] if yes else P["slate"]
            s.rect(x, y, cw - 8, ch - 8, fill=col[1] if yes else "#ffffff", stroke=col[0], sw=1.5, rx=8)
            cx, cy = x + (cw - 8) / 2, y + (ch - 8) / 2
            if yes:
                s.circle(cx, cy, 11, fill=col[0])
            else:
                s.line(cx - 10, cy - 10, cx + 10, cy + 10, col[0], 4)
                s.line(cx + 10, cy - 10, cx - 10, cy + 10, col[0], 4)
    s.circle(70, 176, 10, fill=P["teal"][0])
    s.text(90, 181, "दे सकते हैं", 13, INK)
    s.line(62, 208, 78, 224, P["slate"][0], 4)
    s.line(78, 208, 62, 224, P["slate"][0], 4)
    s.text(90, 221, "नहीं दे सकते", 13, INK)
    s.rect(34, 412, 732, 60, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(50, 436, "Rh का नियम: Rh- रक्त Rh+ को दिया जा सकता है; Rh+ रक्त Rh- को नहीं", 13, INK, maxw=700)
    s.text(50, 458, "सर्वदाता O- और सर्वग्राही AB+ — पर व्यवहार में समूह-विशेष रक्त ही दिया जाता है", 13, MUTED, maxw=700)
    s.text(400, 498, "नियम याद रखें: ग्राही के serum में जो प्रतिजनों के विरुद्ध प्रतिपिण्ड हैं, वे दाता के रक्त से न मिलें", 12, MUTED, anchor="middle", maxw=740)
    return s


def ks18_immunity_boxes():
    s = Svg(800, 540, "रक्षा का वर्गीकरण",
            "Four boxes: innate immunity, and acquired immunity split into active natural, active artificial and passive.")
    s.header("रक्षा का वर्गीकरण", "जन्मजात और अर्जित — दो पक्ष, चार कोष्ठ")
    boxes = [
        (34, 130, "जन्मजात", "saffron",
         "जन्म से उपलब्ध, विशिष्ट नहीं", "त्वक्, श्लेष्मा, अग्नि, सहज बल", "उदा. त्वचा की रुकावट"),
        (410, 130, "अर्जित, सक्रिय, प्राकृतिक", "blue",
         "रोग भोगकर बनी रक्षा", "शरीर स्वयं प्रतिपिण्ड बनाता है", "उदा. एक बार का खसरा"),
        (34, 310, "अर्जित, सक्रिय, कृत्रिम", "purple",
         "टीके से बनी रक्षा", "मृत या निर्बल प्रतिजन दिए जाते हैं", "उदा. टीकाकरण"),
        (410, 310, "अर्जित, निष्क्रिय", "teal",
         "तैयार प्रतिपिण्ड बाहर से", "शरीर स्वयं नहीं बनाता", "उदा. मातृ IgG, प्रतिविष"),
    ]
    for x, y, title, col, l1, l2, l3 in boxes:
        c = P[col]
        s.rect(x, y, 356, 156, fill=c[1], stroke=c[0], sw=2, rx=12)
        s.text(x + 16, y + 30, title, 15, c[2], bold=True, maxw=324)
        s.text(x + 16, y + 58, l1, 12, INK, maxw=324)
        s.text(x + 16, y + 82, l2, 12, INK, maxw=324)
        s.text(x + 16, y + 118, l3, 12, MUTED, maxw=324)
    s.rect(34, 486, 732, 40, fill=P["saffron"][1], stroke=P["saffron"][0], sw=2, rx=10)
    s.text(400, 512, "जन्मजात पहला घेरा है और अर्जित दूसरा; दोनों मिलकर व्याधिक्षमत्व बनाते हैं", 13, INK, anchor="middle", maxw=700)
    return s



def ks23_detrusor_sphincters():
    s = Svg(800, 820, "बस्ति का भराव और त्याग — मूत्राशय-पेशी और दो संकोचनी",
            "Two blocks: storage, with the detrusor relaxed and both sphincters closed; voiding, with the detrusor "
            "contracting, the internal sphincter opening and the external sphincter released. Below, the two lesion patterns.")
    s.header("बस्ति का भराव और त्याग", "मूत्राशय-पेशी और दो संकोचनी · S2–S4, pons और वल्कुट")
    g, b, r = P["saffron"], P["teal"], P["purple"]
    s.rect(40, 126, 720, 42, fill=g[1], stroke=g[0], sw=2, rx=10)
    s.text(58, 155, "भराव — रोक", 26, g[2], bold=True, maxw=680)
    for k, t in enumerate(["मूत्राशय-पेशी शिथिल रहती है — भरने में दाब नहीं बढ़ता",
                           "आन्तरिक संकोचनी बंद — अनैच्छिक, चिकनी पेशी",
                           "बाह्य संकोचनी बंद — ऐच्छिक, रेखित पेशी, pudendal तन्त्रिका",
                           "पहली इच्छा ≈ १५० mL · पूर्ण संवेदना ≈ ३००–४०० mL"]):
        s.text(58, 205 + k * 40, t, 24, INK, maxw=690)
    s.rect(40, 366, 720, 42, fill=b[1], stroke=b[0], sw=2, rx=10)
    s.text(58, 395, "त्याग — खाली करना", 26, b[2], bold=True, maxw=680)
    for k, t in enumerate(["मूत्राशय-पेशी संकुचन — श्रोणि तन्त्रिका, S2–S4",
                           "आन्तरिक संकोचनी खुलती है — स्वतः",
                           "बाह्य संकोचनी ढीली होती है — pudendal अवरोध हटता है",
                           "pons का केंद्र समन्वय करता है · वल्कुट से ऐच्छिक वश"]):
        s.text(58, 445 + k * 40, t, 24, INK, maxw=690)
    s.text(58, 624, "घाव के दो रूप", 22, MUTED, bold=True, maxw=680)
    s.rect(40, 642, 720, 48, fill=r[1], stroke=r[0], sw=2, rx=10)
    s.text(58, 672, "sacral से ऊपर का घाव → स्वचालित प्रतिवर्त बस्ति", 20, r[2], maxw=690)
    s.rect(40, 702, 720, 48, fill=r[1], stroke=r[0], sw=2, rx=10)
    s.text(58, 732, "sacral या अभिवाही क्षति → शिथिल अतिप्रवाह बस्ति", 20, r[2], maxw=690)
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
    "ks-15-atma-nature": ks15_atma_nature,
    "ks-15-atma-karana": ks15_atma_karana,
    "ks-15-atma-linga": ks15_atma_linga,
    "ks-16-nidra-mechanism": ks16_nidra_mechanism,
    "ks-16-nidra-types": ks16_nidra_types,
    "ks-16-swapna-types": ks16_swapna_types,
    "ks-17-erythropoiesis": ks17_erythropoiesis,
    "ks-17-haemostasis": ks17_haemostasis,
    "ks-17-rakta-dhatu": ks17_rakta_dhatu,
    "ks-18-vyadhikshamatva": ks18_vyadhikshamatva,
    "ks-18-trividha-bala": ks18_trividha_bala,
    "ks-18-oja": ks18_oja,
    "ks-19-conduction": ks19_conduction,
    "ks-19-cardiac-cycle": ks19_cardiac_cycle,
    "ks-19-hridaya-rasa": ks19_hridaya_rasa,
    "ks-20-sarcomere": ks20_sarcomere,
    "ks-20-crossbridge": ks20_crossbridge,
    "ks-20-mamsa-dhatu": ks20_mamsa_dhatu,
    "ks-21-fat-storage": ks21_fat_storage,
    "ks-21-sthaulya": ks21_sthaulya,
    "ks-21-meda-dhatu": ks21_meda_dhatu,
    "ks-22-hpo-axis": ks22_hpo_axis,
    "ks-22-ovarian-cycle": ks22_ovarian_cycle,
    "ks-22-shukra-artava": ks22_shukra_artava,
    "ks-23-excretion-flow": ks23_excretion_flow,
    "ks-23-mala-three": ks23_mala_three,
    "ks-23-detrusor-sphincters": ks23_detrusor_sphincters,
    "ks-24-vision-optics": ks24_vision_optics,
    "ks-24-hearing-path": ks24_hearing_path,
    "ks-24-sleep-architecture": ks24_sleep_architecture,
    "ks-25-vata-sites": ks25_vata_sites,
    "ks-25-vata-gunas": ks25_vata_gunas,
    "ks-25-vata-five-types": ks25_vata_five_types,
    "ks-26-kapha-sites": ks26_kapha_sites,
    "ks-26-kapha-gunas": ks26_kapha_gunas,
    "ks-26-kapha-five-types": ks26_kapha_five_types,
    "ks-27-asthi-chain": ks27_asthi_chain,
    "ks-27-asthi-vata-exception": ks27_asthi_vata,
    "ks-27-asthi-vriddhi-kshaya": ks27_asthi_vriddhi_kshaya,
    "ks-28-majja-chain": ks28_majja_chain,
    "ks-28-majja-puran": ks28_majja_puran,
    "ks-28-majja-vriddhi-kshaya": ks28_majja_vriddhi_kshaya,
    "ks-25-vata-vriddhi-kshaya": ks25_vata_vriddhi_kshaya,
    "ks-26-kapha-vriddhi-kshaya": ks26_kapha_vriddhi_kshaya,
    "ks-17-blood-groups": ks17_blood_groups,
    "ks-18-immunity-boxes": ks18_immunity_boxes,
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
    "rs-11-ashaya-seven": rs11_ashaya_seven,
    "rs-12-sira-700": rs12_sira_700,
    "rs-13-dhamani-24": rs13_dhamani_24,
    "rs-14-srotas-13": rs14_srotas_13,
    "rs-15-kala-seven": rs15_kala_seven,
    "rs-16-panchapanchaka": rs16_panchapanchaka,
    "rs-17-twacha-seven": rs17_twacha_seven,
    "rs-18-marma-107": rs18_marma_107,
}


def main(only=None):
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in FIGS.items():
        if only and name not in only:
            continue
        fig = fn()
        (OUT / f"{name}.svg").write_text(fig.render(), encoding="utf-8")
        png = resvg_py.svg_to_bytes(svg_string=fig.render(for_raster=True), zoom=2, font_dirs=[str(Path.home() / ".fonts")])
        (OUT / f"{name}.png").write_bytes(bytes(png))
        print("wrote", name)
    for w in WARN:
        print("WARN", w)


if __name__ == "__main__":
    main(sys.argv[1:])
