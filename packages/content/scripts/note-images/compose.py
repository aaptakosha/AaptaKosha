#!/usr/bin/env python3
"""Compose a figure: licensed base art + our leader lines and Devanagari labels.

The base image is placed on the canvas, and every word on the figure is ours (the bases we
use carry no lettering of their own). Rasterised with headless Chrome, as the house rule
requires.

    python3 packages/content/scripts/note-images/compose.py <spec.json> [...]

House rules enforced here, so no author has to remember them:
  - canvas is 1800 x 1400 (9:7) for every figure in the corpus
  - one type scale: title 68, sub 42, label 38, measure 28, small 26
  - an inset's crop must have the panel's aspect ratio, and its upscale must stay <= x1.25
"""
import base64
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from svglib import INK, LINE, MUTED, PAPER, P, text_width  # noqa: E402

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "apps/web/public/notes/img"
FONT = "'Noto Sans Devanagari','DejaVu Sans',sans-serif"

CANVAS = (1800, 1400)          # width is fixed; height is one of HEIGHTS
HEIGHTS = (1400, 2460)        # 2460 = two parts stacked, each filling the width
MARGIN = 80
TYPE = {"title": 68, "sub": 42, "label": 38, "measure": 28, "small": 26}
ALLOWED_SIZES = (38, 26)
GRID = {"title_y": 116, "sub_y": 184, "rule_y": 220, "art_top": 250,
        "art_bottom": 1320, "brand_y": 1368}
MAX_UPSCALE = 1.25


def data_uri(path):
    blob = path.read_bytes()
    if path.suffix.lower() == ".svg":
        # an SVG that carries width/height in points and no viewBox renders at those
        # units in a corner of its box; give it the viewBox it should have had
        txt = blob.decode("utf-8")
        if "viewBox" not in txt.split(">", 1)[0]:
            m = re.search(r'width="([\d.]+)(?:px)?"\s+height="([\d.]+)(?:px)?"', txt)
            if m:
                txt = txt.replace("<svg", f'<svg viewBox="0 0 {m.group(1)} {m.group(2)}"', 1)
                blob = txt.encode("utf-8")
        return "data:image/svg+xml;base64," + base64.b64encode(blob).decode()
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(blob).decode()}"


def _colour(v):
    """A palette name from svglib, or a literal CSS colour."""
    return P[v][0] if isinstance(v, str) and v in P else v


def _label_colours(v):
    """(line, fill, ink) for a label. A palette name, or a literal CSS colour, which is
    needed on dark art where no palette ink is legible."""
    if v in P:
        return P[v]
    return (v, "none", v)


def _shape(sh):
    """One drawing primitive. Keeps per-figure one-off scripts from appearing.

    {"kind": "rect", "x", "y", "w", "h", "rx", "fill", "stroke", "sw", "dash"}
    {"kind": "line", "x1", "y1", "x2", "y2", "stroke", "sw", "dash"}
    {"kind": "path", "d", "fill", "stroke", "sw", "dash"}
    Colours may be palette names (teal, red, ...) or literal CSS values.
    Set "under": true on a shape to draw it beneath the base art.
    """
    kind = sh.get("kind")
    fill = _colour(sh.get("fill", "none"))
    stroke = _colour(sh.get("stroke", "none"))
    sw = sh.get("sw", 1.6)
    dash = f' stroke-dasharray="{sh["dash"]}"' if sh.get("dash") else ""
    clip = f' mask="url(#{sh["clip"]})"' if sh.get("clip") else ""
    common = f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}{clip}'
    if kind == "rect":
        rx = sh.get("rx", 0)
        return (f'<rect x="{sh["x"]}" y="{sh["y"]}" width="{sh["w"]}" height="{sh["h"]}" '
                f'rx="{rx}" {common}/>')
    if kind == "line":
        return (f'<line x1="{sh["x1"]}" y1="{sh["y1"]}" x2="{sh["x2"]}" y2="{sh["y2"]}" '
                f'{common}/>')
    if kind == "path":
        return f'<path d="{sh["d"]}" {common}/>'
    raise ValueError(f"unknown shape kind: {kind}")


