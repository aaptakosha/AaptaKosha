/**
 * Per-page SEO helpers (audit, 11 Dec 2026): every page gets its own canonical URL (on
 * https://aaptakosha.in via metadataBase) and its own meta description, built from the page's own
 * title and content instead of the site-wide default.
 */
import type { Metadata } from "next";

/** Markdown / note syntax → plain text for a description. */
export function plainText(md: string): string {
  return md
    .replace(/!\[[^\]]*\]\([^)]*\)/g, " ")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/==([^=]+)==/g, "$1")
    .replace(/\*\*|__|`|~~/g, "")
    .replace(/(^|\s)[*_](\S[^*_]*\S|\S)[*_](?=\s|$|[.,;:!?)])/g, "$1$2")
    .replace(/^\s{0,3}(#{1,6}|>|[-*+]|\d+[.)])\s+/gm, "")
    .replace(/(?:📜|🔑|🧠|⚠️|⚠|📝|🩺|🟨|✅|✎|★|◆|✚)/gu, "")
    .replace(/\s+/g, " ")
    .trim();
}

/** Clip to a search-friendly length at a word boundary. */
export function clip(text: string, max = 158): string {
  const t = text.replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  const cut = t.slice(0, max - 1);
  const sp = cut.lastIndexOf(" ");
  return `${(sp > max * 0.6 ? cut.slice(0, sp) : cut).replace(/[\s,;:—–-]+$/, "")}…`;
}

/** Join non-empty parts into one clipped description. */
export function describe(...parts: (string | undefined | null | false)[]): string {
  return clip(parts.filter(Boolean).join(" "));
}

const SKIP_LINE = /^(\*\*(NCISM|Syllabus|Source|Subject|Paper|Unit)\b|>|#|---|\||!\[|<)/i;

/**
 * A study note's summary: the first paragraph of its "At a glance" / "In one look" / scope section,
 * else its first ordinary paragraph (skipping the title, syllabus lines, notices and tables).
 */
export function noteSummary(body: string): string {
  const lines = body.split("\n");
  const glance = lines.findIndex((l) => /^#{2,4}\s.*(at a glance|in one look|chapter scope|overview|introduction)/i.test(l));
  const from = glance >= 0 ? glance + 1 : 1;
  const para: string[] = [];
  for (const raw of lines.slice(from)) {
    const l = raw.trim();
    if (!l) {
      if (para.length) break;
      continue;
    }
    if (SKIP_LINE.test(l)) {
      if (para.length) break;
      continue;
    }
    para.push(l);
  }
  return plainText(para.join(" "));
}

/** Title of a note body ("# …" first line), as plain text. */
export function noteHeading(body: string): string | undefined {
  const m = /^#\s+(.+)$/m.exec(body);
  return m?.[1] ? plainText(m[1]) : undefined;
}

/** Metadata with a canonical path and a page-specific description. */
export function pageMeta(path: string, title: string | Metadata["title"], description?: string): Metadata {
  const m: Metadata = { title, alternates: { canonical: path } };
  if (description) m.description = clip(description);
  return m;
}
