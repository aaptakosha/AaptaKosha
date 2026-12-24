#!/usr/bin/env python3
"""Compose a figure: licensed base art + our leader lines and Devanagari labels.

The base image is placed on the canvas, and every word on the figure is ours (the bases we
use carry no lettering of their own). Rasterised with headless Chrome, as the house rule
requires.

    python3 packages/content/scripts/note-images/compose.py <spec.json> [...]
"""
import base64
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from svglib import INK, LINE, MUTED, PAPER, P, text_width  # noqa: E402

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "apps/web/public/notes/img"
FONT = "'Noto Sans Devanagari','DejaVu Sans',sans-serif"


def data_uri(path):
    blob = path.read_bytes()
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(blob).decode()}"


def build(spec, spec_path):
    P.setdefault("brown", ("#7a5636", "#eddfc8", "#5a3d24"))
    w, h = spec["canvas"]
    parts = [f'<rect width="{w}" height="{h}" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>']
    if spec.get("title"):
        c = P["saffron"]
        parts.append(f'<text x="40" y="58" font-size="34" font-weight="700" fill="{c[2]}">{spec["title"]}</text>')
        if spec.get("sub"):
            parts.append(f'<text x="40" y="92" font-size="21" fill="{MUTED}">{spec["sub"]}</text>')
        rule = 110 if spec.get("sub") else 76
        parts.append(f'<line x1="40" y1="{rule}" x2="{w - 40}" y2="{rule}" stroke="{c[0]}" stroke-width="3"/>')
    for base in spec.get("bases", []):
        src = (spec_path.parent / base["file"]).resolve()
        parts.append(f'<image href="{data_uri(src)}" x="{base["x"]}" y="{base["y"]}" width="{base["w"]}" '
                     f'height="{base["h"]}" preserveAspectRatio="xMidYMid meet"/>')
    for lab in spec.get("labels", []):
        col = P[lab.get("colour", "teal")]
        x, y, anchor = lab["x"], lab["y"], lab.get("anchor", "start")
        size = lab.get("size", 19)
        tw = text_width(lab["t"], size, True)
        if anchor == "end" and x - tw < 8:
            anchor = "start"
        if anchor == "start" and x + tw > w - 8:
            anchor = "end"
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="700" fill="{col[2]}" text-anchor="{anchor}">{lab["t"]}</text>')
        if lab.get("m"):
            mw = text_width(lab["m"], 14, False)
            if lab.get("mi"):
                # measure sits inline after the name, which halves the text mass
                mx = x + tw + 6 if anchor == "start" else x - mw if anchor == "end" else x + tw / 2 + 6
                manchor = "start" if anchor == "start" else "end" if anchor == "end" else "start"
                if anchor == "end":
                    parts.append(f'<text x="{x - mw}" y="{y}" font-size="14" fill="{MUTED}" text-anchor="start">{lab["m"]}</text>')
                else:
                    parts.append(f'<text x="{mx}" y="{y}" font-size="14" fill="{MUTED}" text-anchor="{manchor}">{lab["m"]}</text>')
            else:
                parts.append(f'<text x="{x}" y="{y + 17}" font-size="14" fill="{MUTED}" text-anchor="{anchor}">{lab["m"]}</text>')
        if lab.get("to"):
            tx, ty = lab["to"]
            sx = x + (6 if anchor == "start" else -6 if anchor == "end" else 0)
            parts.append(f'<line x1="{sx}" y1="{y - 6}" x2="{tx}" y2="{ty}" stroke="{col[0]}" stroke-width="1.8"/>')
            parts.append(f'<circle cx="{tx}" cy="{ty}" r="3.2" fill="{col[0]}"/>')
    parts.append(f'<text x="{w - 24}" y="{h - 16}" font-size="15" fill="#b5ad98" text-anchor="end">AaptaKosha</text>')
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
        svg = build(spec, spec_path)
        name = spec["name"]
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        raster(OUT / f"{name}.svg", OUT / f"{name}.png", *spec["canvas"])
        print("composed", name)


if __name__ == "__main__":
    main(sys.argv[1:])
