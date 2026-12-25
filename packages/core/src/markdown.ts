/**
 * A deliberately small Markdown parser for study notes, shared by web and
 * mobile so both render notes identically without a heavy dependency.
 * Supports: ATX headings, paragraphs, ordered/unordered lists, blockquotes,
 * GFM tables, horizontal rules, fenced code, and inline **bold**, *italic*,
 * `code`, ==highlight==. Callouts are blockquotes whose first line is
 * `[!TYPE] optional title` (TYPE one of CALLOUT_KINDS, case-insensitive);
 * any other blockquote stays a plain quote. A line holding only
 * `![caption](/notes/img/<name>.svg)` is an image block (`src`, `alt` = caption);
 * the files live in apps/web/public/notes/img/ (each SVG has a PNG twin for mobile;
 * raster `.png`/`.jpg` images are their own twin). A heading may end with
 * ` · Must know` or ` · Good to know`; that tag is lifted into `label` (shown as a badge). `groupSections`
 * folds a note into collapsible `## ` sections (see docs/NOTE_FORMAT.md). Text is never altered — only
 * split into blocks and spans (markers are removed).
 */

export type Span = { text: string; bold?: boolean; italic?: boolean; code?: boolean; highlight?: boolean };

export const CALLOUT_KINDS = ["shloka", "key", "memory", "mistake", "exam", "clinical"] as const;
export type CalloutKind = (typeof CALLOUT_KINDS)[number];

/** Study-priority tag on a heading: `## 4. गुण · Must know` → "must"; `· Good to know` → "good". */
export type SectionLabel = "must" | "good";

export type Block =
  | { type: "heading"; level: 1 | 2 | 3 | 4 | 5 | 6; spans: Span[]; text: string; label?: SectionLabel }
  | { type: "paragraph"; spans: Span[] }
  | { type: "list"; ordered: boolean; items: Span[][] }
  /**
   * `lines` are the quote's text lines. When the quote also holds a table, `body` is set: the same
   * content in order, one paragraph per text line plus the table blocks, and renderers draw `body`.
   */
  | { type: "quote"; lines: Span[][]; body?: QuoteBodyBlock[] }
  | { type: "callout"; kind: CalloutKind; title?: Span[]; lines: Span[][]; body?: QuoteBodyBlock[] }
  | { type: "table"; header: Span[][]; rows: Span[][][] }
  | { type: "code"; text: string }
  | { type: "image"; src: string; alt: string }
  | { type: "hr" };

export type TableBlock = { type: "table"; header: Span[][]; rows: Span[][][] };
/** What a quote or callout `body` holds: its text lines as paragraphs, and tables. */
export type QuoteBodyBlock = { type: "paragraph"; spans: Span[] } | TableBlock;

/** `![caption](/notes/img/name.svg)` alone on a line. Group 1 = caption, group 2 = src.
 *  Raster note images (`name.png`, `name.jpg`) are accepted too, for plates that must keep
 *  their own pixels (a book's illustrations); vector infographics stay SVG. */
export const IMAGE_LINE_RE =
  /^\s*!\[([^\]\n]*)\]\((\/notes\/img\/[A-Za-z0-9][A-Za-z0-9._-]*\.(?:svg|png|jpe?g))\)\s*$/;

/** Every image src referenced by a note (for validation). */
export function imageSources(md: string): string[] {
  return md
    .replace(/\r\n?/g, "\n")
    .split("\n")
    .map((l) => IMAGE_LINE_RE.exec(l)?.[2])
    .filter((x): x is string => !!x);
}

/** The PNG twin of an SVG note image (React Native has no built-in SVG support). */
export const pngTwin = (src: string) => src.replace(/\.svg$/, ".png");

/** `==text==` — needs non-space just inside both markers, so `a == b` is left alone. */
const HIGHLIGHT = String.raw`==(?=\S)(?:[^=]|=(?!=))+?(?<=\S)==`;
const INLINE_RE = new RegExp(String.raw`(\`[^\`]+\`|${HIGHLIGHT}|\*\*[^*]+\*\*|__[^_]+__|\*[^*\s][^*]*\*|_[^_\s][^_]*_)`, "g");
const HIGHLIGHT_RE = new RegExp(HIGHLIGHT, "g");

type Flags = Omit<Span, "text">;

/** Splits only on ==highlight== inside a bold/italic run (keeps e.g. `**snake_case**` intact). */
function splitHighlight(text: string, flags: Flags): Span[] {
  const out: Span[] = [];
  let last = 0;
  for (const m of text.matchAll(HIGHLIGHT_RE)) {
    const idx = m.index ?? 0;
    if (idx > last) out.push({ text: text.slice(last, idx), ...flags });
    out.push({ text: m[0].slice(2, -2), ...flags, highlight: true });
    last = idx + m[0].length;
  }
  if (last < text.length) out.push({ text: text.slice(last), ...flags });
  return out;
}

