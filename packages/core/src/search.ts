/**
 * Site search shared by the website (/search) and the Android app: the index shape both read
 * (built by the website at build time and served as /search-index/<part>), normalisation and ranking.
 * Everything runs on the device; the query is never sent anywhere.
 */
export type SearchResultType = "chapter" | "subject" | "topic" | "dravya" | "note" | "assessment" | "verse";
export type SearchItemType = Exclude<SearchResultType, "verse">;
/** [type, title, subtitle, href] */
export type SiteSearchItem = [SearchItemType, string, string, string];
export type SiteSearchIndex = { items: SiteSearchItem[] };
/** chapters: [content_id, chapter title]; verses: [chapter index, verse_id, label, shloka snippet, anuvad snippet] */
export type VerseSearchIndex = { chapters: [string, string][]; verses: [number, string, string, string, string][] };

/** One searchable document. `href` is a website path; `chapterId`/`verseId` are set for shlokas. */
export type SearchDoc = { type: SearchResultType; title: string; sub: string; text?: string; href: string; hay: string; hayTitle: string; hayPrimary: string; chapterId?: string; verseId?: string };

const DEVANAGARI = /[\u0900-\u097F]/;
const CONSONANTS: Record<string, string> = {
  "\u0915": "k", "\u0916": "kh", "\u0917": "g", "\u0918": "gh", "\u0919": "n",
  "\u091A": "ch", "\u091B": "chh", "\u091C": "j", "\u091D": "jh", "\u091E": "n",
  "\u091F": "t", "\u0920": "th", "\u0921": "d", "\u0922": "dh", "\u0923": "n",
  "\u0924": "t", "\u0925": "th", "\u0926": "d", "\u0927": "dh", "\u0928": "n",
  "\u092A": "p", "\u092B": "ph", "\u092C": "b", "\u092D": "bh", "\u092E": "m",
  "\u092F": "y", "\u0930": "r", "\u0932": "l", "\u0933": "l", "\u0935": "v",
  "\u0936": "sh", "\u0937": "sh", "\u0938": "s", "\u0939": "h",
};
const VOWELS: Record<string, string> = {
  "\u0905": "a", "\u0906": "a", "\u0907": "i", "\u0908": "i", "\u0909": "u", "\u090A": "u",
  "\u090B": "ri", "\u090F": "e", "\u0910": "ai", "\u0913": "o", "\u0914": "au",
};
const MATRAS: Record<string, string> = {
  "\u093E": "a", "\u093F": "i", "\u0940": "i", "\u0941": "u", "\u0942": "u", "\u0943": "ri",
  "\u0947": "e", "\u0948": "ai", "\u094B": "o", "\u094C": "au",
};
const VIRAMA = "\u094D";

/**
 * Devanagari → rough Latin, for matching only. A student types what they hear ("giloy", "ashwagandha")
 * while the cards carry the Devanagari name and an IAST spelling; neither of those matches. The mapping
 * is deliberately loose (च→ch, श/ष→sh) so the Latin a reader types is the Latin this produces.
 */
export function latinize(text: string): string {
  let out = "";
  const chars = [...text];
  for (let i = 0; i < chars.length; i++) {
    const ch = chars[i]!;
    const next = chars[i + 1];
    if (CONSONANTS[ch]) {
      out += CONSONANTS[ch];
      if (next === VIRAMA) i++;
      else if (next && MATRAS[next]) {
        out += MATRAS[next];
        i++;
      } else out += "a";
    } else if (VOWELS[ch]) out += VOWELS[ch];
    else if (MATRAS[ch]) out += MATRAS[ch];
    else if (ch === "\u0902" || ch === "\u0901") out += "n";
    else if (ch === "\u0903") out += "h";
    else if (ch === VIRAMA || ch === "\u093C" || ch === "\u093D") continue;
    else out += ch;
  }
  return out;
}

/** The path segment a reader sees in the address bar, plus its spaced form (dots and hyphens → spaces). */
function slugOf(href: string): string {
  const last = href.split(/[?#]/)[0]?.split("/").filter(Boolean).pop() ?? "";
  return `${last} ${last.replace(/[.\-_]+/g, " ")}`;
}

export const SEARCH_TYPE_RANK: Record<SearchResultType, number> = { chapter: 0, subject: 1, dravya: 2, note: 3, assessment: 4, topic: 5, verse: 6 };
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
    return part.items.map(([type, title, sub, href]) => {
      const spoken = `${title} ${sub}`;
      // What a reader actually types: the URL slug, and the Devanagari name written in Latin letters
      // (with a v→w variant, because Hindi speakers write "ashwagandha", not "ashvagandha").
      const latin = DEVANAGARI.test(spoken) ? ` ${latinize(spoken)} ${latinize(spoken).replace(/v/g, "w")}` : "";
      return { type, title, sub, href, hayTitle: normalizeSearch(title), hayPrimary: normalizeSearch(spoken), hay: normalizeSearch(`${spoken} ${slugOf(href)}${latin}`) };
    });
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
      hayPrimary: normalizeSearch(title),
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
    // A hit that needed the slug or the Latinised Devanagari is still a hit, but it ranks below every
    // hit on the page's own title and subtitle, so "charaka" lists the Charaka pages before the 140
    // chapters that only carry charaka in their URL.
    const primary = tokens.every((tk) => d.hayPrimary.includes(tk));
    let score = SEARCH_TYPE_RANK[d.type] + (primary ? 0 : 1000);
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
