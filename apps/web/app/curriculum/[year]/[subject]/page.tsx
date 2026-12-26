import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard, type Chip } from "@/components/cards";
import { curriculumYears, findSubject } from "@/lib/curriculum";
import { curriculumPaths } from "@aaptakosha/core";
import { titleOf } from "@/lib/content";
import { notesBySubject } from "@/lib/notes";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export async function generateStaticParams() {
  // Subjects with nothing linked yet (all of Year 3) have no page: their card is "Coming soon".
  return (await curriculumYears()).flatMap((y) => y.subjects.filter((s) => s.live).map((s) => ({ year: String(y.year), subject: s.subject.subject_id })));
}

type Params = { params: Promise<{ year: string; subject: string }> };

/**
 * The paper's own NCISM name when the curriculum gives it one. A name that says no more than the
 * ordinal ("Paper I", "Paper 2") is treated as unnamed and the index label is used instead.
 * Hindi has no paper name, so it keeps the ordinal label either way.
 */
function paperHeading(p: { name: string; label: { en: string } }): string {
  const name = p.name?.trim();
  return name && !/^paper\s*[ivx\d]+$/i.test(name) ? name : p.label.en;
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { year, subject } = await params;
  const f = await findSubject(year, subject);
  const name = f?.s.subject.name_en ?? subject;
  return pageMeta(`/curriculum/${year}/${subject}`, name, describe(`${name}${f?.s.subject.name_hi ? ` (${f.s.subject.name_hi})` : ""}, ${f?.y.title.en ?? "BAMS"} (NCISM): ${f ? `${f.s.papers.length} paper${f.s.papers.length === 1 ? "" : "s"}, ${f.s.units} units` : "units"} with study notes, samhita reading and MCQ practice.`));
}

/** Level 3: a subject → its papers, each a group of unit cards (topic hubs). */
export default async function SubjectPage({ params }: Params) {
  const { year, subject } = await params;
  const f = await findSubject(year, subject);
  if (!f) notFound();
  const { y, s } = f;
  const study = (await notesBySubject()).find((g) => g.subject === s.subject.subject_id);
  const cover: Chip[] = [chips.papers(s.papers.length), chips.units(s.liveUnits, s.units)];
  if (s.notes) cover.push(chips.notes(s.notes));
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Curriculum", hi: "पाठ्यक्रम" }, href: "/curriculum" }, { label: { en: y.short.en, hi: y.short.hi }, href: curriculumPaths.year(y.year) }, { label: { en: s.subject.name_en, hi: s.subject.name_hi ?? s.subject.name_en } }]} />
      <CoverCard
        eyebrow={<>{s.subject.subject_id} · <Bi en={y.title.en} hi={y.title.hi} /></>}
        sa={s.subject.name_hi ?? s.subject.name_en}
        en={s.subject.name_en}
        chips={cover}
        actions={
          <>
            {s.mcq ? <Link className="btn" href={`/practice/subject/${s.subject.subject_id}`} prefetch={false}><Bi en={`Practise ${s.mcq} MCQs`} hi={`${s.mcq} MCQ अभ्यास`} /></Link> : null}
            <Link className="btn btn-ghost" href={`/notes/${s.subject.subject_id}`} prefetch={false}><Bi en="All notes" hi="सभी नोट्स" /></Link>
          </>
        }
      />
      {s.papers.map((p) => (
        <section key={p.code} className="kgroup">
          <div className="kgroup-head">
            {/* Paper heading: the curriculum's own name for the paper, ordinal only as a fallback. */}
            <h2><Bi en={paperHeading(p)} hi={p.label.hi} /></h2>
            <span className="muted"><Bi en={`${p.units.length} units`} hi={`${p.units.length} इकाइयाँ`} /></span>
          </div>
          <CardGrid>
            {p.units.map((u) => {
              const c: Chip[] = [];
              if (u.notes) c.push(chips.notes(u.notes));
              if (u.mcq) c.push(chips.mcq(u.mcq));
              if (u.dravya) c.push(chips.dravya(u.dravya));
              if (u.topics) c.push(chips.topics(u.topics));
              const meta = [u.node.term ? `Term ${u.node.term}` : "", u.node.marks ? `${u.node.marks} marks` : ""].filter(Boolean).join(" · ");
              return (
                <CollectionCard
                  key={u.node.node_id}
                  href={u.live ? curriculumPaths.unit(y.year, s.subject.subject_id, u.node.node_id) : undefined}
                  number={`${p.code}.${u.node.code}`}
                  sa={u.node.name}
                  meta={meta}
                  chips={c}
                />
              );
            })}
          </CardGrid>
        </section>
      ))}
      {study && study.items.length > 0 && (
        <section className="kgroup">
          <div className="kgroup-head">
            <h2><Bi en="Study notes and chapter guides" hi="अध्ययन नोट्स और अध्याय मार्गदर्शिका" /></h2>
            <span className="muted"><Bi en={`${study.items.length} pages`} hi={`${study.items.length} पृष्ठ`} /></span>
          </div>
          {/* The subject page linked only to its unit hubs; these are the study pages themselves. */}
          <div className="verse-actions-row">
            {study.items.slice(0, 12).map((e) => (
              <Link key={e.content_id} className="btn btn-ghost" href={`/study/${e.content_id}`} prefetch={false}>{titleOf(e) || e.content_id}</Link>
            ))}
            {study.items.length > 12 && <Link className="btn btn-ghost" href={`/notes/${s.subject.subject_id}`} prefetch={false}><Bi en="All notes →" hi="सभी नोट्स →" /></Link>}
          </div>
        </section>
      )}
    </div>
  );
}
