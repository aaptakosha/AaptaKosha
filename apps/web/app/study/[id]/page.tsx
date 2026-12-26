import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { curriculumVersesInOrder, noteReviewBadge } from "@aaptakosha/core";
import { Markdown } from "@/components/markdown";
import { T } from "@/components/providers";
import { ReadingTracker } from "@/components/reading-tracker";
import { ReviewBadge } from "@/components/review-badge";
import { VerseActions } from "@/components/verse-actions";
import { content, titleOf } from "@/lib/content";
import { noteExams } from "@aaptakosha/content";
import { describe, noteHeading, noteSummary, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

const KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

type Entry = NonNullable<ReturnType<typeof content.entry>>;

/**
 * The other study pages of the same subject, in curriculum order, so a reader who finishes a chapter
 * has somewhere to go. Before this, a study page linked to no other study page at all: the only links
 * out were to the samhita reader and to practice.
 */
function siblingsOf(id: string): { prev?: Entry; next?: Entry } {
  const entry = content.entry(id);
  const subject = entry?.subject_ids?.[0];
  if (!subject) return {};
  const peers = content.registry.entries
    .filter((e) => KINDS.has(e.kind) && e.subject_ids?.[0] === subject)
    .sort((a, b) => (a.order ?? 0) - (b.order ?? 0) || a.content_id.localeCompare(b.content_id));
  const i = peers.findIndex((e) => e.content_id === id);
  if (i < 0) return {};
  return { prev: peers[i - 1], next: peers[i + 1] };
}

function StudySiblings({ prev, next }: { prev?: Entry; next?: Entry }) {
  if (!prev && !next) return null;
  return (
    <nav className="verse-actions-row" aria-label="More in this subject">
      {prev && <Link className="btn btn-ghost" href={`/study/${prev.content_id}`}>← {titleOf(prev) || prev.content_id}</Link>}
      {next && <Link className="btn btn-ghost" href={`/study/${next.content_id}`}>{titleOf(next) || next.content_id} →</Link>}
    </nav>
  );
}

export function generateStaticParams() {
  return content.registry.entries.filter((e) => KINDS.has(e.kind)).map((e) => ({ id: e.content_id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const entry = content.entry(id);
  const title = titleOf(entry) || id;
  if (!entry || !KINDS.has(entry.kind)) return pageMeta(`/study/${id}`, title);
  const doc = await content.get(id);
  if (doc.kind === "study_note") {
    return pageMeta(`/study/${id}`, title, describe(noteHeading(doc.body_md) ?? doc.title, "—", noteSummary(doc.body_md)));
  }
  if (doc.kind === "study_module") return pageMeta(`/study/${id}`, title, describe(doc.title_hi, doc.subtitle_hi, "— study module with flashcards and MCQ practice on AaptaKosha."));
  if (doc.kind === "curriculum_chapter") return pageMeta(`/study/${id}`, title, describe(`${doc.title_en} (${doc.chapter_code}):`, doc.scope_note ?? "NCISM BAMS curriculum chapter with its shlokas in order, linked to the samhita reader."));
  return pageMeta(`/study/${id}`, title);
}

export default async function StudyPage({ params }: Params) {
  const { id } = await params;
  const entry = content.entry(id);
  if (!entry || !KINDS.has(entry.kind)) notFound();
  const sib = siblingsOf(id);
  const doc = await content.get(id);

  if (doc.kind === "study_note") {
    return (
      <div className="reader">
        <div className="review-row"><ReviewBadge badge={noteReviewBadge(doc)} /></div>
        <VerseActions contentId={id} label={doc.title} />
        <Markdown source={doc.body_md} />
        {doc.related && (
          <section className="verse-actions-row">
            {doc.related.samhita && <Link className="btn" href={`/samhita/${doc.related.samhita}`}>📜 {titleOf(content.entry(doc.related.samhita)) || doc.related.samhita}</Link>}
            {doc.related.assessment && <Link className="btn" href={`/practice/${doc.related.assessment}`}>✅ <T k="nav_practice" /></Link>}
            {doc.related.dravya && <Link className="btn btn-ghost" href="/dravya">🌿 <T k="dravya_title" /></Link>}
          </section>
        )}
        {noteExams[id] && <section className="verse-actions-row"><Link className="btn" href={`/study/${id}/exam`}>📝 SAQ / LAQ / Viva{noteExams[id].mcq ? ` · MCQ ${noteExams[id].mcq}` : ""}</Link></section>}
        <StudySiblings {...sib} />
        <ReadingTracker contentId={id} verseIds={[]} />
      </div>
    );
  }

  if (doc.kind === "study_module") {
    return (
      <div className="reader stack">
        <header className="reader-head">
          <p className="eyebrow">{doc.subtitle_hi}</p>
          <h1>{doc.title_hi}</h1>
          {doc.terminology_note_hi && <p className="muted">{doc.terminology_note_hi}</p>}
          <VerseActions contentId={id} label={doc.title_hi} />
        </header>
        <section className="card">
          <h2 className="section-title">Quick revision</h2>
          <dl className="qr">{doc.quick_revision.map((q) => <div key={q.term}><dt>{q.term}</dt><dd>{q.meaning}</dd></div>)}</dl>
        </section>
        {doc.tables.map((tb) => (
          <section key={tb.title} className="card">
            <h3>{tb.title}</h3>
            <div className="table-wrap"><table><thead><tr>{tb.headers.map((h) => <th key={h}>{h}</th>)}</tr></thead><tbody>{tb.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody></table></div>
          </section>
        ))}
        {doc.exam_zone && (
          <section className="card">
            <h2 className="section-title"><T k="exam_focus" /></h2>
            {Object.entries(doc.exam_zone).map(([k, qs]) => (
              <div key={k}><h3>{k.toUpperCase()}</h3><ol>{qs.map((q) => <li key={q}>{q}</li>)}</ol></div>
            ))}
          </section>
        )}
        {doc.active_recall && <section className="card"><h3>Active recall</h3><ul>{doc.active_recall.map((q) => <li key={q}>{q}</li>)}</ul></section>}
        <section className="verse-actions-row">
          {doc.related?.deck && <Link className="btn" href={`/flashcards?deck=${doc.related.deck}`}>🃏 <T k="nav_flashcards" /></Link>}
          {doc.related?.assessment && <Link className="btn" href={`/practice/${doc.related.assessment}`}>✅ <T k="nav_practice" /></Link>}
          {doc.related?.note && <Link className="btn btn-ghost" href={`/study/${doc.related.note}`}>📖 <T k="study_notes" /></Link>}
        </section>
        <StudySiblings {...sib} />
        <ReadingTracker contentId={id} verseIds={[]} />
      </div>
    );
  }

  if (doc.kind !== "curriculum_chapter") notFound();
  const verses = curriculumVersesInOrder(doc);
  const samhita = doc.samhita_ref && content.has(doc.samhita_ref) ? doc.samhita_ref : undefined;
  return (
    <div className="reader">
      <header className="reader-head">
        <p className="eyebrow">{doc.subject_id} · {doc.text} · {doc.chapter_code}</p>
        <h1>{doc.title_en}</h1>
        {doc.scope_note && <p className="muted">{doc.scope_note}</p>}
        {samhita && <Link className="btn btn-small" href={`/samhita/${samhita}`}>📜 Hindi anuvad · vyakhya · tika →</Link>}
        <VerseActions contentId={id} label={doc.title_en} />
      </header>
      <section className="card"><h2 className="section-title"><T k="learning_outcomes" /></h2><ul>{doc.learning_outcomes.map((x) => <li key={x}>{x}</li>)}</ul></section>
      {doc.sections.map((s) => (
        <section key={s.section_id} className="card">
          <h3>{s.title}{s.verse_range && <span className="muted small"> ({s.verse_range})</span>}</h3>
          {s.paragraphs?.map((p, i) => <p key={i}>{p}</p>)}
          {s.focus && <p className="muted">{s.focus}</p>}
        </section>
      ))}
      <section className="unit">
        {verses.map((v, i) => (
          <article key={v.verse_id} id={v.verse_id} className="verse" data-verse-index={i}>
            <header className="verse-head"><span className="verse-label">{v.label}</span></header>
            <p className="sanskrit" lang="sa">{v.sanskrit}</p>
            {v.meaning_en && <div className="layer"><p className="layer-label"><T k="meaning" /></p><p lang="en">{v.meaning_en}</p></div>}
            {v.note && <p className="muted small">{v.note}</p>}
            <VerseActions contentId={id} verseId={v.verse_id} label={v.label} />
          </article>
        ))}
      </section>
      <section className="card"><h2 className="section-title"><T k="key_terms" /></h2><p className="terms">{doc.key_terms.map((k) => <span key={k} className="chip">{k}</span>)}</p></section>
      <section className="card"><h2 className="section-title"><T k="exam_focus" /></h2><ul>{doc.exam_focus.map((x) => <li key={x}>{x}</li>)}</ul></section>
      <StudySiblings {...sib} />
      <ReadingTracker contentId={id} verseIds={verses.map((v) => v.verse_id)} />
    </div>
  );
}
