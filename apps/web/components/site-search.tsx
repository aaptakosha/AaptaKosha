"use client";
/**
 * Client-side site search over the prebuilt index (/search-index/<part>).
 * The index is fetched only when this page opens; nothing is sent to a server.
 */
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import type { MessageKey } from "@aaptakosha/core";
import { useLocale } from "./providers";

type ResultType = "chapter" | "subject" | "topic" | "dravya" | "note" | "verse";
type Doc = { type: ResultType; title: string; sub: string; text?: string; href: string; hay: string; hayTitle: string };
type SiteIndex = { items: [Exclude<ResultType, "verse">, string, string, string][] };
type VerseIndex = { chapters: [string, string][]; verses: [number, string, string, string, string][] };

const TYPE_KEYS: Record<ResultType, MessageKey> = {
  chapter: "search_type_chapter",
  verse: "search_type_verse",
  subject: "search_type_subject",
  topic: "search_type_topic",
  dravya: "search_type_dravya",
  note: "search_type_note",
};
const TYPE_RANK: Record<ResultType, number> = { chapter: 0, subject: 1, dravya: 2, note: 3, topic: 4, verse: 5 };
const MAX_RESULTS = 100;

/** Lower-case, drop Latin accents (Āyuṣ → ayus) and punctuation incl. danda; Devanagari is kept as is. */
export function normalize(s: string): string {
  return s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .normalize("NFC")
    .toLowerCase()
    .replace(/[।॥|,.;:!?'"“”‘’()[\]{}\-–—/…*_]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function toDocs(part: SiteIndex | VerseIndex): Doc[] {
  if ("items" in part) {
    return part.items.map(([type, title, sub, href]) => ({ type, title, sub, href, hayTitle: normalize(title), hay: normalize(`${title} ${sub}`) }));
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
      hayTitle: normalize(title),
      hay: normalize(`${title} ${sanskrit} ${anuvad}`),
    };
  });
}

export function SiteSearch({ parts }: { parts: string[] }) {
  const { t } = useLocale();
  const initial = useSearchParams().get("q") ?? "";
  const [query, setQuery] = useState(initial);
  const [docs, setDocs] = useState<Doc[]>([]);
  const [pending, setPending] = useState(parts.length);
  const [failed, setFailed] = useState(false);

  useEffect(() => setQuery(initial), [initial]);

  // Load every index part in parallel; results appear as parts arrive.
  useEffect(() => {
    let alive = true;
    for (const p of parts) {
      fetch(`/search-index/${p}`)
        .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
        .then((data: SiteIndex | VerseIndex) => {
          if (alive) setDocs((d) => [...d, ...toDocs(data)]);
        })
        .catch(() => alive && setFailed(true))
        .finally(() => alive && setPending((n) => n - 1));
    }
    return () => {
      alive = false;
    };
  }, [parts]);

  const onChange = (v: string) => {
    setQuery(v);
    const url = v.trim() ? `/search?q=${encodeURIComponent(v)}` : "/search";
    window.history.replaceState(null, "", url);
  };

  const results = useMemo(() => {
    const tokens = normalize(query).split(" ").filter(Boolean);
    if (!tokens.length) return [];
    const scored: { d: Doc; score: number }[] = [];
    for (const d of docs) {
      if (!tokens.every((tk) => d.hay.includes(tk))) continue;
      let score = TYPE_RANK[d.type];
      const q = tokens.join(" ");
      if (d.hayTitle === q) score -= 20;
      else if (d.hayTitle.startsWith(q)) score -= 12;
      else if (tokens.every((tk) => d.hayTitle.includes(tk))) score -= 8;
      scored.push({ d, score });
    }
    scored.sort((a, b) => a.score - b.score);
    return scored.map((s) => s.d);
  }, [docs, query]);

  return (
    <div className="stack">
      <form role="search" onSubmit={(e) => e.preventDefault()}>
        <input
          type="search"
          className="search-input"
          value={query}
          onChange={(e) => onChange(e.target.value)}
          placeholder={t("search_placeholder")}
          aria-label={t("search")}
          autoFocus
        />
      </form>
      {pending > 0 && <p className="muted small" aria-live="polite">{t("search_loading")}</p>}
      {failed && <p className="feedback bad" role="alert">{t("error_generic")}</p>}
      {!query.trim() ? (
        <p className="muted">{t("search_hint")}</p>
      ) : (
        <>
          <p className="muted small" aria-live="polite">
            {results.length} {t("search_results")}
            {results.length > MAX_RESULTS ? ` (${MAX_RESULTS})` : ""}
          </p>
          {results.length === 0 && pending === 0 && <p className="muted">{t("search_no_results")}</p>}
          <ul className="list search-results">
            {results.slice(0, MAX_RESULTS).map((d, i) => (
              <li key={`${i}:${d.type}:${d.href}`}>
                <Link href={d.href} className="search-result">
                  <span className="pill">{t(TYPE_KEYS[d.type])}</span>
                  <span className="search-result-title">{d.title}</span>
                  {d.sub && <span className={d.type === "verse" ? "sanskrit small search-snippet" : "muted small search-snippet"} lang={d.type === "verse" ? "sa" : undefined}>{d.sub}</span>}
                  {d.text && <span className="muted small search-snippet" lang="hi">{d.text}</span>}
                </Link>
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}
