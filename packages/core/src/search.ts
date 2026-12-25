/**
 * Site search shared by the website (/search) and the Android app: the index shape both read
 * (built by the website at build time and served as /search-index/<part>), normalisation and ranking.
 * Everything runs on the device; the query is never sent anywhere.
 */
export type SearchResultType = "chapter" | "subject" | "topic" | "dravya" | "note" | "verse";
export type SearchItemType = Exclude<SearchResultType, "verse">;
/** [type, title, subtitle, href] */
export type SiteSearchItem = [SearchItemType, string, string, string];
export type SiteSearchIndex = { items: SiteSearchItem[] };
/** chapters: [content_id, chapter title]; verses: [chapter index, verse_id, label, shloka snippet, anuvad snippet] */
export type VerseSearchIndex = { chapters: [string, string][]; verses: [number, string, string, string, string][] };

/** One searchable document. `href` is a website path; `chapterId`/`verseId` are set for shlokas. */
export type SearchDoc = { type: SearchResultType; title: string; sub: string; text?: string; href: string; hay: string; hayTitle: string; chapterId?: string; verseId?: string };

export const SEARCH_TYPE_RANK: Record<SearchResultType, number> = { chapter: 0, subject: 1, dravya: 2, note: 3, topic: 4, verse: 5 };
export const SEARCH_MAX_RESULTS = 100;

/** Lower-case, drop Latin accents (Āyuṣ → ayus) and punctuation incl. danda; Devanagari is kept as is. */
export function normalizeSearch(s: string): string {
  return s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .normalize("NFC")
    .toLowerCase()
    .replace(/[।॥|,.;:!?'"“”‘’()[\]{}\-–—/…*_]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

export function searchSnippet(text: string | undefined, max: number): string {
  if (!text) return "";
  const clean = text.replace(/\s+/g, " ").trim();
  return clean.length > max ? `${clean.slice(0, max).trimEnd()}…` : clean;
}

/** Turn one index part into searchable documents. */
export function searchDocs(part: SiteSearchIndex | VerseSearchIndex): SearchDoc[] {
  if ("items" in part) {
    return part.items.map(([type, title, sub, href]) => ({ type, title, sub, href, hayTitle: normalizeSearch(title), hay: normalizeSearch(`${title} ${sub}`) }));
  }
  return part.verses.map(([ci, verseId, label, sanskrit, anuvad]) => {
    const [chapterId, chapterTitle] = part.chapters[ci] ?? ["", ""];
    const title = label ? `${chapterTitle} · ${label}` : chapterTitle;
    return {
      type: "verse" as const,
      title,
      sub: sanskrit,
      text: anuvad,
      href: `/samhita/${chapterId}#${verseId}`,
      chapterId,
      verseId,
      hayTitle: normalizeSearch(title),
      hay: normalizeSearch(`${title} ${sanskrit} ${anuvad}`),
    };
  });
}

/** Every document containing all query words, best first (exact/prefix title matches, then by type). */
export function rankSearch(docs: readonly SearchDoc[], query: string): SearchDoc[] {
  const tokens = normalizeSearch(query).split(" ").filter(Boolean);
  if (!tokens.length) return [];
  const q = tokens.join(" ");
  const scored: { d: SearchDoc; score: number }[] = [];
  for (const d of docs) {
    if (!tokens.every((tk) => d.hay.includes(tk))) continue;
    let score = SEARCH_TYPE_RANK[d.type];
    if (d.hayTitle === q) score -= 20;
    else if (d.hayTitle.startsWith(q)) score -= 12;
    else if (tokens.every((tk) => d.hayTitle.includes(tk))) score -= 8;
    scored.push({ d, score });
  }
  scored.sort((a, b) => a.score - b.score);
  if (scored.length) return scored.map((s) => s.d);

  /**
   * Run-together fallback: a reader types "vatadosha" for "Vata Dosha". Only reached when the ordinary
   * pass found nothing, so a query that already works keeps its results and its order untouched; the
   * comparison drops the spaces from the haystack and from the query and nothing else.
   */
  const flat = q.replace(/ /g, "");
  const joined: { d: SearchDoc; score: number }[] = [];
  for (const d of docs) {
    if (!d.hay.replace(/ /g, "").includes(flat)) continue;
    const title = d.hayTitle.replace(/ /g, "");
    let score = SEARCH_TYPE_RANK[d.type];
    if (title === flat) score -= 20;
    else if (title.startsWith(flat)) score -= 12;
    else if (title.includes(flat)) score -= 8;
    joined.push({ d, score });
  }
  joined.sort((a, b) => a.score - b.score);
  return joined.map((s) => s.d);
}