function inline(text: string, flags: Flags): Span[] {
  const spans: Span[] = [];
  let last = 0;
  for (const m of text.matchAll(INLINE_RE)) {
    const idx = m.index ?? 0;
    if (idx > last) spans.push({ text: text.slice(last, idx), ...flags });
    const tok = m[0];
    if (tok.startsWith("`")) spans.push({ text: tok.slice(1, -1), ...flags, code: true });
    else if (tok.startsWith("==")) spans.push(...inline(tok.slice(2, -2), { ...flags, highlight: true }));
    else if (tok.startsWith("**") || tok.startsWith("__")) spans.push(...splitHighlight(tok.slice(2, -2), { ...flags, bold: true }));
    else spans.push(...splitHighlight(tok.slice(1, -1), { ...flags, italic: true }));
    last = idx + tok.length;
  }
  if (last < text.length) spans.push({ text: text.slice(last), ...flags });
  return spans;
}

export function parseInline(text: string): Span[] {
  const spans = inline(text, {});
  return spans.length ? spans : [{ text: "" }];
}

const CALLOUT_RE = /^\[!([A-Za-z]+)\][+-]?\s*(.*)$/;

/** A table starting at `lines[i]`: header row, separator, then body rows (stops at a blank or pipe-less line). */
function readTable(lines: readonly string[], i: number): { table: TableBlock; next: number } | undefined {
  const line = lines[i];
  if (line === undefined || !line.includes("|") || !isTableSep(lines[i + 1])) return undefined;
  const header = splitRow(line).map(parseInline);
  let j = i + 2;
  const rows: Span[][][] = [];
  while (j < lines.length && lines[j]!.includes("|") && lines[j]!.trim()) rows.push(splitRow(lines[j++]!).map(parseInline));
  return { table: { type: "table", header, rows }, next: j };
}

/** Text lines of a quote/callout, plus `body` (lines and tables in order) when a table is inside. */
function quoteContent(raw: readonly string[]): { lines: Span[][]; body?: QuoteBodyBlock[] } {
  const lines: Span[][] = [];
  const body: QuoteBodyBlock[] = [];
  let hasTable = false;
  let i = 0;
  while (i < raw.length) {
    const t = readTable(raw, i);
    if (t) {
      hasTable = true;
      body.push(t.table);
      i = t.next;
      continue;
    }
    const spans = parseInline(raw[i]!);
    lines.push(spans);
    if (raw[i]!.trim()) body.push({ type: "paragraph", spans });
    i++;
  }
  return hasTable ? { lines, body } : { lines };
}

function toQuoteOrCallout(raw: string[]): Block {
  const m = CALLOUT_RE.exec(raw[0]!.trim());
  const kind = m?.[1]!.toLowerCase() as CalloutKind | undefined;
  if (!m || !kind || !CALLOUT_KINDS.includes(kind)) return { type: "quote", ...quoteContent(raw) };
  const title = m[2]!.trim();
  return { type: "callout", kind, ...(title ? { title: parseInline(title) } : {}), ...quoteContent(raw.slice(1)) };
}

/** Trailing ` · Must know` / ` · Good to know` on a heading (also accepts `—`, `-`, `|` as the separator). */
const HEADING_LABEL_RE = /\s+[·•|—–-]\s+(Must know|Good to know)\s*$/i;

const splitRow = (line: string) =>
  line
    .trim()
    .replace(/^\|/, "")
    .replace(/\|$/, "")
    .split("|")
    .map((c) => c.trim());

const isTableSep = (line: string | undefined) => !!line && /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/.test(line);

export function parseMarkdown(md: string): Block[] {
  const lines = md.replace(/\r\n?/g, "\n").split("\n");
  const blocks: Block[] = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i]!;
    if (!line.trim()) {
      i++;
      continue;
    }
    if (line.startsWith("```")) {
      const buf: string[] = [];
      i++;
      while (i < lines.length && !lines[i]!.startsWith("```")) buf.push(lines[i++]!);
      i++;
      blocks.push({ type: "code", text: buf.join("\n") });
      continue;
    }
    const img = IMAGE_LINE_RE.exec(line);
    if (img) {
      blocks.push({ type: "image", src: img[2]!, alt: img[1]!.trim() });
      i++;
      continue;
    }
    const h = /^(#{1,6})\s+(.*)$/.exec(line);
    if (h) {
      const raw = h[2]!.replace(/\s+#+\s*$/, "");
      const lm = HEADING_LABEL_RE.exec(raw);
      const text = lm ? raw.slice(0, lm.index) : raw;
      const label: SectionLabel | undefined = lm ? (/^must/i.test(lm[1]!) ? "must" : "good") : undefined;
      blocks.push({ type: "heading", level: h[1]!.length as 1, spans: parseInline(text), text, ...(label ? { label } : {}) });
      i++;
      continue;
    }
    if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)) {
      blocks.push({ type: "hr" });
      i++;
      continue;
    }
    const tbl = readTable(lines, i);
    if (tbl) {
      blocks.push(tbl.table);
      i = tbl.next;
      continue;
    }
    if (/^\s*>/.test(line)) {
      const raw: string[] = [];
      while (i < lines.length && /^\s*>/.test(lines[i]!)) raw.push(lines[i++]!.replace(/^\s*>\s?/, ""));
      blocks.push(toQuoteOrCallout(raw));
      continue;
    }
    const li = /^\s*([-*+]|\d+[.)])\s+(.*)$/.exec(line);
    if (li) {
      const ordered = /\d/.test(li[1]!);
      const items: Span[][] = [];
      while (i < lines.length) {
        const m = /^\s*([-*+]|\d+[.)])\s+(.*)$/.exec(lines[i]!);
        if (m) {
          items.push(parseInline(m[2]!));
          i++;
        } else if (lines[i]!.trim() && /^\s{2,}/.test(lines[i]!) && items.length) {
          items[items.length - 1]!.push({ text: " " }, ...parseInline(lines[i]!.trim()));
          i++;
        } else break;
      }
      blocks.push({ type: "list", ordered, items });
      continue;
    }
    const buf: string[] = [];
    while (
      i < lines.length &&
      lines[i]!.trim() &&
      !/^(#{1,6})\s/.test(lines[i]!) &&
      !/^\s*>/.test(lines[i]!) &&
      !/^\s*([-*+]|\d+[.)])\s+/.test(lines[i]!) &&
      !lines[i]!.startsWith("```") &&
      !IMAGE_LINE_RE.test(lines[i]!) &&
      !(lines[i]!.includes("|") && isTableSep(lines[i + 1]))
    ) {
      // Markdown hard line break: two trailing spaces
      buf.push(lines[i]!.replace(/\s{2,}$/, "\n").replace(/\\$/, "\n"));
      i++;
    }
    blocks.push({ type: "paragraph", spans: parseInline(buf.join(" ").replace(/\n /g, "\n")) });
  }
  return blocks;
}

