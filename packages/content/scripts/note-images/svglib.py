"""Tiny helpers for hand-built study-note infographics (flat SVG, 800px wide viewBox).

Palette matches the note callouts (apps/web/app/globals.css .callout-*,
apps/mobile/src/components/markdown.tsx CALLOUT).
"""
import os
from html import escape
from pathlib import Path

from PIL import ImageFont

FONT = "'Noto Sans Devanagari','Nirmala UI','Kohinoor Devanagari','Mangal','DejaVu Sans',sans-serif"
FONT_FILE = Path.home() / ".fonts/NotoSansDevanagari.ttf"

# name: (main, soft, text)
P = {
    "saffron": ("#c8862a", "#fbf0dc", "#94601a"),
    "green": ("#2f7d4f", "#e5f4ea", "#1f5a37"),
    "purple": ("#7b4fb0", "#f1eaf9", "#5a3486"),
    "red": ("#b2452f", "#fbe9e4", "#8e3423"),
    "blue": ("#2f62b2", "#e7eefa", "#234b8a"),
    "teal": ("#1f8a86", "#e2f4f3", "#146663"),
}
INK, MUTED, LINE, PAPER = "#2b2a24", "#6f6a5c", "#e9e1cf", "#fffdf8"
# Dosha colours used across all note images
DOSHA = {"वात": "blue", "पित्त": "red", "कफ": "green"}

_fonts = {}
WARN = []

# The shipped figures are what students see, so an internal QA label must never reach one:
# content validate rejects the phrase in a shipped asset. Set NOTE_IMAGES_QA=1 to draw it
# while a schematic is still with the faculty.
QA = os.environ.get("NOTE_IMAGES_QA") == "1"


def draft_marker(s, x=760, y=58, label="DRAFT — faculty check"):
    """Draw the faculty-check label on a draft schematic, only in a QA build."""
    if QA:
        s.text(x, y, label, 15, MUTED, anchor="end")


def text_width(s, size, bold=False):
    """Width of the rendered text, measured with the face that will actually draw it.

    Every label on a figure is bold, and a leader starts at the label's text edge, so
    measuring bold text with the regular face puts the line inside its own word. The
    order is: the Bold file, then a variable-font instance, then a synthetic widen, so
    a box without the Bold file still errs on the wide side rather than the narrow one.
    """
    key = (size, bold)
    if key not in _fonts:
        bold_path = Path(str(FONT_FILE).replace(".ttf", "-Bold.ttf"))
        path = bold_path if (bold and bold_path.exists()) else FONT_FILE
        f = ImageFont.truetype(str(path), size)
        if bold:
            try:
                f.set_variation_by_name("Bold")
            except Exception:
                if not bold_path.exists():
                    WARN.append(f"no Bold face at {bold_path}; bold text measured with the regular face")
        else:
            try:
                f.set_variation_by_name("Regular")
            except Exception:
                pass
        _fonts[key] = f
    return _fonts[key].getlength(s)


def _is_dev(ch):
    return "\u0900" <= ch <= "\u097f"


def _split_runs(s):
    """Split before every Devanagari run that follows non-Devanagari text."""
    segs, cur = [], ""
    for i, ch in enumerate(s):
        if cur and _is_dev(ch) and not _is_dev(s[i - 1]) and s[i - 1] not in "\u200c\u200d":
            segs.append(cur)
            cur = ""
        cur += ch
    if cur:
        segs.append(cur)
    return segs


def _needs_split(s):
    return len(_split_runs(s)) > 1


HOUSE_TYPE = (68, 42, 38, 28, 26)   # title, sub, label, text, small


def _snap(size):
    """Nearest house type size, so a scaled figure lands on the shared scale exactly."""
    return min(HOUSE_TYPE, key=lambda t: abs(t - size))


class Svg:
    def __init__(self, w, h, title, desc="", design=None):
        self.w, self.h = w, h
        self.title, self.desc = title, desc
        self.parts = []
        self.defs = []
        # design=(dw, dh): keep the drawing code in its own space and scale it uniformly
        # into this canvas, snapping every font size to HOUSE_TYPE in device units.
        self.k = 1.0
        self.ox = self.oy = 0.0
        self.dw, self.dh = w, h
        if design:
            dw, dh = design
            self.dw, self.dh = dw, dh
            self.k = min(w / dw, h / dh)
            self.ox = (w - dw * self.k) / 2
            self.oy = (h - dh * self.k) / 2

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
        if self.k != 1.0:
            size = _snap(size * self.k) / self.k
        w = text_width(s, size, bold)
        if maxw and w > maxw:
            WARN.append(f"{self.title[:30]}: '{s}' {w:.0f}px > {maxw}px")
        self.parts.append(("text", x, y, s, size, fill, bold, anchor, extra))
        return w

    @staticmethod
    def _text_el(x, y, s, size, fill, bold, anchor, extra, for_raster):
        weight = ' font-weight="700"' if bold else ""
        if not for_raster or not _needs_split(s):
            return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}"{weight} text-anchor="{anchor}" {extra}>{escape(s)}</text>'
        # resvg picks one script per <text> from its first character, so a Latin-first label
        # mangles later Devanagari. For the PNG, emit one <text> per script run at measured x.
        segs = _split_runs(s)
        widths = [text_width(g, size, bold) for g in segs]
        total = sum(widths)
        x0 = x - (total / 2 if anchor == "middle" else total if anchor == "end" else 0)
        out = []
        for g, w in zip(segs, widths):
            out.append(f'<text x="{x0:.1f}" y="{y:g}" font-size="{size}" fill="{fill}"{weight} xml:space="preserve" {extra}>{escape(g)}</text>')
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
        self.text(40, 58, title, 34, c[2], bold=True, maxw=self.dw - 80)
        if sub:
            self.text(40, 92, sub, 21, MUTED, maxw=self.dw - 80)
        self.line(40, 110 if sub else 76, self.dw - 40, 110 if sub else 76, c[0], 3)

    @property
    def footer(self):
        """Height of the strip reserved under the drawing for the house mark.

        The mark used to be drawn at h-16, which is inside whatever the last card was doing:
        on a figure whose content runs to the bottom edge it landed on the card's border and
        was half covered. It now has a band of its own below the content, and the canvas is
        that much taller. Nothing the drawing code places moves.
        """
        return 34 if self.k != 1.0 else 24

    @property
    def total_h(self):
        return self.h + self.footer

    def render(self, for_raster=False):
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        body = "".join(p if isinstance(p, str) else self._text_el(*p[1:], for_raster) for p in self.parts)
        if self.k != 1.0:
            body = f'<g transform="translate({self.ox:g},{self.oy:g}) scale({self.k:g})">{body}</g>'
        hh = self.total_h
        mark_y = self.h + self.footer - 8
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {hh}" width="{self.w}" height="{hh}" '
            f'font-family="{FONT}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>{defs}'
            f'<rect width="{self.w}" height="{hh}" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>'
            + body
            + f'<text x="{self.w-24}" y="{mark_y:g}" font-size="{26 if self.k != 1.0 else 15}" fill="#b5ad98" text-anchor="end">AaptaKosha</text></svg>\n'
        )
