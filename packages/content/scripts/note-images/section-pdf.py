#!/usr/bin/env python3
"""Build a section PDF: one figure per page, from the committed PNG twins.

Every page carries the chapter heading exactly as that note's own H1 gives it, then the figure's
own name, then the plate at full content width. Pages whose plate reproduces licensed art carry
the Servier credit line at the foot; our own charts carry none.

The plate images are read from apps/web/public/notes/img/, so what the PDF shows is what is in the
tree, never a re-render. Rebuild after any figure commit:

    python3 packages/content/scripts/note-images/section-pdf.py --chapters 15-28 --out section.pdf

Needs python3 and google-chrome (rasterised the same way the rest of the figure tooling is), plus
Noto Sans Devanagari for the headings.
"""
import argparse
import datetime
import glob
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
NOTES = ROOT / "packages/content/data/notes"
IMG = ROOT / "apps/web/public/notes/img"
SPECS = ROOT / "packages/content/scripts/note-images/compose"

CREDIT = ("Images provided by Servier Medical Art (https://smart.servier.com/), licensed under "
          "CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).")

CSS = """
@page { size: A4 landscape; margin: 9mm 12mm 8mm 12mm; }
* { box-sizing: border-box; }
body { margin:0; font-family:'Noto Sans Devanagari','DejaVu Sans',sans-serif; color:#2b2a24; }
.page { page-break-after: always; break-after: page; height: 193mm; position: relative; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.chap { font-size: 11.5pt; font-weight:700; color:#6b4420; margin:0 0 1.2mm 0; }
.rule { height:1.1pt; background:#8a5a2b; margin:0 0 1.6mm 0; }
.fig { font-size: 13pt; color:#4a5563; margin:0 0 2mm 0; }
img { display:block; margin:0 auto; max-width:100%; max-height:158mm; object-fit: contain; }
.foot { position:absolute; bottom:0; left:0; right:0; display:flex; justify-content:space-between;
        font-size:9.5pt; color:#8a8272; line-height:1.3; }
.foot .credit { max-width:238mm; }
.foot .slug { white-space:nowrap; padding-left:6mm; font-size:9pt; }
.cover { display:flex; flex-direction:column; justify-content:center; height:193mm; }
.cover h1 { font-size:30pt; color:#6b4420; margin:0 0 3mm 0; line-height:1.2; }
.cover .sub { font-size:12.5pt; color:#5b6b7a; margin:0 0 2mm 0; }
.cover .meta { font-size:10pt; color:#8a8577; margin-top:8mm; line-height:1.7; }
.cover .rule { width:40mm; }
"""

CSS_A5 = """
@page { size: A5 portrait; margin: 6mm 3mm 6mm 3mm; }
* { box-sizing: border-box; }
body { margin:0; font-family:'Noto Sans Devanagari','DejaVu Sans',sans-serif; color:#2b2a24; }
.page { page-break-after: always; break-after: page; height: 198mm; position: relative;
        display:flex; flex-direction:column; overflow:hidden; }
.page:last-child { page-break-after: auto; }
.chap { font-size: 8.5pt; font-weight:700; color:#6b4420; margin:0 0 1mm 0; }
.rule { height:0.8pt; background:#8a5a2b; margin:0 0 2mm 0; }
img { display:block; width:100%; max-height:164mm; object-fit:contain; margin:0 auto; }
.body { flex:1; display:flex; flex-direction:column; justify-content:center; min-height:0; }
.cap { font-size: 12pt; color:#4a5563; margin:2.5mm 0 0 0; line-height:1.25; }
.cred { font-size: 9.5pt; color:#8a8272; margin:2mm 0 0 0; line-height:1.3; }
.slug { position:absolute; bottom:0; right:0; font-size:8pt; color:#b5ad98; }
.cover { display:flex; flex-direction:column; justify-content:center; height:198mm; }
.cover h1 { font-size:19pt; color:#6b4420; margin:0 0 2mm 0; line-height:1.25; }
.cover .sub { font-size:11pt; color:#5b6b7a; margin:0 0 1.5mm 0; }
.cover .meta { font-size:9pt; color:#8a8577; margin-top:6mm; line-height:1.6; }
.cover .rule { width:32mm; }
"""


def chapter_range(spec):
    """'15-28' or '15,17,20-22' into a set of chapter numbers."""
    wanted = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            wanted.update(range(int(lo), int(hi) + 1))
        else:
            wanted.add(int(part))
    return wanted


def plate_titles():
    """Compose specs by figure name: these are the plates built on licensed art."""
    out = {}
    for p in glob.glob(str(SPECS / "*.json")):
        spec = json.loads(Path(p).read_text(encoding="utf-8"))
        out[spec["name"]] = spec.get("title", "")
    return out


def figure_name(base, specs):
    """The figure's own name: the SVG title for a chart, the spec title for a plate."""
    svg = IMG / f"{base}.svg"
    if svg.exists():
        head = svg.read_text(encoding="utf-8")[:4000]
        m = re.search(r"<title[^>]*>(.*?)</title>", head, re.S)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return specs.get(base) or base


