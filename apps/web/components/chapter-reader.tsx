/**
 * The samhita chapter reader (server component), shared by /samhita/<id> and /samhita/<id>/<part>.
 *
 * Performance shape (Dec 2026):
 * - Verse text is server-rendered only. Each plain verse is one <article> with compact inner HTML
 *   (lib/verse-html.ts); client components get ids and counts, never verse text.
 * - The first HTML carries the default layers: श्लोक, भावार्थ, हिन्दी अनुवाद and व्याख्या.
 *   पदच्छेद · अन्वय · शब्दार्थ and every टीका come from /samhita-layers/<id> on demand (LayerLoader).
 * - Long chapters are split into parts between units (lib/chapter-pages.ts); verse anchors that live on
 *   another part are forwarded there (versePageRedirect).
 */
import Link from "next/link";
import { adjacentChapters, chapterReviewSummary, hasStudyLayers, showVerseBadge, sthanaTitle, verseReview, verseReviewBadgeFor, withGroupLayers, type RegistryEntry, type SamhitaChapter, type Verse, type VerseReview } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { LayerLoader } from "@/components/layer-loader";
import { ReaderControls } from "@/components/reader-controls";
import { ReadingTracker } from "@/components/reading-tracker";
import { ReviewBadge } from "@/components/review-badge";
import { VerseActions } from "@/components/verse-actions";
import { VerseMenuHost } from "@/components/verse-menu";
import { chapterPages } from "@/lib/chapter-pages";
import { content, titleOf } from "@/lib/content";
import { Breadcrumbs } from "@/components/cards";
import { HubTabLinks } from "@/components/chapter-hub";
import { chapterCrumb, divisionCrumb, samhitaCrumbs, textCrumb } from "@/components/samhita-levels";
import { locate, stateOf } from "@/lib/structure";
import { samhitaPaths } from "@aaptakosha/core";
import { DEFAULTS, READER_BOOT, VERSE_PAGE_BOOT } from "@/lib/reader-settings";
import { accentClass } from "@/lib/samhita-style";
import { readerI18nCss, verseHtml } from "@/lib/verse-html";

type ReviewSummary = { review: VerseReview; count: number }[];

/** A verse that needs a review badge (client-translated, with its explanation) keeps the full React markup. */
function VerseBlock({ v, index, review }: { v: Verse; index: number; review: ReturnType<typeof verseReviewBadgeFor> }) {
  const r = verseReview(v);
  const otherFlags = v.quality_flags?.some((f) => !f.startsWith("reading_doubtful"));
  return (
    <article id={v.verse_id} className={`verse verse-${v.kind}`} data-verse-index={index}>
      <div className="verse-margin">
        <a href={`#${v.verse_id}`} className="verse-label">{v.label || "•"}</a>
        <span className="verse-menu-anchor">
          <button type="button" className="verse-menu-btn" data-verse-menu={v.verse_id} data-label={v.label || String(index + 1)} aria-haspopup="menu" aria-expanded="false">
            <span aria-hidden="true">⋯</span>
            <span className="sr-only"><T k="verse_actions" /> {v.label || index + 1}</span>
          </button>
        </span>
      </div>
      <div className="verse-body">
        <header className="verse-head">
          {v.section_hi && <span className="muted small">{v.section_hi}</span>}
          {v.recitation && <span className="pill"><T k="recitation" /></span>}
          {otherFlags && r !== "doubtful" ? <span className="pill warn">⚠ source text needs editorial check</span> : null}
          {v.tier === "important" && <span className="pill">★ महत्त्वपूर्ण श्लोक</span>}
          <ReviewBadge badge={review} />
        </header>
        {/* Fixed study order: श्लोक → हिन्दी अनुवाद → व्याख्या → टीका */}
        <p className="sanskrit" lang="sa">{v.sanskrit}</p>
        {hasStudyLayers(v) && (
          <details className="layer layer-anuvad study-layers" data-study="">
            <summary className="layer-label">पदच्छेद · अन्वय · शब्दार्थ</summary>
            <div className="layer-slot" data-study-slot={v.verse_id} />
          </details>
        )}
        {v.bhavartha_hi && <div className="layer layer-anuvad"><p className="layer-label">भावार्थ</p><p lang="hi"><b>{v.bhavartha_hi}</b></p></div>}
        {v.anuvad_hi && <div className="layer layer-anuvad"><p className="layer-label"><T k="anuvad" /></p><p lang="hi">{v.anuvad_hi}</p></div>}
        {v.vyakhya_hi && <div className="layer layer-vyakhya"><p className="layer-label"><T k="vyakhya" /></p><p lang="hi">{v.vyakhya_hi}</p></div>}
        {v.vyakhya_en && <div className="layer layer-vyakhya"><p className="layer-label"><T k="vyakhya" /> (English)</p><p lang="en">{v.vyakhya_en}</p></div>}
        {v.tika?.length ? <div className="layer-tika layer-slot" data-tika-slot={v.verse_id} /> : null}
        <div className="verse-user" data-verse-slot={v.verse_id} />
      </div>
    </article>
  );
}