/**
 * Inside a SHLOKA callout, verse lines are shown in the verse style; lines that open with a bold/italic label
 * (`**पदच्छेद:**`, `**हिन्दी अनुवाद**`, `*English:*`) or a "(" are glosses and use body text.
 */
export function isShlokaGlossLine(spans: readonly Span[]): boolean {
  const first = spans.find((s) => s.text.trim());
  return !!first && (!!first.bold || !!first.italic || first.text.trimStart().startsWith("("));
}

export function spansToText(spans: readonly Span[]): string {
  return spans.map((s) => s.text).join("");
}

/** Plain text of a parsed block (markers already stripped), for search/snippets. */
export function blockToPlainText(b: Block): string {
  switch (b.type) {
    case "heading":
      return spansToText(b.spans);
    case "paragraph":
      return spansToText(b.spans);
    case "list":
      return b.items.map(spansToText).join("\n");
    case "quote":
      return b.body ? b.body.map(blockToPlainText).join("\n") : b.lines.map(spansToText).join("\n");
    case "callout":
      return [b.title ? spansToText(b.title) : "", ...(b.body ? b.body.map(blockToPlainText) : b.lines.map(spansToText))].filter(Boolean).join("\n");
    case "table":
      return [b.header, ...b.rows].map((r) => r.map(spansToText).join(" | ")).join("\n");
    case "code":
      return b.text;
    case "image":
      return b.alt;
    case "hr":
      return "";
  }
}

/** Markdown → plain text: no `#`, `**`, `==`, `>`, `[!TYPE]` or table pipes-as-syntax. */
export function markdownToPlainText(md: string): string {
  return parseMarkdown(md).map(blockToPlainText).filter(Boolean).join("\n\n");
}

export type NoteSection = {
  /** The `## ` heading that opens the section. */
  heading: Extract<Block, { type: "heading" }>;
  blocks: Block[];
  /** Open on first render: the first section ("In one look") and any "At a glance"/"In one look" section. */
  open: boolean;
};

/** A study note split for display: `head` (title and preamble, always shown) and its `## ` sections. */
export type NoteLayout = { head: Block[]; sections: NoteSection[]; collapsible: boolean };

const OPEN_TITLE_RE = /in one look|at a glance|एक नज़र|एक दृष्टि/i;

/**
 * Groups parsed blocks into collapsible `## ` sections. Everything before the first `## ` (the `# ` title and
 * any preamble) stays in `head`. Notes with fewer than `minSections` sections are not collapsed
 * (`collapsible: false`, renderers show them flat as before). Horizontal rules that only separate sections
 * are dropped when collapsing, since each section already has its own frame.
 */
export function groupSections(blocks: readonly Block[], minSections = 3): NoteLayout {
  const head: Block[] = [];
  const sections: NoteSection[] = [];
  for (const b of blocks) {
    if (b.type === "heading" && b.level === 2) sections.push({ heading: b, blocks: [], open: false });
    else if (sections.length) sections[sections.length - 1]!.blocks.push(b);
    else head.push(b);
  }
  if (sections.length < minSections) return { head: [...blocks], sections: [], collapsible: false };
  const trimHr = (list: Block[]) => {
    while (list.length && list[list.length - 1]!.type === "hr") list.pop();
  };
  trimHr(head);
  sections.forEach((s, i) => {
    trimHr(s.blocks);
    s.open = i === 0 || OPEN_TITLE_RE.test(s.heading.text);
  });
  return { head, sections, collapsible: true };
}
