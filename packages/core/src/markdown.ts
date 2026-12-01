/**
 * A deliberately small Markdown parser for study notes, shared by web and
 * mobile so both render notes identically without a heavy dependency.
 * Supports: ATX headings, paragraphs, ordered/unordered lists, blockquotes,
 * GFM tables, horizontal rules, fenced code, and inline **bold**, *italic*,
 * `code`. Text is never altered — only split into blocks and spans.
 */

export type Span = { text: string; bold?: boolean; italic?: boolean; code?: boolean };

export type Block =
  | { type: "heading"; level: 1 | 2 | 3 | 4 | 5 | 6; spans: Span[]; text: string }
  | { type: "paragraph"; spans: Span[] }
  | { type: "list"; ordered: boolean; items: Span[][] }
  | { type: "quote"; lines: Span[][] }
  | { type: "table"; header: Span[][]; rows: Span[][][] }
  | { type: "code"; text: string }
  | { type: "hr" };

export function parseInline(text: string): Span[] {
  const spans: Span[] = [];
  const re = /(`[^`]+`|\*\*[^*]+\*\*|__[^_]+__|\*[^*\s][^*]*\*|_[^_\s][^_]*_)/g;
  let last = 0;
  for (const m of text.matchAll(re)) {
    const idx = m.index ?? 0;
    if (idx > last) spans.push({ text: text.slice(last, idx) });
    const tok = m[0];
    if (tok.startsWith("`")) spans.push({ text: tok.slice(1, -1), code: true });
    else if (tok.startsWith("**") || tok.startsWith("__")) spans.push({ text: tok.slice(2, -2), bold: true });
    else spans.push({ text: tok.slice(1, -1), italic: true });
    last = idx + tok.length;
  }
  if (last < text.length) spans.push({ text: text.slice(last) });
  return spans.length ? spans : [{ text: "" }];
}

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
    const h = /^(#{1,6})\s+(.*)$/.exec(line);
    if (h) {
      const text = h[2]!.replace(/\s+#+\s*$/, "");
      blocks.push({ type: "heading", level: h[1]!.length as 1, spans: parseInline(text), text });
      i++;
      continue;
    }
    if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)) {
      blocks.push({ type: "hr" });
      i++;
      continue;
    }
    if (line.includes("|") && isTableSep(lines[i + 1])) {
      const header = splitRow(line).map(parseInline);
      i += 2;
      const rows: Span[][][] = [];
      while (i < lines.length && lines[i]!.includes("|") && lines[i]!.trim()) rows.push(splitRow(lines[i++]!).map(parseInline));
      blocks.push({ type: "table", header, rows });
      continue;
    }
    if (/^\s*>/.test(line)) {
      const buf: Span[][] = [];
      while (i < lines.length && /^\s*>/.test(lines[i]!)) buf.push(parseInline(lines[i++]!.replace(/^\s*>\s?/, "")));
      blocks.push({ type: "quote", lines: buf });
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

export function spansToText(spans: readonly Span[]): string {
  return spans.map((s) => s.text).join("");
}