function ReaderVerse({ v, index, summary }: { v: Verse; index: number; summary: ReviewSummary }) {
  // The chapter head shows per-state counts; a verse repeats only what differs from the majority (and doubtful readings).
  const r = verseReview(v);
  const review = r && showVerseBadge(r, summary) ? verseReviewBadgeFor(r) : undefined;
  if (review) return <VerseBlock v={v} index={index} review={review} />;
  return <article id={v.verse_id} className={`verse verse-${v.kind}`} data-verse-index={index} dangerouslySetInnerHTML={{ __html: verseHtml(v, index) }} />;
}

function ChapterNav({ prev, next, where }: { prev?: RegistryEntry; next?: RegistryEntry; where: "top" | "bottom" }) {
  if (!prev && !next) return null;
  return (
    <nav className={`chapter-nav chapter-nav-${where}`} aria-labelledby={`chapter-nav-${where}`}>
      <h2 id={`chapter-nav-${where}`} className="sr-only"><T k="chapter_nav" /></h2>
      {prev ? (
        <Link href={`/samhita/${prev.content_id}`} className="chapter-nav-link prev" rel="prev" prefetch={false}>
          <span className="chapter-nav-dir"><span aria-hidden="true">← </span><T k="prev_chapter" /></span>
          {where === "bottom" && <span className="chapter-nav-title" lang="hi">{prev.chapter_no}. {titleOf(prev)}</span>}
        </Link>
      ) : <span />}
      {next ? (
        <Link href={`/samhita/${next.content_id}`} className="chapter-nav-link next" rel="next" prefetch={false}>
          <span className="chapter-nav-dir"><T k="next_chapter" /><span aria-hidden="true"> →</span></span>
          {where === "bottom" && <span className="chapter-nav-title" lang="hi">{next.chapter_no}. {titleOf(next)}</span>}
        </Link>
      ) : <span />}
    </nav>
  );
}

/** Part links (1 · 2 · 3) for a chapter split into parts. Chapter and part links skip viewport prefetch: each target is a full chapter part. */
function PartNav({ id, page, count, where }: { id: string; page: number; count: number; where: "top" | "bottom" }) {
  if (count < 2) return null;
  const href = (p: number) => (p === 1 ? `/samhita/${id}` : `/samhita/${id}/${p}`);
  return (
    <nav className={`part-nav part-nav-${where}`} aria-labelledby={`part-nav-${where}`}>
      <h2 id={`part-nav-${where}`} className="part-nav-title"><T k="chapter_parts" /></h2>
      <ol>
        {Array.from({ length: count }, (_, i) => i + 1).map((p) => (
          <li key={p}>
            {p === page ? (
              <span className="part-link on" aria-current="page"><T k="chapter_part" /> {p}</span>
            ) : (
              <Link href={href(p)} prefetch={false} className="part-link" rel={p === page - 1 ? "prev" : p === page + 1 ? "next" : undefined}><T k="chapter_part" /> {p}</Link>
            )}
          </li>
        ))}
      </ol>
    </nav>
  );
}

