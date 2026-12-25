"""Tiny helpers for hand-built study-note infographics (flat SVG, 800px wide viewBox).

Palette matches the note callouts (apps/web/app/globals.css .callout-*,
apps/mobile/src/components/markdown.tsx CALLOUT).
"""
from html import escape
from pathlib import Path

from PIL import ImageFont

FONT = "'Noto Sans Devanagari','Nirmala UI','Kohinoor Devanagari','Mangal','DejaVu Sans',sans-serif"
FONT_FILE = Path.home() / ".fonts/NotoSansDevanagari.ttf"
# Static builds ship no variable axis; a Bold file beside it is used when present.
BOLD_FILE = Path.home() / ".fonts/NotoSansDevanagari-Bold.ttf"
LATIN_FILE = Path.home() / ".fonts/DejaVuSans.ttf"
LATIN_BOLD_FILE = Path.home() / ".fonts/DejaVuSans-Bold.ttf"

# name: (main, soft, text)
P = {
    "saffron": ("#c8862a", "#fbf0dc", "#94601a"),
    "green": ("#2f7d4f", "#e5f4ea", "#1f5a37"),
    "purple": ("#7b4fb0", "#f1eaf9", "#5a3486"),
    "red": ("#b2452f", "#fbe9e4", "#8e3423"),
    "blue": ("#2f62b2", "#e7eefa", "#234b8a"),
    "teal": ("#1f8a86", "#e2f4f3", "#146663"),
    "brown": ("#8a5a2b", "#f6ecdf", "#6b4420"),
    "slate": ("#5b6b7a", "#eef1f4", "#414d59"),
}
INK, MUTED, LINE, PAPER = "#2b2a24", "#6f6a5c", "#e9e1cf", "#fffdf8"
# Dosha colours used across all note images
DOSHA = {"वात": "blue", "पित्त": "red", "कफ": "green"}

_fonts = {}
WARN = []


def text_width(s, size, bold=False, latin=None):
    if latin is None:
        latin = bool(s) and not _is_dev(s[0])
    key = (size, bold, latin)
    if key not in _fonts:
        if latin:
            path = LATIN_BOLD_FILE if (bold and LATIN_BOLD_FILE.exists()) else LATIN_FILE
        else:
            path = BOLD_FILE if (bold and BOLD_FILE.exists()) else FONT_FILE
        f = ImageFont.truetype(str(path), size)
        try:
            f.set_variation_by_name("Bold" if bold else "Regular")
        except (OSError, ValueError):
            pass  # static font without a variable axis
        _fonts[key] = f
    return _fonts[key].getlength(s)


def _is_dev(ch):
    return "\u0900" <= ch <= "\u097f"


def _split_runs(s):
    """Split into maximal single-script runs: resvg picks one font per <text> from its first character,
    so any run that mixes Devanagari with Latin renders the other script as empty boxes."""
    segs, cur = [], ""
    for i, ch in enumerate(s):
        if cur and _is_dev(ch) != _is_dev(s[i - 1]):
            segs.append(cur)
            cur = ""
        cur += ch
    if cur:
        segs.append(cur)
    return segs


def _needs_split(s):
    return len(_split_runs(s)) > 1


class Svg:
    def __init__(self, w, h, title, desc=""):
        self.w, self.h = w, h
        self.title, self.desc = title, desc
        self.parts = []
        self.defs = []

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=2, rx=12, extra=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}" {extra}/>')

    def line(self, x1, y1, x2, y2, stroke=MUTED, sw=3, extra=""):
        self.add(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{sw:g}" stroke-linecap="round" {extra}/>')

    def path(self, d, fill="none", stroke="none", sw=2, extra=""):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def circle(self, cx, cy, r, fill="none", stroke="none", sw=2, extra=""):
        self.add(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}" {extra}/>')

    def text(self, x, y, s, size=24, fill=INK, bold=False, anchor="start", maxw=None, extra=""):
        w = text_width(s, size, bold)
        if maxw and w > maxw:
            WARN.append(f"{self.title[:30]}: '{s}' {w:.0f}px > {maxw}px")
        self.parts.append(("text", x, y, s, size, fill, bold, anchor, extra))
        return w

    @staticmethod
    def _text_el(x, y, s, size, fill, bold, anchor, extra, for_raster):
        weight = ' font-weight="700"' if bold else ""
        if not for_raster or not _needs_split(s):
            family = ""
            if for_raster and s:
                family = ' font-family="%s" font-style="normal"' % ("Noto Sans Devanagari" if _is_dev(s[0]) else "DejaVu Sans")
            return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}"{weight}{family} text-anchor="{anchor}" {extra}>{escape(s)}</text>'
        # resvg picks one face per <text> from its first character and does no per-glyph fallback,
        # so the PNG gets one <text> per script run, each naming the face that has its glyphs.
        segs = _split_runs(s)
        widths = [text_width(g, size, bold) for g in segs]
        total = sum(widths)
        x0 = x - (total / 2 if anchor == "middle" else total if anchor == "end" else 0)
        out = []
        for g, w in zip(segs, widths):
            family = "Noto Sans Devanagari" if _is_dev(g[0]) else "DejaVu Sans"
            out.append(f'<text x="{x0:.1f}" y="{y:g}" font-size="{size}" fill="{fill}"{weight} font-family="{family}" font-style="normal" xml:space="preserve" {extra}>{escape(g)}</text>')
            x0 += w
        return "".join(out)

    def arrow_down(self, x, y1, y2, color=MUTED, sw=3):
        self.line(x, y1, x, y2 - 8, color, sw)
        self.path(f"M{x-8:g},{y2-12:g} L{x:g},{y2:g} L{x+8:g},{y2-12:g}", fill=color, stroke=color, sw=1)

    def arrow_right(self, x1, x2, y, color=MUTED, sw=3):
        self.line(x1, y, x2 - 8, y, color, sw)
        self.path(f"M{x2-12:g},{y-8:g} L{x2:g},{y:g} L{x2-12:g},{y+8:g}", fill=color, stroke=color, sw=1)

    def header(self, title, sub=None, color="saffron"):
        c = P[color]
        self.text(40, 58, title, 34, c[2], bold=True, maxw=self.w - 80)
        if sub:
            self.text(40, 92, sub, 21, MUTED, maxw=self.w - 80)
        self.line(40, 110 if sub else 76, self.w - 40, 110 if sub else 76, c[0], 3)

    def render(self, for_raster=False):
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'font-family="{FONT}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>{defs}'
            f'<rect width="{self.w}" height="{self.h}" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>'
            + "".join(p if isinstance(p, str) else self._text_el(*p[1:], for_raster) for p in self.parts)
            + f'<text x="{self.w-24}" y="{self.h-16}" font-size="15" fill="#b5ad98" text-anchor="end">AaptaKosha</text></svg>\n'
        )
