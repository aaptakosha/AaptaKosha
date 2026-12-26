#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draws one original schematic per SA2 chapter from a small spec in the part file.

Layouts: flow (numbered vertical stages), bands (labelled bands of chips), rows (two-column list).
SVG and its 2x PNG twin land in apps/web/public/notes/img/, the house pipeline's Chrome raster.
"""
import json
import subprocess
import tempfile
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys_path = ROOT / "packages/content/scripts/note-images"
import sys

sys.path.insert(0, str(sys_path))
from svglib import DOSHA, INK, LINE, MUTED, P, Svg, text_width, WARN  # noqa: E402

OUT = ROOT / "apps/web/public/notes/img"
W = 800


def wrap(s, size, maxw, bold=False):
    words, out, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_width(trial, size, bold) <= maxw or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def colour_for(name, i):
    low = name.lower()
    for k, v in DOSHA.items():
        if k in name:
            return v
    return ["saffron", "teal", "purple", "green", "blue", "red"][i % 6]


def fig_flow(spec):
    steps = spec["steps"]
    row = 96
    top = 128
    s = Svg(W, top + row * len(steps) + 16, spec["title"], spec.get("desc", ""))
    s.header(spec["title"], spec.get("sub"))
    for i, st in enumerate(steps):
        col = colour_for(st["name"], i)
        c = P[col]
        y = top + i * row
        cx = 78
        if i < len(steps) - 1:
            s.line(cx, y + 30, cx, y + row + 4, LINE, 6)
        s.circle(cx, y + 30, 27, fill=c[0])
        s.text(cx, y + 40, "१२३४५६७८९०"[i % 10], 26, "#fff", bold=True, anchor="middle")
        s.rect(122, y, 638, row - 14, fill=c[1], stroke=c[0], sw=2, rx=14)
        s.text(142, y + 34, st["name"], 27, c[2], bold=True, maxw=300)
        if st.get("en"):
            s.text(142, y + 62, st["en"], 20, INK, maxw=600)
        if st.get("note"):
            s.text(744, y + 30, st["note"], 18, c[2], anchor="end", maxw=260)
    return s


def fig_bands(spec):
    bands = spec["bands"]
    s = Svg(W, 1000, spec["title"], spec.get("desc", ""))
    s.header(spec["title"], spec.get("sub"))
    y = 128
    for bi, bd in enumerate(bands):
        col = colour_for(bd["title"], bi) if bd.get("col") is None else bd["col"]
        c = P[col]
        items = bd.get("items", [])
        cols = bd.get("cols", 3)
        rows = max(1, (len(items) + cols - 1) // cols)
        h = 62 + rows * 92
        s.rect(30, y, 740, h, fill=c[1], stroke=c[0], sw=2, rx=16)
        s.text(50, y + 38, bd["title"], 25, c[2], bold=True, maxw=560)
        if bd.get("count"):
            s.circle(730, y + 30, 24, fill=c[0])
            s.text(730, y + 39, str(bd["count"]), 22, "#fff", bold=True, anchor="middle")
        gap = 16
        cw = (740 - 48 - (cols - 1) * gap) / cols
        for ii, it in enumerate(items):
            col_i, row_i = ii % cols, ii // cols
            x = 48 + col_i * (cw + gap)
            yy = y + 56 + row_i * 92
            s.rect(x, yy, cw, 84, fill="#fff", stroke=c[0], sw=2, rx=12)
            s.text(x + cw / 2, yy + 34, it.get("big", ""), 24, c[0], bold=True, anchor="middle", maxw=cw - 14)
            s.text(x + cw / 2, yy + 60, it.get("line1", ""), 17, INK, anchor="middle", maxw=cw - 14)
            if it.get("line2"):
                s.text(x + cw / 2, yy + 78, it["line2"], 15, MUTED, anchor="middle", maxw=cw - 14)
        y += h + 14
    s.h = y + 10
    return s


def fig_rows(spec):
    rows = spec["rows"]
    s = Svg(W, 1000, spec["title"], spec.get("desc", ""))
    s.header(spec["title"], spec.get("sub"))
    y = 126
    for i, r in enumerate(rows):
        col = r.get("col") or ["teal", "saffron", "purple", "green", "blue", "red"][i % 6]
        c = P[col]
        left = wrap(r["left"], 21, 240, True)
        right = wrap(r["right"], 18, 430)
        h = max(46, 16 + 24 * len(left), 12 + 21 * len(right)) + 10
        s.rect(30, y, 740, h, fill="#fffdf8", stroke=LINE, sw=2, rx=12)
        s.rect(30, y, 8, h, fill=c[0], stroke=c[0], sw=0, rx=4)
        for j, ln in enumerate(left):
            s.text(56, y + 28 + j * 24, ln, 21, c[2], bold=True, maxw=250)
        for j, ln in enumerate(right):
            s.text(320, y + 26 + j * 21, ln, 18, INK, maxw=440)
        y += h + 8
    s.h = y + 8
    return s


def build(spec):
    kind = spec["layout"]
    fn = {"flow": fig_flow, "bands": fig_bands, "rows": fig_rows}[kind]
    fig = fn(spec)
    OUT.mkdir(parents=True, exist_ok=True)
    svg = OUT / f"{spec['name']}.svg"
    svg.write_text(fig.render(), encoding="utf-8")
    png = OUT / f"{spec['name']}.png"
    html = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    html.write(
        '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;'
        'background:transparent}img{display:block}</style></head>'
        f'<body><img src="file://{svg}" width="{fig.w}" height="{fig.total_h}"></body></html>'
    )
    html.close()
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
         "--allow-file-access-from-files", "--force-device-scale-factor=2",
         f"--window-size={fig.w},{fig.total_h}", f"--screenshot={png}", f"file://{html.name}"],
        check=True, capture_output=True, timeout=120,
    )
    Path(html.name).unlink(missing_ok=True)
    for w in WARN:
        print("WARN", w)
    print(f"figure {spec['name']}: {fig.w}x{fig.total_h} svg+png")


if __name__ == "__main__":
    import sys as _s

    for nid in _s.argv[1:]:
        d = HERE / "parts" / nid
        head = d / "00-head.json" if d.is_dir() else HERE / "parts" / f"{nid}.json"
        build(json.loads(head.read_text(encoding="utf-8"))["figure"])
