/**
 * Contrast audit for the site's colour tokens (see app/globals.css).
 *
 * Every colour is a single light-dark(light, dark) pair, so this reads the real token definitions and
 * checks the pairs the pages actually paint, in both schemes: body text and headings, muted text, links,
 * each accent on paper and on its own tint, text on filled buttons, the footer plate, form fields, the
 * reader's paper tints and every per-Samhita accent. WCAG AA wants 4.5:1 for text; headings sit far higher.
 *
 *   node scripts/contrast-audit.mjs      # exits non-zero if any pair drops below 4.5:1
 */
import { readFileSync } from "node:fs";

const all = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
// Only the :root block defines the palette; other rules override tokens locally (e.g. the footer's mark).
const root = all.slice(all.indexOf(":root {"), all.indexOf("@supports not"));

const hex = (c) => {
  const m = /^#([0-9a-f]{3,8})$/i.exec(c.trim());
  if (!m) return null;
  let h = m[1];
  if (h.length === 3) h = [...h].map((x) => x + x).join("");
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

const tokens = { light: {}, dark: {} };
for (const m of root.matchAll(/--([a-z0-9-]+):\s*light-dark\(\s*(#[0-9a-f]{3,8})\s*,\s*(#[0-9a-f]{3,8})\s*\)/gi)) {
  tokens.light[m[1]] = hex(m[2]);
  tokens.dark[m[1]] = hex(m[3]);
}
for (const m of root.matchAll(/--([a-z0-9-]+):\s*var\(--([a-z0-9-]+)\);/gi)) {
  tokens.light[m[1]] = tokens.light[m[2]];
  tokens.dark[m[1]] = tokens.dark[m[2]];
}

const accents = {};
for (const m of all.matchAll(/^\.accent-([a-z-]+)\s*\{([^}]*)\}/gm)) {
  const body = m[2];
  const get = (prop, scheme) => {
    const decl = new RegExp(`--${prop}:\\s*([^;]+);`).exec(body);
    if (!decl) return null;
    const value = decl[1].trim();
    const pair = /^light-dark\(\s*(#[0-9a-f]{3,8})\s*,\s*(#[0-9a-f]{3,8})\s*\)$/i.exec(value);
    if (pair) return hex(scheme === "light" ? pair[1] : pair[2]);
    const alias = /^var\(--([a-z0-9-]+)\)$/.exec(value);
    if (alias) return tokens[scheme][alias[1]] ?? null;
    return hex(value);
  };
  accents[m[1]] = {
    light: { fill: get("accent", "light"), ink: get("accent-ink", "light"), soft: get("accent-soft", "light") },
    dark: { fill: get("accent", "dark"), ink: get("accent-ink", "dark"), soft: get("accent-soft", "dark") },
  };
}

const PAIRS = [
  ["body text", "masi", "patra"],
  ["muted text", "muted", "patra"],
  ["links and primary text", "neem", "patra"],
  ["turmeric text", "haridra-text", "patra"],
  ["turmeric text on its tint", "haridra-text", "haridra-soft"],
  ["sindoor text", "sindoor", "patra"],
  ["sindoor text on its tint", "sindoor-text", "sindoor-soft"],
  ["indigo text", "nila", "patra"],
  ["indigo text on its tint", "nila", "nila-soft"],
  ["ochre text on its tint", "ochre-text", "ochre-soft"],
  ["plum text on its tint", "plum", "plum-soft"],
  ["ok text on its tint", "ok-text", "ok-soft"],
  ["clinical text on its tint", "teal-text", "teal-soft"],
  ["planned-status text", "muted-strong", "patra-deep"],
  ["sanskrit text on paper", "sanskrit-ink", "patra"],
  ["sanskrit text on leaf top", "sanskrit-ink", "leaf-1"],
  ["sanskrit text on leaf bottom", "sanskrit-ink", "leaf-2"],
  ["form text on field", "masi", "field-bg"],
  ["text on primary fill", "on-neem", "neem-fill"],
  ["text on hovered primary fill", "on-neem", "neem-fill-hover"],
  ["text on turmeric fill", "on-haridra", "haridra-fill"],
  ["text on sindoor fill", "on-bad", "bad-fill"],
  ["text on ok fill", "on-neem", "ok-fill"],
  ["footer text", "footer-ink", "footer-bg"],
  ["footer muted", "footer-muted", "footer-bg"],
  ["footer column title", "footer-title", "footer-bg"],
  ["footer social icon", "footer-ink", "footer-social-bg"],
  ["marker text on highlight", "masi", "mark-bg"],
  ["reader neem tint text", "masi", "reader-neem-bg"],
];

const MIN = 4.5;
let failures = 0;
for (const scheme of ["light", "dark"]) {
  console.log(`\n${scheme}`);
  for (const [name, fg, bg] of PAIRS) {
    const f = tokens[scheme][fg];
    const b = tokens[scheme][bg];
    if (!f || !b) {
      console.log(`  ?? ${name} (${fg} on ${bg}) is not a light-dark() colour pair`);
      failures++;
      continue;
    }
    const r = ratio(f, b);
    if (r < MIN) failures++;
    console.log(`  ${r >= MIN ? "ok  " : "FAIL"} ${r.toFixed(2).padStart(6)}  ${name}`);
  }
  // the reader's night tint is its own dark paper in both schemes
  const night = ratio(hex("#ece3cf"), hex("#15130f"));
  if (night < MIN) failures++;
  console.log(`  ${night >= MIN ? "ok  " : "FAIL"} ${night.toFixed(2).padStart(6)}  reader night tint text`);
  for (const [name, a] of Object.entries(accents)) {
    const s = a[scheme];
    if (!s.fill || !s.ink || !s.soft) {
      console.log(`  ?? accent-${name} is not fully resolved`);
      failures++;
      continue;
    }
    const onPaper = ratio(s.ink, tokens[scheme].patra);
    const onTint = ratio(s.ink, s.soft);
    const onFill = ratio(tokens[scheme]["on-accent"], s.fill);
    const ok = onPaper >= MIN && onTint >= MIN && onFill >= MIN;
    if (!ok) failures++;
    console.log(
      `  ${ok ? "ok  " : "FAIL"} ${onPaper.toFixed(2).padStart(6)} ink/paper ${onTint.toFixed(2).padStart(6)} ink/tint ${onFill.toFixed(2).padStart(6)} on-fill  accent-${name}`,
    );
  }
}
console.log(failures ? `\n${failures} pair(s) below ${MIN}:1` : `\nall pairs at or above ${MIN}:1 in both schemes`);
process.exit(failures ? 1 : 0);