def collect(chapters):
    specs = plate_titles()
    pages = []
    for path in sorted(NOTES.glob("note.kriya-sharir.*.json")):
        m = re.search(r"kriya-sharir\.(\d+)-", path.name)
        if not m or int(m.group(1)) not in chapters:
            continue
        body = json.loads(path.read_text(encoding="utf-8"))["body_md"]
        chap = re.match(r"# (.+)", body).group(1).split(" · ")[0].strip()
        for ref in re.findall(r"!\[[^\]]*\]\(/notes/img/([^)]+)\)", body):
            base = ref.rsplit(".", 1)[0]
            if not (IMG / f"{base}.png").exists():
                sys.exit(f"missing PNG twin for {base}: build the figure before the section")
            pages.append((chap, base, figure_name(base, specs), base in specs))
    return pages


def build_html(pages, commit, title, subtitle, fmt="a4"):
    css = CSS if fmt == "a4" else CSS_A5
    parts = [f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>"]
    parts.append("<div class='page'><div class='cover'>"
                 f"<h1>{html.escape(title)}</h1><div class='rule'></div>"
                 f"<div class='sub'>{html.escape(subtitle)}</div>"
                 f"<div class='meta'>स्रोत: commit {html.escape(commit)}<br>"
                 "चित्र हाउस-रंगों में; जहाँ लाइसेंस-चित्र हैं वहाँ पृष्ठ के पाद में श्रेय-पंक्ति है<br>"
                 f"बना: {datetime.date.today().isoformat()}</div>"
                 "</div></div>")
    for i, (chap, base, name, licensed) in enumerate(pages, 1):
        if fmt == "a4":
            credit = f"<span class='credit'>{html.escape(CREDIT)}</span>" if licensed else "<span></span>"
            parts.append("<div class='page'>"
                         f"<div class='chap'>{html.escape(chap)}</div><div class='rule'></div>"
                         f"<div class='fig'>{html.escape(name)}</div>"
                         f"<img src='file://{IMG}/{base}.png'>"
                         f"<div class='foot'>{credit}"
                         f"<span class='slug'>{base} · {i}/{len(pages)}</span></div>"
                         "</div>")
        else:
            # A5: plate full width, caption and credit stacked under it, so the eye runs
            # down the page instead of across it. The plate gives up height, never width,
            # before either line is dropped.
            credit = f"<div class='cred'>{html.escape(CREDIT)}</div>" if licensed else ""
            parts.append("<div class='page'>"
                         f"<div class='chap'>{html.escape(chap)}</div><div class='rule'></div>"
                         f"<div class='body'>"
                         f"<img src='file://{IMG}/{base}.png'>"
                         f"<div class='cap'>{html.escape(name)}</div>{credit}</div>"
                         f"<div class='slug'>{base} · {i}/{len(pages)}</div>"
                         "</div>")
    parts.append("</body></html>")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--chapters", required=True, help="e.g. 15-28 or 15,17,20-22")
    ap.add_argument("--out", required=True, help="output PDF path")
    ap.add_argument("--title", default="क्रियाशरीर — अध्याय १५–२८<br>चित्र-संग्रह")
    ap.add_argument("--commit", default=None, help="commit stamp; defaults to HEAD")
    ap.add_argument("--format", choices=["a4", "a5"], default="a4",
                    help="a4: A4 landscape, caption in the header, credit at the foot. "
                         "a5: A5 portrait phone edition, caption and credit under the plate.")
    args = ap.parse_args()

    pages = collect(chapter_range(args.chapters))
    commit = args.commit or subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                           capture_output=True, text=True).stdout.strip()
    doc = build_html(pages, commit, args.title, f"{len(pages)} चित्र · एक चित्र एक पृष्ठ", args.format)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as fh:
        fh.write(doc)
        tmp = fh.name
    out = Path(args.out).resolve()
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
                    "--no-pdf-header-footer", "--virtual-time-budget=15000",
                    f"--print-to-pdf={out}", f"file://{tmp}"],
                   check=True, capture_output=True, timeout=300)
    Path(tmp).unlink(missing_ok=True)
    licensed = sum(1 for p in pages if p[3])
    print(f"wrote {out}: {len(pages)} figures, {licensed} with a credit line, commit {commit}")
    if args.format == "a5":
        from PIL import Image
        shrunk = []
        for i, (chap, base, name, _lic) in enumerate(pages, 1):
            im = Image.open(IMG / f"{base}.png")
            natural = 142.0 * im.height / im.width      # full A5 content width, in mm
            if natural > 164.0:                          # taller than the space left on the page
                shrunk.append((i, base, round(natural, 1)))
        print("plates shrunk to fit: " + (", ".join(f"p{i} {b} ({h}mm at full width)" for i, b, h in shrunk)
                                          if shrunk else "none"))


if __name__ == "__main__":
    main()
