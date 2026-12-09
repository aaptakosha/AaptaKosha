import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { adjacentChapters, buildReaderGroups, chapterReviewSummary, showVerseBadge, sthanaTitle, verseReview, verseReviewBadgeFor, type VerseReview, type RegistryEntry, type Verse } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { ReaderControls } from "@/components/reader-controls";
import { ReadingTracker } from "@/components/reading-tracker";
import { ReviewBadge } from "@/components/review-badge";
import { VerseActions } from "@/components/verse-actions";
import { VerseMenuHost } from "@/components/verse-menu";
import { content, titleOf } from "@/lib/content";
import { DEFAULTS, READER_BOOT } from "@/lib/reader-settings";
import { accentClass } from "@/lib/samhita-style";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.list("samhita_chapter").map((e) => ({ id: e.content_id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const e = content.entry(id);
  return { title: e ? `${e.title_hi ?? id}` : id };
}

type ReviewSummary = { review: VerseReview; count: number }[];

function VerseBlock({ v, index, summary }: { v: Verse; index: number; summary: ReviewSummary }) {
  // The chapter head shows per-state counts; a verse repeats only what differs from the majority (and doubtful readings).
  const r = verseReview(v);
  const review = r && showVerseBadge(r, summary) ? verseReviewBadgeFor(r) : undefined;
  // Flags other than a doubtful reading (repeats, numbering) keep the generic editorial-check pill.
  const otherFlags = v.quality_flags?.some((f) => !f.startsWith("reading_doubtful"));
  const hasHead = v.section_hi || v.recitation || otherFlags || v.tier === "important" || review;
  return (
    <article id={v.verse_id} className={`verse verse-${v.kind}`} data-verse-index={index}>
      <div className="verse-margin">
        <a href={`#${v.verse_id}`} className="verse-label">{v.label || "•"}</a>
        {/* One shared menu (VerseMenuHost) handles every verse's button: no per-verse client component. */}
        <span className="verse-menu-anchor">
          <button type="button" className="verse-menu-btn" data-verse-menu={v.verse_id} data-label={v.label || String(index + 1)} aria-haspopup="menu" aria-expanded="false">
            <span aria-hidden="true">⋯</span>
            <span className="sr-only"><T k="verse_actions" /> {v.label || index + 1}</span>
          </button>
        </span>
      </div>
      <div className="verse-body">
        {hasHead ? (
          <header className="verse-head">
            {v.section_hi && <span className="muted small">{v.section_hi}</span>}
            {v.recitation && <span className="pill"><T k="recitation" /></span>}
            {otherFlags && r !== "doubtful" ? <span className="pill warn">⚠ source text needs editorial check</span> : null}
            {v.tier === "important" && <span className="pill">★ महत्त्वपूर्ण श्लोक</span>}
            {review && <ReviewBadge badge={review} />}
          </header>
        ) : null}
        {/* Fixed study order: श्लोक → हिन्दी अनुवाद → व्याख्या → टीका */}
        <p className="sanskrit" lang="sa">{v.sanskrit}</p>
        {(v.padaccheda_sa || v.anvaya_sa || v.shabdartha?.length) && (
          <details className="layer layer-anuvad study-layers">
            <summary className="layer-label">पदच्छेद · अन्वय · शब्दार्थ</summary>
            {v.padaccheda_sa && <p><b>पदच्छेद:</b> <span lang="sa">{v.padaccheda_sa}</span></p>}
            {v.anvaya_sa && <p><b>अन्वय:</b> <span lang="sa">{v.anvaya_sa}</span></p>}
            {v.shabdartha?.length ? (
              <dl className="shabdartha">
                {v.shabdartha.map((w, i) => (
                  <div key={i}><dt lang="sa">{w.pada}</dt><dd lang="hi">{w.artha_hi}</dd></div>
                ))}
              </dl>
            ) : null}
          </details>
        )}
        {v.bhavartha_hi && (
          <div className="layer layer-anuvad"><p className="layer-label">भावार्थ</p><p lang="hi"><b>{v.bhavartha_hi}</b></p></div>
        )}
        {v.anuvad_hi && (
          <div className="layer layer-anuvad"><p className="layer-label"><T k="anuvad" /></p><p lang="hi">{v.anuvad_hi}</p></div>
        )}
        {v.vyakhya_hi && (
          <div className="layer layer-vyakhya"><p className="layer-label"><T k="vyakhya" /></p><p lang="hi">{v.vyakhya_hi}</p></div>
        )}
        {v.vyakhya_en && (
          <div className="layer layer-vyakhya"><p className="layer-label"><T k="vyakhya" /> (English)</p><p lang="en">{v.vyakhya_en}</p></div>
        )}
        {v.tika?.map((tk) => (
          <div key={tk.commentary_id} className="layer layer-tika tika">
            <p className="layer-label">{tk.label_hi}{tk.author && <span className="muted"> · {tk.author}</span>}</p>
            <p lang="hi">{tk.text_hi}</p>
          </div>
        ))}
        <div className="verse-user" data-verse-slot={v.verse_id} />
      </div>
    </article>
  );
}

function ChapterNav({ prev, next, where }: { prev?: RegistryEntry; next?: RegistryEntry; where: "top" | "bottom" }) {
  if (!prev && !next) return null;
  return (
    <nav className={`chapter-nav chapter-nav-${where}`} aria-labelledby={`chapter-nav-${where}`}>
      <h2 id={`chapter-nav-${where}`} className="sr-only"><T k="chapter_nav" /></h2>
      {prev ? (
        <Link href={`/samhita/${prev.content_id}`} className="chapter-nav-link prev" rel="prev">
          <span className="chapter-nav-dir"><span aria-hidden="true">← </span><T k="prev_chapter" /></span>
          {where === "bottom" && <span className="chapter-nav-title" lang="hi">{prev.chapter_no}. {titleOf(prev)}</span>}
        </Link>
      ) : <span />}
      {next ? (
        <Link href={`/samhita/${next.content_id}`} className="chapter-nav-link next" rel="next">
          <span className="chapter-nav-dir"><T k="next_chapter" /><span aria-hidden="true"> →</span></span>
          {where === "bottom" && <span className="chapter-nav-title" lang="hi">{next.chapter_no}. {titleOf(next)}</span>}
        </Link>
      ) : <span />}
    </nav>
  );
}

export default async function ReaderPage({ params }: Params) {
  const { id } = await params;
  if (!content.has(id)) notFound();
  const ch = await content.get(id, "samhita_chapter");
  const groups = buildReaderGroups(ch);
  const { prev, next } = adjacentChapters(ch.content_id, content.list("samhita_chapter"));
  const sthana = sthanaTitle(ch.text_id, ch.section_id);
  const review = chapterReviewSummary(ch.verses);
  const available = {
    shloka: true,
    anuvad: ch.verses.some((v) => v.anuvad_hi),
    vyakhya: ch.verses.some((v) => v.vyakhya_hi || v.vyakhya_en),
    tika: ch.verses.some((v) => v.tika?.length) || groups.some((g) => g.items.some((i) => i.type !== "verse")),
  };
  return (
    <div id="reader" className={`reader ${accentClass(ch.text_id)}`} data-layer={DEFAULTS.layer} data-tint={DEFAULTS.tint} suppressHydrationWarning>
      {/* Applies saved reading settings before first paint (static, trusted string). */}
      <script dangerouslySetInnerHTML={{ __html: READER_BOOT }} />
      <nav className="crumbs"><Link href="/samhita"><T k="samhita_library" /></Link> › <Link href={`/samhita#${ch.text_id}`}>{ch.text_title_hi}</Link> › {sthana?.hi ?? ch.section_title_hi}</nav>
      <header className="reader-head">
        <p className="eyebrow">{ch.text_title_hi} · {sthana?.hi ?? ch.section_title_hi} · {ch.chapter_no}</p>
        <h1>{ch.title_hi}</h1>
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

      {ch.units.length > 0 && (
        <details className="card toc">
          <summary><T k="units" /> ({ch.units.length})</summary>
          <ol>
            {ch.units.map((u) => (
              <li key={u.unit_id}>{u.verse_ids[0] ? <a href={`#${u.verse_ids[0]}`}>{u.title_hi}</a> : u.title_hi}{u.range && <span className="muted small"> ({u.range})</span>}</li>
            ))}
          </ol>
        </details>
      )}

      {ch.range_notes?.length ? (
        <details className="card">
          <summary><T k="range_notes" /></summary>
          {ch.range_notes.map((r, i) => <p key={i}><b>{r.range}</b> — {r.text_hi}</p>)}
        </details>
      ) : null}

      <div className="ms-column">
      {groups.map((g, gi) => (
        <section key={g.unit?.unit_id ?? `g${gi}`} className="unit">
          {g.unit && (
            <header className="unit-head">
              <h2>{g.unit.title_hi}</h2>
              {g.unit.summary_hi && <p className="muted">{g.unit.summary_hi}</p>}
            </header>
          )}
          {g.items.map((item) =>
            item.type === "verse" ? (
              <VerseBlock key={item.verse.verse_id} v={item.verse} index={item.index} summary={review} />
            ) : (
              <div key={item.block.block_id} className="layer layer-tika tika-block">
                <p className="layer-label"><T k="tika" />{item.block.range ? ` (${item.block.range})` : ""}{item.block.title_hi ? ` — ${item.block.title_hi}` : ""}</p>
                {item.block.entries.map((e) => <p key={e.commentary_id} lang="hi"><b>{e.label_hi}:</b> {e.text_hi}</p>)}
              </div>
            ),
          )}
        </section>
      ))}

      {ch.colophon && <p className="sanskrit colophon" lang="sa">{ch.colophon}</p>}
      </div>

      {ch.study_aids?.map((a) => (
        <section key={a.aid_id} className="card">
          <h3>{a.title_hi}</h3>
          {a.columns && a.rows ? (
            <div className="table-wrap"><table><thead><tr>{a.columns.map((c) => <th key={c}>{c}</th>)}</tr></thead><tbody>{a.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody></table></div>
          ) : null}
          {a.steps && <ol>{a.steps.map((s, i) => <li key={i}>{typeof s === "string" ? s : JSON.stringify(s)}</li>)}</ol>}
          {a.note_hi && <p className="muted">{a.note_hi}</p>}
        </section>
      ))}

      {ch.study_prompts?.length ? (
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
      <ReadingTracker contentId={ch.content_id} verseIds={ch.verses.map((v) => v.verse_id)} />
    </div>
  );
}
