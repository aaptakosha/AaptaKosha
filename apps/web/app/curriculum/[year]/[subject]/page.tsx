import Link from "next/link";
import { Bi } from "@/components/bi";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import type { CurriculumNode } from "@aaptakosha/core";
import { T } from "@/components/providers";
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
          <ul className="list">{notes.map((e) => <li key={e.content_id}><Link href={`/study/${e.content_id}`}>{titleOf(e)}</Link></li>)}</ul>
        </section>
      )}
    </div>
  );
}
