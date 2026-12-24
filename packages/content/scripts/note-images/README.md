# Figure recipe

How a note figure gets made, from a licensed base image to a committed PNG. Follow this
and you do not need to ask anyone. Three scripts live here:

| script | job |
|---|---|
| `fetch_asset.py` | download the base art a chapter declares, and nothing else |
| `compose.py` | put our labels and leader lines on that art, rasterise to PNG |
| `credits.py` | roll every chapter's asset record into the corpus credits page |

Everything is stdlib Python plus headless Chrome. No pip install, no image library.

## 1. Where the art comes from

**Servier Medical Art** (https://smart.servier.com/) is the default. Its medical images
are CC BY 4.0; the site text, layout and logos are not. Terms of use:
https://smart.servier.com/terms-of-use/

- Search with their API to find an asset:
  `curl -s "https://smart.servier.com/wp-json/wp/v2/search?search=kidney&per_page=12"`
  Each hit gives a page like `https://smart.servier.com/smart_image/kidney/`.
- Open the asset page and read the direct file URL out of it
  (`grep -oE 'https://smart\.servier\.com/wp-content/uploads/[^" ]+\.png'`).
- Download that one file into the chapter folder. Never crawl or bulk-download the site;
  their terms forbid automated scraping, and `fetch_asset.py` exists so that the only
  request we make is for a file we already recorded.

**Fallback:** Gray's Anatomy 1918 plates on Wikimedia Commons (public domain) for anything
Servier does not carry. Same record keeping, same credit block, `licence` set to
`Public domain`.

Two things about Servier that cost time to learn, so they are stated here rather than
rediscovered:

1. **Servier has organs, not body regions.** There is a heart, a kidney, a skin block,
   a nephron. There is no "abdominal cavity" or "back with marma points" plate. If the
   figure needs a region, either build it from several organ assets on one canvas, or
   drop to Gray's, or decide the concept has no anatomy to draw and say so in the note.
2. **Servier serves PNG, not vectors.** The download path gives a raster even when the
   asset looks like a drawing. So plan the canvas around the pixel size you get: a
   717 px wide file at 560 px wide on the canvas is a slight downscale and stays crisp;
   a 256 px file blown up to 460 px is visibly soft. Check `python3 -c "from PIL import
   Image; print(Image.open('x.png').size)"` before you commit to a scale.

## 2. The asset folder and SOURCES.json

```
packages/content/assets/figures/<chapter>/<group>/
    <file>.png
    SOURCES.json
```

One folder per chapter and subject, e.g. `rs17/skin/`, `rs11/kidney/`. `SOURCES.json` is
both the licence record and the download manifest. `fetch_asset.py` reads it and fetches
only files that are missing, so it is safe to run repeatedly.

```json
{
  "chapter": "rs11",
  "assets": [
    {
      "file": "rein_03.png",
      "title": "Kidney",
      "page": "https://smart.servier.com/smart_image/kidney-overview/",
      "url": "https://smart.servier.com/wp-content/uploads/2016/10/rein_03.png",
      "licence": "CC BY 4.0",
      "licence_url": "https://creativecommons.org/licenses/by/4.0/",
      "attribution": "Images provided by Servier Medical Art (https://smart.servier.com/), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).",
      "changes": "scaled; source carries no lettering, so none was removed; Devanagari labels and leader lines added",
      "retrieved": "2026-12-25",
      "bytes": 187849
    }
  ]
}
```

Every field is required. `changes` must describe what we actually did to the image
(scale, crop, recolour, labels added). `bytes` is the file size on disk.

```
python3 packages/content/scripts/note-images/fetch_asset.py rs11        # fetch one chapter
python3 packages/content/scripts/note-images/fetch_asset.py --check     # report only
```

## 3. The credit string

Use this exact sentence, in `attribution` and anywhere the figure is credited in prose:

> Images provided by Servier Medical Art (https://smart.servier.com/), licensed under
> CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

CC BY 4.0 requires three things and the record carries all three: the credit, the licence
with its link, and an indication of what changed (`changes`).

**Captions carry the credit and the corpus's review caveat.** The standing rule is that
the faculty-check caveat lives in the caption and in Sources, and never inside the
artwork. So a figure caption reads as the credit plus the review line, and the plate
itself stays free of both: no DRAFT stamp, no review notice, no watermark inside the
image.

## 4. How a figure declares what it needs

A spec is a JSON file in `packages/content/scripts/note-images/compose/`, one per figure:

```json
{
  "name": "rs-11-vrikka-plate",
  "canvas": [900, 700],
  "title": "वृक्क — रचना",
  "sub": "सु. शा. ४/३१ · च. शा. ७/१०",
  "bases": [{"file": "../../../assets/figures/rs11/kidney/rein_03.png",
             "x": 170, "y": 230, "w": 560, "h": 320}],
  "labels": [
    {"t": "मज्जा", "x": 790, "y": 380, "anchor": "start", "colour": "saffron", "to": [655, 360]},
    {"t": "अवभासिनी", "m": "१/१८", "mi": true, "x": 470, "y": 196, "anchor": "start",
     "colour": "teal", "to": [566, 329]}
  ]
}
```

- `canvas` is `[width, height]`. 900 x 700 is the house size.
- `bases` are placed left to right, bottom layer first. `file` is relative to the spec.
  Several bases may sit on one canvas when the figure needs more than one asset.
- `labels`: `t` is the word, `m` an optional measure, `mi: true` puts the measure inline
  after the name instead of on a second line, `x`/`y` is the text anchor, `anchor` is
  `start` or `end`, `to` is `[x, y]` where the leader lands. `colour` picks from the
  palette in `svglib.py`.
- Text may contain Devanagari, Latin and digits only. Middle dots, arrows and box glyphs
  rasterise as tofu boxes in the headless font. Devanagari needs a ZWNJ inside a
  conjunct-breaking word such as स्वेद-ग्रन्थि, not a hyphen.

```
python3 packages/content/scripts/note-images/compose.py packages/content/scripts/note-images/compose/rs-11-vrikka-plate.json
```

Output goes to `apps/web/public/notes/img/<name>.png`. The base is embedded as a data URI,
so the PNG is self-contained and the build does not need the asset at runtime.

## 5. How credits reach the corpus page

Nobody hand-edits the corpus page. `credits.py` walks every
`packages/content/assets/figures/*/*/SOURCES.json`, groups the assets by licence, and
writes both outputs:

- `docs/CREDITS.generated.md` (the page a reviewer reads)
- `apps/web/public/notes/credits.json` (what the app shows)

```
python3 packages/content/scripts/note-images/credits.py
```

Run it in the same commit that adds an asset. A chapter's own SOURCES.json is the only
file that chapter's author edits; the aggregate is generated, so two people adding figures
in parallel never touch the same file.

## 6. The placement loop, three minutes

The full-size check is a required step, not a nice-to-have. Colour collisions, clipped
labels, leaders that cross and dots that land on the wrong structure are invisible in the
JSON and invisible in a thumbnail.

1. Write the spec with rough coordinates. Do not agonise; the loop fixes them.
2. Compose, then open the PNG at full size and look at it. Not the SVG, not the spec.
3. Check, in this order:
   - **Tofu.** Any box glyph means a character the font cannot draw. Fix the text.
   - **Collisions.** No two labels touch or overlap, and no label sits on the artwork
     where the art is dark or busy. Dark text on dark art is the most common defect.
   - **Leaders.** No leader crosses another leader. Crossings read as a wiring diagram.
   - **Landings.** Each dot is on the structure its word names. Zoom if unsure: a dot
     10 px too deep lands in the next layer, which is the error that matters medically.
   - **Depth, for any layered or banded subject.** Every dot must be verified inside its
     own band, measured down the column, and no two labels on a layered subject may
     resolve to the same boundary. The x-axis check is not a substitute: four dots spread
     across the width and stacked on one boundary pass a spacing check and still assert
     that four layers are one layer. This is the defect that two authors hit
     independently on the skin asset, which is why it is a rule and not a tip.
   - **When the bands are thinner than the art can separate.** No dot placement fixes
     this. The answer is a magnification inset (see section 7), not better coordinates.
   - **Balance.** The art is centred, margins are even, the title clears the art.
4. Fix the coordinates, recompose, look again. Two or three passes is normal.
5. Only then commit.

To land a dot accurately, measure the art instead of guessing. The image is placed at
`x, y` with width `w`, so a pixel `(px, py)` in the source file maps to
`(x + px * w / W, y + py * h / H)` on the canvas. When the target is a thin band (skin
layers, vessel walls), sample the file's pixels down a column and find the band edges:

```python
from PIL import Image
im = Image.open('skin.png').convert('RGB')
for y in range(280, 760, 6):
    print(y, im.getpixel((661, y)))
```

That one measurement is faster than three rounds of eyeballing.

## 7. The magnification inset

When a subject's layers are too thin to be separated at the scale of the art, the figure
gets a magnification inset. This is a named device, so two authors working the same
subject on the same asset produce one treatment rather than two.

It is a brace and a panel:

- a **brace** (a short vertical rule with a tick at each end) on the block, spanning
  exactly the bands that need separating;
- two **dashed connectors** from the brace ends to the panel;
- a **panel** holding the same art, cropped to the braced region and scaled up, so the
  bands are far enough apart to carry a label each;
- a **factor** in the panel corner, e.g. `×२`.

The device does three jobs at once: it carries the proportion (the brace is a sliver of
the block, the panel is large), it gives thin layers room to be labelled apart, and it
stops several leaders converging on one boundary.

Declare it in the spec with an `insets` array. The crop is a separate asset file, made
once with PIL and recorded in `SOURCES.json` like any other:

```json
"insets": [{
  "file": "../../../assets/figures/rs17/skin/skin-epidermis-crop.png",
  "x": 590, "y": 110, "w": 380, "h": 317,
  "bracket": [395, 222, 395, 280],
  "conn": [[[395, 222], [590, 180]], [[395, 280], [590, 330]]],
  "factor": "×२"
}]
```

`bracket` is `[x, y_top, x, y_bottom]`. `conn` is a list of two-point segments, brace end
to panel edge. Labels inside the panel need no `to`: they sit on their own band, which is
the whole point of magnifying it. Labels on the block keep their leaders.

Two rules that keep it honest. The panel shows the same art, not a redrawn schematic;
and the panel's labels must sit at the depths measured in the crop, not spread evenly.

## 8. Shapes, when the figure needs a primitive the inset does not cover

A spec may carry a `shapes` array of drawing primitives, so a figure never needs its own
script:

```json
"shapes": [
  {"kind": "rect", "x": 20, "y": 20, "w": 100, "h": 60, "rx": 8,
   "fill": "saffron", "stroke": "line", "sw": 2, "under": true},
  {"kind": "line", "x1": 20, "y1": 120, "x2": 180, "y2": 120,
   "stroke": "teal", "sw": 2, "dash": "6 5"},
  {"kind": "path", "d": "M200 40 C 240 40 240 100 200 100", "fill": "none", "stroke": "red", "sw": 3}
]
```

Three kinds only: `rect`, `line`, `path`. Each takes `fill`, `stroke`, `sw` and optional
`dash`. Colours may be palette names from `svglib.py` (`saffron`, `teal`, `red`, `line`,
`muted`, ...) or literal CSS values. Set `"under": true` to draw a shape beneath the base
art, which is what a panel needs; everything else draws above the art and below the
labels. A brace, a wavy cut edge or an arrow is a `path` with its own `d`, so no helper
is needed for any of them.

Specs written before `shapes` existed keep composing unchanged; the array is optional.

## 9. Before you commit

- [ ] `fetch_asset.py --check` says every declared file is present
- [ ] `SOURCES.json` has the exact credit string, the licence URL and honest `changes`
- [ ] `credits.py` has been run and its two outputs are in the commit
- [ ] the PNG was opened at full size and every item in section 6 checked
- [ ] the figure is embedded in the note and its caption carries the credit and the corpus's review caveat
- [ ] nothing is pushed until the user says so

## 10. Install notes

- **Fonts.** `svglib.py` measures Devanagari with `~/.fonts/NotoSansDevanagari.ttf`. On a
  fresh box `~/.fonts` may not exist, and text measurement fails until it does. Symlink or
  copy `NotoSansDevanagari-Regular.ttf` and `NotoSansDevanagari-Bold.ttf` into `~/.fonts`
  and the measurement works. Do this before the first compose, not after the first
  broken label.
- **Dependencies.** Pillow (text measurement), and headless Chrome (rasterising). Nothing
  else. `build.py` is the older hand-drawn generator and needs `resvg-py`; it is not part
  of this pipeline.

## 11. Files that are regenerated, never merged

`credits.py` writes two corpus-wide files:

- `docs/CREDITS.generated.md`
- `apps/web/public/notes/credits.json`

Every branch that adds an asset touches them, so any two branches conflict there on
merge. Do not resolve that conflict by hand. Whoever merges second takes their own
branch's state and **reruns `credits.py`**, then commits the regenerated pair. The
generated output is a pure function of the per-chapter `SOURCES.json` files, so a rerun
is always correct and a hand merge is always a chance to lose an asset.

The same applies to any future generated file listed at the top of its own header.
