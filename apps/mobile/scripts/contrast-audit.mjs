/**
 * Contrast audit for the app's colour tokens (see src/theme.tsx), the native twin of
 * apps/web/scripts/contrast-audit.mjs.
 *
 * Every token is defined once per scheme in LIGHT and DARK, so this reads the real definitions and checks
 * the pairs the screens actually paint, in both schemes: body text and headings, muted text, links, each
 * accent on paper and on its own tint, text on filled buttons, form fields, the reader's paper tints and
 * the nine per-Samhita accents. WCAG AA wants 4.5:1 for text.
 *
 *   node scripts/contrast-audit.mjs      # exits non-zero if any pair drops below 4.5:1
 */
import { readFileSync } from "node:fs";

const src = readFileSync(new URL("../src/theme.tsx", import.meta.url), "utf8");

/** The block of a `export const NAME: Colors = { ... };` declaration. */
function block(name) {
  const start = src.indexOf(`export const ${name}: Colors = {`);
  if (start < 0) throw new Error(`${name} not found in src/theme.tsx`);
  const from = src.indexOf("{", start);
  const to = src.indexOf("\n};", from);
  return src.slice(from, to);
}

const hex = (c) => {
  const m = /^#([0-9a-f]{3,8})$/i.exec(c.trim());
  if (!m) return null;
  let h = m[1];
  if (h.length === 3) h = [...h].map((x) => x + x).join("");
  if (h.length !== 6) return null;
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
};
const lum = (rgb) => {
  const [r, g, b] = rgb.map((v) => {
    const s = v / 255;
    return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const ratio = (a, b) => {
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
};

const tokens = {};
for (const [scheme, name] of [["light", "LIGHT"], ["dark", "DARK"]]) {
  tokens[scheme] = {};
  for (const m of block(name).matchAll(/(\w+):\s*"(#[0-9a-fA-F]{3,8})"/g)) tokens[scheme][m[1]] = hex(m[2]);
}

// per-Samhita accents and tiles: the same mapping the app uses (paletteFor in src/theme.tsx)
const accents = {};
for (const m of src.matchAll(/^\s{4}(\w+):\s*\{ strong: c\.(\w+), ink: c\.(\w+), soft: c\.(\w+) \},$/gm)) {
  accents[m[1]] = { fill: m[2], ink: m[3], soft: m[4] };
}
if (Object.keys(accents).length !== 8) throw new Error(`expected 8 palette tones, parsed ${Object.keys(accents).length}`);

const PAIRS = [
  ["body text", "ink", "paper"],
  ["body text on a card", "ink", "card"],
  ["muted text", "muted", "paper"],
  ["muted text on a card", "muted", "card"],
  ["strong muted on a leaf band", "mutedStrong", "paperDeep"],
  ["links and primary text", "forest", "paper"],
  ["primary text on its tint", "forest", "forestSoft"],
  ["turmeric text", "turmericText", "paper"],
  ["turmeric text on its tint", "turmericText", "turmericSoft"],
  ["sindoor text", "sindoor", "paper"],
  ["sindoor text on its tint", "badText", "badSoft"],
  ["indigo text", "nila", "paper"],
  ["indigo text on its tint", "nila", "nilaSoft"],
  ["plum text", "plum", "paper"],
  ["plum text on its tint", "plum", "plumSoft"],
  ["ochre text", "ochreText", "paper"],
  ["ochre text on its tint", "ochreText", "ochreSoft"],
  ["ok text", "ok", "paper"],
  ["ok text on its tint", "okText", "okSoft"],
  ["clinical text", "tealText", "paper"],
  ["clinical text on its tint", "tealText", "tealSoft"],
  ["sanskrit text on paper", "sanskrit", "paper"],
  ["sanskrit text on a card", "sanskrit", "card"],
  ["form text on a field", "ink", "fieldBg"],
  ["text on a highlight", "ink", "markBg"],
  ["text on primary fill", "onForest", "forestFill"],
  ["text on turmeric fill", "onTurmeric", "turmericFill"],
  ["text on sindoor fill", "onSindoor", "sindoorFill"],
  ["text on ok fill", "onOk", "okFill"],
  ["text on bad fill", "onBad", "badFill"],
  ["lightbox text", "lightboxInk", "lightboxBg"],
  ["lightbox muted text", "lightboxMuted", "lightboxBg"],
  ["lightbox button text", "lightboxInk", "lightboxClose"],
  ["reader neem tint text", "ink", "readerNeemBg"],
];

const MIN = 4.5;
let failures = 0;
for (const scheme of ["light", "dark"]) {
  console.log(`\n${scheme}`);
  for (const [name, fg, bg] of PAIRS) {
    const f = tokens[scheme][fg];
    const b = tokens[scheme][bg];
    if (!f || !b) {
      console.log(`  ?? ${name} (${fg} on ${bg}) is not a hex token pair`);
      failures++;
      continue;
    }
    const r = ratio(f, b);
    if (r < MIN) failures++;
    console.log(`  ${r >= MIN ? "ok  " : "FAIL"} ${r.toFixed(2).padStart(6)}  ${name}`);
  }
  // the reader's night tint is its own dark paper in both schemes (src/reader-settings.ts)
  const night = ratio(hex("#ece3cf"), hex("#15130f"));
  if (night < MIN) failures++;
  console.log(`  ${night >= MIN ? "ok  " : "FAIL"} ${night.toFixed(2).padStart(6)}  reader night tint text`);
  const nightMuted = ratio(hex("#bfb59f"), hex("#15130f"));
  if (nightMuted < MIN) failures++;
  console.log(`  ${nightMuted >= MIN ? "ok  " : "FAIL"} ${nightMuted.toFixed(2).padStart(6)}  reader night tint muted text`);
  for (const [name, a] of Object.entries(accents)) {
    const fill = tokens[scheme][a.fill];
    const ink = tokens[scheme][a.ink];
    const soft = tokens[scheme][a.soft];
    if (!fill || !ink || !soft) {
      console.log(`  ?? palette tone ${name} is not fully resolved`);
      failures++;
      continue;
    }
    const onPaper = ratio(ink, tokens[scheme].paper);
    const onTint = ratio(ink, soft);
    const onFill = ratio(tokens[scheme].onAccent, fill);
    const ok = onPaper >= MIN && onTint >= MIN && onFill >= MIN;
    if (!ok) failures++;
    console.log(
      `  ${ok ? "ok  " : "FAIL"} ${onPaper.toFixed(2).padStart(6)} ink/paper ${onTint.toFixed(2).padStart(6)} ink/tint ${onFill.toFixed(2).padStart(6)} on-fill  accent-${name}`,
    );
  }
}
console.log(failures ? `\n${failures} pair(s) below ${MIN}:1` : `\nall pairs at or above ${MIN}:1 in both schemes`);
process.exit(failures ? 1 : 0);