export function ChapterReader({ ch: rawChapter, page }: { ch: SamhitaChapter; page: number }) {
  const ch = withGroupLayers(rawChapter);
  const pages = chapterPages(ch);
  const part = pages[page - 1]!;
  const count = pages.length;
  const last = page === count;
  const { prev, next } = adjacentChapters(ch.content_id, content.list("samhita_chapter"));
  const sthana = sthanaTitle(ch.text_id, ch.section_id);
  const review = chapterReviewSummary(ch.verses);
  const loc = locate(ch.content_id);
  const hub = loc ? stateOf(loc.chapter) : undefined;
  const available = {
    shloka: true,
    anuvad: ch.verses.some((v) => v.anuvad_hi),
    vyakhya: ch.verses.some((v) => v.vyakhya_hi || v.vyakhya_en),
    tika: ch.verses.some((v) => v.tika?.length) || Boolean(ch.tika_blocks?.length),
  };
  // Verse id → part, for anchors (TOC links here; versePageRedirect for links from elsewhere).
  const prefix = `${ch.content_id}.`;
  const partOf = new Map<string, number>();
  pages.forEach((p, i) => p.verseIds.forEach((v) => partOf.set(v, i + 1)));
  const verseHref = (verseId: string) => {
    const p = partOf.get(verseId) ?? 1;
    return p === page ? `#${verseId}` : `/samhita/${ch.content_id}${p === 1 ? "" : `/${p}`}#${verseId}`;
  };
  const pageMap =
    count > 1
      ? pages.map((p) => p.verseIds.map((v) => (v.startsWith(prefix) ? v.slice(prefix.length) : v)).join(" ")).join("|")
      : undefined;

  return (
    <div
      id="reader"
      className={`reader ${accentClass(ch.text_id)}`}
      data-layer={DEFAULTS.layer}
      data-tint={DEFAULTS.tint}
      data-pages={pageMap}
      data-prefix={pageMap ? prefix : undefined}
      data-base={pageMap ? `/samhita/${ch.content_id}` : undefined}
      data-page={pageMap ? String(page) : undefined}
      suppressHydrationWarning
    >
      {/* Applies saved reading settings before first paint (static, trusted string). */}
      <script dangerouslySetInnerHTML={{ __html: READER_BOOT }} />
      {pageMap && <script dangerouslySetInnerHTML={{ __html: VERSE_PAGE_BOOT }} />}
      <style dangerouslySetInnerHTML={{ __html: readerI18nCss() }} />
      {loc ? (
        <>
          <Breadcrumbs items={[samhitaCrumbs.LIBRARY, textCrumb(loc.text), divisionCrumb(loc.text, loc.division), chapterCrumb(loc.text, loc.division, loc.chapter)]} />
          <HubTabLinks hub={samhitaPaths.hub(loc.text.text_id, loc.division.id, loc.chapter.slug)} counts={{ notes: hub!.notes.length, practice: (hub!.links.mcq ?? 0) + (hub!.links.cards ?? 0) }} />
        </>
      ) : (
        <nav className="crumbs"><Link href="/samhita"><T k="samhita_library" /></Link> › {ch.text_title_hi} › {sthana?.hi ?? ch.section_title_hi}</nav>
      )}
      <header className="reader-head">
        <p className="eyebrow">{ch.text_title_hi} · {sthana?.hi ?? ch.section_title_hi} · {ch.chapter_no}</p>
        <h1>{ch.title_hi}{count > 1 && page > 1 ? <span className="muted part-of"> · <T k="chapter_part" /> {page}/{count}</span> : null}</h1>
        {ch.title_en && <p className="muted">{ch.title_en}</p>}
        <p className="muted small"><Count n={ch.verses.length} noun="verses" /> · {ch.completeness === "full" ? <T k="completeness_full" /> : ch.completeness === "partial" ? <T k="completeness_partial" /> : <T k="completeness_outline" />}</p>
        {review.length > 0 && (
          <div className="review-row">
            {review.map((r) => <ReviewBadge key={r.review} badge={verseReviewBadgeFor(r.review)} count={r.count} />)}
          </div>
        )}
        {ch.academic_only && <p className="notice"><T k="academic_disclaimer" /></p>}
        <VerseActions contentId={ch.content_id} label={ch.title_hi} />
      </header>
      <ChapterNav prev={prev} next={next} where="top" />
      <ReaderControls available={available} />
      <PartNav id={ch.content_id} page={page} count={count} where="top" />

      {ch.units.length > 0 && (
        <details className="card toc">
          <summary><T k="units" /> ({ch.units.length})</summary>
          <ol>
            {ch.units.map((u) => (
              <li key={u.unit_id}>{u.verse_ids[0] ? <a href={verseHref(u.verse_ids[0])}>{u.title_hi}</a> : u.title_hi}{u.range && <span className="muted small"> ({u.range})</span>}</li>
            ))}
          </ol>
        </details>
      )}

      {page === 1 && ch.range_notes?.length ? (
        <details className="card">
          <summary><T k="range_notes" /></summary>
          {ch.range_notes.map((r, i) => <p key={i}><b>{r.range}</b> — {r.text_hi}</p>)}
        </details>
      ) : null}

      <div className="ms-column">
        {part.groups.map((g, gi) => (
          <section key={`${g.unit?.unit_id ?? "g"}-${gi}`} className="unit">
            {g.unit && (
              <header className="unit-head">
                <h2>{g.unit.title_hi}{g.continued ? <span className="muted small"> (<T k="unit_continued" />)</span> : null}</h2>
                {g.unit.summary_hi && !g.continued && <p className="muted">{g.unit.summary_hi}</p>}
              </header>
            )}
            {g.items.map((item) =>
              item.type === "verse" ? (
                <ReaderVerse key={item.verse.verse_id} v={item.verse} index={item.index} summary={review} />
              ) : (
                <div key={item.block.block_id} className="layer layer-tika tika-block">
                  <p className="layer-label"><T k="tika" />{item.block.range ? ` (${item.block.range})` : ""}{item.block.title_hi ? ` — ${item.block.title_hi}` : ""}</p>
                  <div className="layer-slot" data-tika-block={item.block.block_id} />
                </div>
              ),
            )}
          </section>
        ))}

        {last && ch.colophon && <p className="sanskrit colophon" lang="sa">{ch.colophon}</p>}
      </div>

      <PartNav id={ch.content_id} page={page} count={count} where="bottom" />

      {last &&
        ch.study_aids?.map((a) => (
          <section key={a.aid_id} className="card">
            <h3>{a.title_hi}</h3>
            {a.columns && a.rows ? (
              <div className="table-wrap"><table><thead><tr>{a.columns.map((c) => <th key={c}>{c}</th>)}</tr></thead><tbody>{a.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody></table></div>
            ) : null}
            {a.steps && <ol>{a.steps.map((s, i) => <li key={i}>{typeof s === "string" ? s : JSON.stringify(s)}</li>)}</ol>}
            {a.note_hi && <p className="muted">{a.note_hi}</p>}
          </section>
        ))}

      {last && ch.study_prompts?.length ? (
        <section className="card"><h3><T k="study_prompts" /></h3><ol>{ch.study_prompts.map((p, i) => <li key={i}>{p.prompt_hi}</li>)}</ol></section>
      ) : null}

      <ChapterNav prev={prev} next={next} where="bottom" />

      {/* Editorial / provenance notes and sources: collapsed by default, students rarely need them. */}
      {ch.editorial_notes?.length || ch.sources.length ? (
        <details className="card small sources-notes">
          <summary><T k="sources_notes" /></summary>
          {ch.sources.length > 0 && (
            <ul>{ch.sources.map((s, i) => <li key={i}>{s.url ? <a href={s.url} rel="noopener noreferrer" target="_blank">{s.name}</a> : s.name}{s.role && <span className="muted"> — {s.role}</span>}</li>)}</ul>
          )}
          {ch.editorial_notes?.length ? <div className="muted">{ch.editorial_notes.map((n, i) => <p key={i}>{n}</p>)}</div> : null}
        </details>
      ) : null}
      <VerseMenuHost contentId={ch.content_id} />
      <ReadingTracker contentId={ch.content_id} total={ch.verses.length} />
      <LayerLoader contentId={ch.content_id} />
    </div>
  );
}