def image_size(path):
    """Pixel size of a PNG/JPEG, or None when it cannot be read."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def check_spec(spec, spec_path):
    """Fail loudly on anything that breaks a house rule, naming the value to use."""
    name = spec.get("name", spec_path.name)
    w, h = spec.get("canvas", [0, 0])
    if w != CANVAS[0]:
        raise SystemExit(
            f"{name}: canvas width is {w}; it is always {CANVAS[0]}, because the figures "
            f"are collected into one PDF and the constant width is what makes them read as "
            f"one book. A spec authored on the old 900x700 canvas migrates by doubling "
            f"every coordinate and every size.")
    if h not in HEIGHTS:
        raise SystemExit(
            f"{name}: canvas height is {h}; it is {HEIGHTS[0]}, or {HEIGHTS[1]} for a "
            f"figure that is genuinely two parts stacked and would otherwise shrink both "
            f"by placing them side by side. Nothing else. Width stays {CANVAS[0]} in both "
            f"cases, and the type scale does not change.")
    for lab in spec.get("labels", []):
        size = lab.get("size", TYPE["label"])
        if size not in ALLOWED_SIZES:
            raise SystemExit(
                f"{name}: label {lab.get('t', '?')!r} has size {size}; the type scale is "
                f"label {TYPE['label']} and small {TYPE['small']}. Use one of "
                f"{ALLOWED_SIZES} and drop \"size\" for the default.")
    for ins in spec.get("insets", []):
        iw, ih = ins["w"], ins["h"]
        if ins.get("schematic"):
            for b in ins.get("bands", []):
                if not b.get("t"):
                    raise SystemExit(f"{name}: every schematic band needs a \"t\" (its label).")
            if not ins.get("bands"):
                raise SystemExit(f"{name}: a schematic inset needs a non-empty \"bands\" array.")
            continue
        src = (spec_path.parent / ins["file"]).resolve()
        size = image_size(src)
        if not size:
            print(f"  ! {name}: cannot read {src.name}, inset checks skipped", file=sys.stderr)
            continue
        pw, ph = size
        crop_ar, panel_ar = pw / ph, iw / ih
        if abs(crop_ar - panel_ar) / panel_ar > 0.01:
            stretch = abs(crop_ar / panel_ar - 1) * 100
            raise SystemExit(
                f"{name}: inset aspect mismatch. crop {src.name} is {pw}x{ph} "
                f"(ratio {crop_ar:.3f}), panel is {iw}x{ih} (ratio {panel_ar:.3f}); "
                f"preserveAspectRatio=\"none\" would stretch the art by {stretch:.1f}%. "
                f"Fix: re-crop to {ph}x{round(ph * panel_ar)} or set the panel to "
                f"{iw}x{round(iw / crop_ar)}.")
        up = iw / pw
        if up > MAX_UPSCALE:
            raise SystemExit(
                f"{name}: inset upscale x{up:.2f} exceeds the x{MAX_UPSCALE} limit. The "
                f"panel is {iw}px wide from a {pw}px crop, so it is soft and the reader is "
                f"shown detail the source cannot resolve. Fix one of: crop a larger region "
                f"(at least {math.ceil(iw / MAX_UPSCALE)}px wide), shrink the panel to "
                f"{math.floor(pw * MAX_UPSCALE)}px, or, when the source cannot resolve the "
                f"bands at all, use \"schematic\": true with a \"bands\" array instead of a "
                f"crop.")


def _inset_schematic(ins, parts, n):
    """A drawn band panel at true proportions, for a source whose art cannot resolve
    the layers it is being asked to show. Bands are drawn from their fractions, so the
    panel is verified by measuring the rectangles, not by looking."""
    ix, iy, iw, ih = ins["x"], ins["y"], ins["w"], ins["h"]
    bands = ins["bands"]
    total = sum(float(b["frac"]) for b in bands) or 1.0
    y = float(iy)
    for i, b in enumerate(bands):
        bh = ih * float(b["frac"]) / total
        fill = _colour(b.get("fill", PAPER))
        parts.append(f'<rect x="{ix}" y="{y:.1f}" width="{iw}" height="{bh:.1f}" '
                     f'fill="{fill}" stroke="{LINE}" stroke-width="1.2"/>')
        col = _label_colours(b["colour"]) if b.get("colour") else (INK, "none", INK)
        tw = text_width(b["t"], TYPE["label"], True)
        m = b.get("m")
        mw = text_width(m, TYPE["measure"], False) if m else 0
        need = max(TYPE["label"], TYPE["measure"]) * 1.5
        if bh >= need:
            size, msize, lx = TYPE["label"], TYPE["measure"], ix + 20
        elif bh >= TYPE["small"] * 1.4:
            size, msize, lx = TYPE["small"], TYPE["small"], ix + 20
        else:
            raise SystemExit(
                f"inset band {b['t']!r} is {bh:.0f}px tall, too thin for even the "
                f"{TYPE['small']}px label. Widen the panel, drop a band, or move the thin "
                f"bands' labels outside the panel with a leader.")
        tw = text_width(b["t"], size, True)
        baseline = y + bh / 2 + size * 0.35
        parts.append(f'<text x="{lx}" y="{baseline:.1f}" font-size="{size}" '
                     f'font-weight="700" fill="{col[2]}">{b["t"]}</text>')
        if m:
            parts.append(f'<text x="{lx + tw + 10:.1f}" y="{baseline:.1f}" '
                         f'font-size="{msize}" fill="{MUTED}">{m}</text>')
        if b.get("note"):
            parts.append(f'<text x="{ix + iw - 16}" y="{baseline:.1f}" font-size="{msize}" '
                         f'fill="{MUTED}" text-anchor="end">{b["note"]}</text>')
        y += bh


def build(spec, spec_path):
    P.setdefault("brown", ("#7a5636", "#eddfc8", "#5a3d24"))
    w, h = spec["canvas"]
    parts = [f'<rect width="{w}" height="{h}" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>']
    if spec.get("title"):
        c = P["saffron"]
        parts.append(f'<text x="{MARGIN}" y="{GRID["title_y"]}" font-size="{TYPE["title"]}" '
                     f'font-weight="700" fill="{c[2]}">{spec["title"]}</text>')
        if spec.get("sub"):
            parts.append(f'<text x="{MARGIN}" y="{GRID["sub_y"]}" font-size="{TYPE["sub"]}" '
                         f'fill="{MUTED}">{spec["sub"]}</text>')
        rule = GRID["rule_y"] if spec.get("sub") else GRID["rule_y"] - 44
        parts.append(f'<line x1="{MARGIN}" y1="{rule}" x2="{w - MARGIN}" y2="{rule}" '
                     f'stroke="{c[0]}" stroke-width="3"/>')
    for m in spec.get("masks", []):
        src = (spec_path.parent / m["file"]).resolve()
        # a mask, not a clipPath: Chrome does not clip to an image, but it does mask with
        # one, using its luminance, so a white body on transparency cuts a rect to the contour
        parts.append(f'<mask id="{m["id"]}" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
                     f'<image href="{data_uri(src)}" x="{m["x"]}" y="{m["y"]}" width="{m["w"]}" '
                     f'height="{m["h"]}" preserveAspectRatio="none"/></mask>')
    for sh in spec.get("shapes", []):
        if sh.get("under"):
            parts.append(_shape(sh))
    for base in spec.get("bases", []):
        src = (spec_path.parent / base["file"]).resolve()
        parts.append(f'<image href="{data_uri(src)}" x="{base["x"]}" y="{base["y"]}" width="{base["w"]}" '
                     f'height="{base["h"]}" preserveAspectRatio="xMidYMid meet"/>')
    for n, ins in enumerate(spec.get("insets", [])):
        ix, iy, iw, ih = ins["x"], ins["y"], ins["w"], ins["h"]
        bx1, by1, bx2, by2 = ins["bracket"]
        for (ax, ay), (px, py) in ins.get("conn", []):
            parts.append(f'<line x1="{ax}" y1="{ay}" x2="{px}" y2="{py}" stroke="{MUTED}" '
                         f'stroke-width="1.5" stroke-dasharray="6 5"/>')
        clip = f"insetclip{n}"
        parts.append(f'<clipPath id="{clip}"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="10"/></clipPath>')
        parts.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="10" fill="{PAPER}" '
                     f'stroke="{LINE}" stroke-width="1.6" stroke-dasharray="6 5"/>')
        if ins.get("schematic"):
            _inset_schematic(ins, parts, n)
        else:
            src = (spec_path.parent / ins["file"]).resolve()
            parts.append(f'<image href="{data_uri(src)}" x="{ix}" y="{iy}" width="{iw}" height="{ih}" '
                         f'preserveAspectRatio="none" clip-path="url(#{clip})"/>')
        parts.append(f'<line x1="{bx1}" y1="{by1}" x2="{bx1}" y2="{by2}" stroke="{INK}" stroke-width="1.8"/>')
        for ty in (by1, by2):
            parts.append(f'<line x1="{bx1 - 9}" y1="{ty}" x2="{bx1 + 9}" y2="{ty}" stroke="{INK}" stroke-width="1.8"/>')
        if ins.get("factor"):
            fx = ix + iw - 14
            parts.append(f'<text x="{fx}" y="{iy + 26}" font-size="{TYPE["small"]}" fill="{MUTED}" text-anchor="end">{ins["factor"]}</text>')
    for sh in spec.get("shapes", []):
        if not sh.get("under"):
            parts.append(_shape(sh))
    for lab in spec.get("labels", []):
        col = _label_colours(lab.get("colour", "teal"))
        x, y, anchor = lab["x"], lab["y"], lab.get("anchor", "start")
        size = lab.get("size", TYPE["label"])
        tw = text_width(lab["t"], size, True)
        if anchor == "end" and x - tw < MARGIN / 2:
            anchor = "start"
        if anchor == "start" and x + tw > w - MARGIN / 2:
            anchor = "end"
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="700" fill="{col[2]}" text-anchor="{anchor}">{lab["t"]}</text>')
        if lab.get("m"):
            mw = text_width(lab["m"], TYPE["measure"], False)
            if lab.get("mi"):
                # inline: the measure sits on the far side of the name from the canvas
                # edge the label is anchored to, never underneath the name's last letters
                if anchor == "end":
                    mx, manchor = x - tw - 10, "end"
                elif anchor == "start":
                    mx, manchor = x + tw + 10, "start"
                else:
                    mx, manchor = x + tw / 2 + 10, "start"
                parts.append(f'<text x="{mx:.1f}" y="{y}" font-size="{TYPE["measure"]}" fill="{MUTED}" text-anchor="{manchor}">{lab["m"]}</text>')
            else:
                parts.append(f'<text x="{x}" y="{y + 34}" font-size="{TYPE["measure"]}" fill="{MUTED}" text-anchor="{anchor}">{lab["m"]}</text>')
        if lab.get("to"):
            tx, ty = lab["to"]
            # start the leader at the text edge nearest the target, never at a fixed
            # offset from the anchor: a fixed offset runs the line through the word
            # whenever the target sits on the far side of the label.
            if anchor == "start":
                left, right = x, x + tw
            elif anchor == "end":
                left, right = x - tw, x
            else:
                left, right = x - tw / 2, x + tw / 2
            sx = left - 8 if tx < left else right + 8 if tx > right else x
            parts.append(f'<line x1="{sx}" y1="{y - 8}" x2="{tx}" y2="{ty}" stroke="{col[0]}" stroke-width="1.8"/>')
            if lab.get("dot", True):
                parts.append(f'<circle cx="{tx}" cy="{ty}" r="4.2" fill="{col[0]}"/>')
    parts.append(f'<text x="{w - MARGIN}" y="{GRID["brand_y"]}" font-size="{TYPE["small"]}" fill="#b5ad98" text-anchor="end">AaptaKosha</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}">' + "".join(parts) + "</svg>\n")


def raster(svg_path, png_path, w, h, scale=2):
    html = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    html.write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:transparent}img{display:block}</style></head>'
               f'<body><img src="file://{svg_path}" width="{w}" height="{h}"></body></html>')
    html.close()
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                    "--allow-file-access-from-files", f"--force-device-scale-factor={scale}",
                    f"--window-size={w},{h}", f"--screenshot={png_path}", f"file://{html.name}"],
                   check=True, capture_output=True, timeout=120)
    Path(html.name).unlink(missing_ok=True)


def main(paths):
    OUT.mkdir(parents=True, exist_ok=True)
    for p in paths:
        spec_path = Path(p).resolve()
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        check_spec(spec, spec_path)
        svg = build(spec, spec_path)
        name = spec["name"]
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        raster(OUT / f"{name}.svg", OUT / f"{name}.png", *spec["canvas"])
        print("composed", name)


if __name__ == "__main__":
    main(sys.argv[1:])
