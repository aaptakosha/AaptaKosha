/**
 * Compact server-only HTML for one verse of the samhita reader (perf, Dec 2026).
 *
 * A React tree of ~20 elements per verse costs about 2 KB of markup plus the same again, escaped,
 * in the RSC payload that hydrates the page. A verse is static text, so the reader renders it as
 * one <article> whose inner HTML is this string: the text still appears in the HTML (for reading,
 * search engines and no-JS) and once in the payload, without the per-element overhead.
 * Single-quoted attributes need no escaping inside the payload's JSON strings.
 *
 * UI labels that follow the interface language (हिन्दी अनुवाद / Hindi translation …) come from a
 * data-i18n attribute (on the layer itself, or an empty span); readerI18nCss() fills them from the
 * message catalogue via CSS ::before, keyed on <html lang>, which the locale provider keeps current.
 * Every escaped "<" costs 6 bytes in the RSC payload, so the markup is kept lean: the verse menu
 * button, note slot and on-demand slots take their verse id from the enclosing <article>.
 * Layer order follows the fixed study order: श्लोक → (पदच्छेद · अन्वय · शब्दार्थ) → भावार्थ →
 * हिन्दी अनुवाद → व्याख्या → टीका. पदच्छेद/अन्वय/शब्दार्थ and टीका are empty slots filled on demand.
 */
import "server-only";
import { MESSAGES, hasStudyLayers, type MessageKey, type Verse } from "@aaptakosha/core";

const ESC: Record<string, string> = { "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" };
export const esc = (s: string): string => s.replace(/[&<>'"]/g, (c) => ESC[c]!);

/** Labels rendered through CSS in verse HTML. */
export const VERSE_I18N_KEYS = ["anuvad", "vyakhya", "verse_actions", "recitation"] as const satisfies readonly MessageKey[];

const cssStr = (s: string) => `"${s.replace(/["\\]/g, (c) => `\\${c}`).replace(/\n/g, " ")}"`;

/** One small <style> body: [data-i18n=key]::before { content: "<en>" } and the Hindi override. */
export function readerI18nCss(): string {
  return VERSE_I18N_KEYS.map(
    (k) => `[data-i18n=${k}]::before{content:${cssStr(MESSAGES.en[k])}}html[lang=hi] [data-i18n=${k}]::before{content:${cssStr(MESSAGES.hi[k])}}`,
  ).join("");
}

export function verseHtml(v: Verse, index: number): string {
  const id = esc(v.verse_id);
  const label = esc(v.label || String(index + 1));
  const otherFlags = v.quality_flags?.some((f) => !f.startsWith("reading_doubtful"));
  const doubtful = v.quality_flags?.some((f) => f.startsWith("reading_doubtful"));
  let h =
    `<div class='verse-margin'><a href='#${id}' class='verse-label'>${v.label ? esc(v.label) : "•"}</a>` +
    `<span class='verse-menu-anchor'><button type='button' class='verse-menu-btn' data-verse-menu data-label='${label}' aria-haspopup='menu'>` +
    `<span aria-hidden='true'>⋯</span><span class='sr-only'><span data-i18n='verse_actions'></span> ${label}</span></button></span></div><div class='verse-body'>`;
  const head: string[] = [];
  if (v.section_hi) head.push(`<span class='muted small'>${esc(v.section_hi)}</span>`);
  if (v.recitation) head.push(`<span class='pill' data-i18n='recitation'></span>`);
  if (otherFlags && !doubtful) head.push(`<span class='pill warn'>⚠ source text needs editorial check</span>`);
  if (v.tier === "important") head.push(`<span class='pill'>★ महत्त्वपूर्ण श्लोक</span>`);
  if (head.length) h += `<header class='verse-head'>${head.join("")}</header>`;
  h += `<p class='sanskrit' lang='sa'>${esc(v.sanskrit)}</p>`;
  if (hasStudyLayers(v))
    h += `<details class='layer layer-anuvad study-layers' data-study=''><summary class='layer-label'>पदच्छेद · अन्वय · शब्दार्थ</summary><div class='layer-slot' data-study-slot></div></details>`;
  if (v.bhavartha_hi) h += `<div class='layer layer-anuvad'><p class='layer-label'>भावार्थ</p><p lang='hi'><b>${esc(v.bhavartha_hi)}</b></p></div>`;
  if (v.anuvad_hi) h += `<div class='layer layer-anuvad' data-i18n='anuvad'><p lang='hi'>${esc(v.anuvad_hi)}</p></div>`;
  if (v.vyakhya_hi) h += `<div class='layer layer-vyakhya' data-i18n='vyakhya'><p lang='hi'>${esc(v.vyakhya_hi)}</p></div>`;
  if (v.vyakhya_en) h += `<div class='layer layer-vyakhya'><p class='layer-label'><span data-i18n='vyakhya'></span> (English)</p><p lang='en'>${esc(v.vyakhya_en)}</p></div>`;
  if (v.tika?.length) h += `<div class='layer-tika layer-slot' data-tika-slot></div>`;
  h += `<div class='verse-user' data-verse-slot></div></div>`;
  return h;
}
