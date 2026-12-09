import Link from "next/link";
import { Bi } from "@/components/bi";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { noteReviewBadge, type CurriculumNode, type NoteReviewStatus } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { ReviewBadge } from "@/components/review-badge";
import { content, hrefFor, titleOf } from "@/lib/content";

export const dynamicParams = false;

export async function generateStaticParams() {
  const curricula = await content.getMany("curriculum");
  return curricula.flatMap((c) => c.subjects.map((s) => ({ year: String(c.year), subject: s.subject_id })));
}

type Params = { params: Promise<{ year: string; subject: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { subject } = await params;
  return { title: subject };
}

function Node({ n }: { n: CurriculumNode }) {
  const links = (n.content_ids ?? []).map((id) => content.entry(id)).filter((e) => !!e);
  return (
    <li className={`node node-${n.node_type}`}>
      <div className="node-row">
        <span className="node-code">{n.code}</span>
        <span className="node-name">{n.name}</span>
        {n.term ? <span className="pill"><T k="term" /> {n.term}</span> : null}
        {n.marks ? <span className="pill">{n.marks} marks</span> : null}
      </div>
      {links.length > 0 && (
        <div className="node-links">
          {links.map((e) => {
            const href = hrefFor(e);
            return href ? <Link key={e.content_id} href={href} className="chip">{e.kind === "assessment" ? "✅ " : "📖 "}{titleOf(e)}</Link> : null;
          })}
        </div>
      )}
      {n.children?.length ? <ul>{n.children.map((c) => <Node key={c.node_id} n={c} />)}</ul> : null}
    </li>
  );
}

export default async function SubjectPage({ params }: Params) {
  const { year, subject } = await params;
  const curricula = await content.getMany("curriculum");
  const c = curricula.find((x) => String(x.year) === year);
  const s = c?.subjects.find((x) => x.subject_id === subject);
  if (!c || !s) notFound();
  const notes = content.listBySubject(subject).filter((e) => e.kind === "study_note" || e.kind === "study_module");
  // Review state of each note, read at build time (static page; no client JS).
  const docs = await Promise.all(notes.map((e) => (e.kind === "study_note" ? content.get(e.content_id, "study_note") : undefined)));
  const reviewed = notes.map((e, i) => ({ e, note: docs[i] }));
  const states = new Set(reviewed.map((r) => r.note?.review_status).filter((x): x is NoteReviewStatus => !!x));
  return (
    <div className="stack">
      <nav className="crumbs"><Link href="/curriculum"><T k="curriculum_title" /></Link> › {c.title_en}</nav>
      <h1><Bi hi={s.name_hi ?? s.name_en} en={s.name_en} /></h1>
      <p className="muted">{s.name_hi && <><Bi hi={s.name_en} en={s.name_hi} /> · </>}{s.subject_id}</p>
      <section className="card">
        <ul className="tree">{s.nodes.map((n) => <Node key={n.node_id} n={n} />)}</ul>
        {s.nodes.length === 0 && <p className="muted"><T k="no_content_yet" /></p>}
      </section>
      {notes.length > 0 && (
        <section className="card">
          <h2 className="section-title"><T k="study_notes" /></h2>
          {states.size > 1 && (
            /* CSS-only filter (radio + :has), see globals.css .review-filter */
            <fieldset className="review-filter">
              <legend className="sr-only"><T k="review_status_title" /></legend>
              <label><input type="radio" name="review-filter" value="all" defaultChecked /> <T k="review_filter_all" /></label>
              {(["source_checked", "ai_drafted", "expert_reviewed"] as const).filter((st) => states.has(st)).map((st) => (
                <label key={st}><input type="radio" name="review-filter" value={st} /> <T k={noteReviewBadge({ review_status: st }).label} /></label>
              ))}
            </fieldset>
          )}
          <ul className="list review-list">
            {reviewed.map(({ e, note }) => (
              <li key={e.content_id} data-review={note?.review_status ?? "none"}>
                <Link href={`/study/${e.content_id}`}>{titleOf(e)}</Link>
                {note && <> <ReviewBadge badge={noteReviewBadge(note)} compact /></>}
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
