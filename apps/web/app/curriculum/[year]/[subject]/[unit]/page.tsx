import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { chapterResources, curriculumPaths, unitOverview, type CurriculumNode } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard, type Chip } from "@/components/cards";
import { ChapterHub } from "@/components/chapter-hub";
import { BestScore } from "@/components/study-stats";
import { content, titleOf } from "@/lib/content";
import { noteExams } from "@aaptakosha/content";
import { curriculumYears, entry, findSubject, findUnit } from "@/lib/curriculum";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export async function generateStaticParams() {
  return (await curriculumYears()).flatMap((y) =>
    y.subjects.flatMap((s) => s.papers.flatMap((p) => p.units.filter((u) => u.live).map((u) => ({ year: String(y.year), subject: s.subject.subject_id, unit: u.node.node_id })))),
  );
}

type Params = { params: Promise<{ year: string; subject: string; unit: string }> };

async function load(p: Awaited<Params["params"]>) {
  const f = await findSubject(p.year, p.subject);
  const hit = f && findUnit(f.s, p.unit);
  return f && hit ? { ...f, ...hit } : undefined;
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const p = await params;
  const f = await load(p);
  const path = `/curriculum/${p.year}/${p.subject}/${p.unit}`;
  if (!f) return pageMeta(path, "Topic");
  const topics = (f.unit.node.children ?? []).map((c) => c.name).filter(Boolean).join("; ");
  return pageMeta(
    path,
    `${f.unit.node.name} · ${f.s.subject.name_en}`,
    describe(`${f.unit.node.name} — ${f.s.subject.name_en}, ${f.y.title.en} (NCISM ${f.unit.node.code}).`, topics ? `Topics: ${topics}.` : "Notes, samhita reading and MCQs for this unit."),
  );
}

function Topics({ nodes }: { nodes: CurriculumNode[] }) {
  return (
    <ul className="ktopics">
      {nodes.map((n) => (
        <li key={n.node_id}>
          <span className="code">{n.code}</span>{" "}{n.name}
          {n.children?.length ? <Topics nodes={n.children} /> : null}
        </li>
      ))}
    </ul>
  );
}

/** Level 4: topic hub for one syllabus unit — Read (syllabus + Samhita chapters) · Notes · Practice. */
export default async function UnitHub({ params }: Params) {
  const p = await params;
  const f = await load(p);
  if (!f) notFound();
  const { y, s, paper, unit } = f;
  const r = chapterResources(unit.node, entry, noteExams);
  const examNotes = [...new Set([...r.written, ...r.noteMcqs])].map(entry).filter((e) => !!e);
  const notes = r.notes.map(entry).filter((e) => !!e);
  const supportingNotes = (r.supportingNotes ?? []).map(entry).filter((e) => !!e);
  const samhita = r.samhita.map(entry).filter((e) => !!e);
  const dravyaSets = r.dravya.map(entry).filter((e) => !!e);
  const sets = r.quizzes.map(entry).filter((e) => !!e);
  const allNotes = [...notes, ...supportingNotes];
  const docs = await Promise.all(allNotes.map((e) => (e.kind === "study_note" ? content.get(e.content_id, "study_note") : undefined)));
  const status = new Map(allNotes.map((e, i) => [e.content_id, docs[i]?.review_status]));
  const noteLink = (e: (typeof allNotes)[number]) => {
    const st = status.get(e.content_id);
    return (
      <li key={e.content_id}>
        <Link href={`/study/${e.content_id}`} prefetch={false}>
          <span lang="hi">{titleOf(e)}</span>
          <span className="muted">{st === "source_checked" ? <Bi en="Source-checked" hi="स्रोत-जाँचा" /> : st === "expert_reviewed" ? <Bi en="Expert-reviewed" hi="विशेषज्ञ-समीक्षित" /> : st === "ai_drafted" ? <Bi en="AI-drafted" hi="AI-ड्राफ़्ट" /> : null}</span>
        </Link>
      </li>
    );
  };

  // Real unit overview for the Read tab, condensed from the first linked note that yields one.
  let overview: ReturnType<typeof unitOverview>;
  let overviewNoteId: string | undefined;
  for (let i = 0; i < notes.length && !overview; i++) {
    const body = (docs[i] as { body_md?: string } | undefined)?.body_md;
    const o = unitOverview(body);
    const noteEntry = notes[i];
    if (o && noteEntry && (o.summary.length || o.objectives.length || o.terms.length)) { overview = o; overviewNoteId = noteEntry.content_id; }
  }
  const hourParts = [
    unit.node.lecture_hours ? `${unit.node.lecture_hours} lecture` : "",
    unit.node.non_lecture_hours ? `${unit.node.non_lecture_hours} non-lecture` : "",
  ].filter(Boolean);
  const ncismLine = [
    paper.label.en,
    `Unit ${unit.node.code}`,
    unit.node.term ? `Term ${unit.node.term}` : "",
    unit.node.marks ? `${unit.node.marks} marks` : "",
    hourParts.length ? `${hourParts.join(" + ")} hours` : "",
  ].filter(Boolean).join(" · ");

  const read = (
    <div className="stack">
      {samhita.length > 0 && (
        <ul className="hub-list">
          {samhita.map((e) => (
            <li key={e.content_id}>
              <Link href={`/samhita/${e.content_id}`} prefetch={false}><span lang="hi">📖 {titleOf(e)}</span></Link>
            </li>
          ))}
        </ul>
      )}
      {dravyaSets.length > 0 && (
        <>
          <h3 className="section-title"><Bi en="Dravya" hi="द्रव्य" /></h3>
          <ul className="hub-list">
            {dravyaSets.map((e) => (
              <li key={e.content_id}>
                <Link href="/dravya" prefetch={false}>
                  <span>🌿 {titleOf(e)}</span>
                  <span className="muted"><Bi en="rasa, guna, virya, vipaka and karma for each drug" hi="प्रत्येक द्रव्य का रस, गुण, वीर्य, विपाक और कर्म" /></span>
                </Link>
              </li>
            ))}
          </ul>
        </>
      )}
      {overview && (
        <section className="card">
          <h3 className="section-title"><Bi en="Unit overview" hi="इकाई अवलोकन" /></h3>
          <p className="muted small">{ncismLine}</p>
          {overview.summary.length > 0 && (
            <ul>
              {overview.summary.map((line, i) => <li key={`s${i}`}>{line}</li>)}
            </ul>
          )}
          {overview.objectives.length > 0 && (
            <>
              <p><strong><Bi en="Learning objectives" hi="अधिगम उद्देश्य" /></strong></p>
              <ul>
                {overview.objectives.map((line, i) => <li key={`o${i}`}>{line}</li>)}
              </ul>
            </>
          )}
          {overview.terms.length > 0 && (
            <>
              <p><strong><Bi en="Key Sanskrit terms" hi="मुख्य संस्कृत पद" /></strong></p>
              <ul>
                {overview.terms.map((line, i) => <li key={`t${i}`}>{line}</li>)}
              </ul>
            </>
          )}
          {unit.node.children?.length ? (
            <>
              <p><strong><Bi en="Syllabus topics" hi="पाठ्यक्रम विषय" /></strong></p>
              <Topics nodes={unit.node.children} />
            </>
          ) : null}
          {overviewNoteId && (
            <p className="muted small">
              <Link href={`/study/${overviewNoteId}`} prefetch={false}>
                <Bi en="Read the full note" hi="पूरा नोट पढ़ें" /> →
              </Link>
            </p>
          )}
        </section>
      )}
      {!overview && (
        <section className="card">
          <h3 className="section-title"><Bi en="Syllabus" hi="पाठ्यक्रम" /></h3>
          <p className="muted small"><span className="code">{paper.code}.{unit.node.code}</span>{" · "}{unit.node.name}</p>
          {unit.node.children?.length ? <Topics nodes={unit.node.children} /> : <p className="muted small"><Bi en="No sub-topics listed." hi="उप-विषय सूचीबद्ध नहीं।" /></p>}
        </section>
      )}
    </div>
  );

  const notesPanel = notes.length || supportingNotes.length ? (
    <div className="stack">
      {notes.length ? <ul className="hub-list">{notes.map((e) => noteLink(e))}</ul> : null}
      {supportingNotes.length ? (
        <section>
          <h3 className="section-title"><Bi en="Supporting reading" hi="सहायक पाठ" /></h3>
          <ul className="hub-list">{supportingNotes.map((e) => noteLink(e))}</ul>
        </section>
      ) : null}
    </div>
  ) : (
    <p className="hub-empty"><Bi en="Notes for this unit are coming soon." hi="इस इकाई के नोट्स जल्द आ रहे हैं।" /></p>
  );

  const examPractice = examNotes.length ? (
    <ul className="hub-list">
      {examNotes.map((e) => (
        <li key={e.content_id}>
          <Link href={`/study/${e.content_id}/exam`} prefetch={false}>
            <span lang="hi">📝 {titleOf(e)}</span>
            <span className="muted"><Bi en={`SAQ / LAQ / Viva${noteExams[e.content_id]?.mcq ? ` · ${noteExams[e.content_id]!.mcq} MCQs` : ""}`} hi={`लघु/दीर्घ प्रश्न · मौखिक${noteExams[e.content_id]?.mcq ? ` · ${noteExams[e.content_id]!.mcq} MCQ` : ""}`} /></span>
          </Link>
        </li>
      ))}
    </ul>
  ) : null;

  const practice = sets.length ? (
    <div className="stack">
    {examPractice}
    <CardGrid>
      {sets.map((e) => (
        <CollectionCard key={e.content_id} href={`/practice/${e.content_id}`} sa={titleOf(e)} chips={e.question_count ? [chips.mcq(e.question_count)] : []} extra={<BestScore scope={{ assessments: [e.content_id] }} />} />
      ))}
    </CardGrid>
    </div>
  ) : examPractice ?? (
    <p className="hub-empty"><Bi en="MCQs for this unit are coming soon." hi="इस इकाई के MCQ जल्द आ रहे हैं।" /></p>
  );

  const cover: Chip[] = [];
  if (unit.notes) cover.push(chips.notes(unit.notes));
  if (unit.mcq) cover.push(chips.mcq(unit.mcq));
  if (unit.topics) cover.push(chips.topics(unit.topics));
  return (
    <div className="stack">
      <Breadcrumbs
        items={[
          { label: { en: "Curriculum", hi: "पाठ्यक्रम" }, href: "/curriculum" },
          { label: { en: y.short.en, hi: y.short.hi }, href: curriculumPaths.year(y.year) },
          { label: { en: s.subject.name_en, hi: s.subject.name_hi ?? s.subject.name_en }, href: curriculumPaths.subject(y.year, s.subject.subject_id) },
          { label: { en: `${paper.label.en} · Unit ${unit.node.code}`, hi: `${paper.label.hi} · इकाई ${unit.node.code}` } },
        ]}
      />
      <CoverCard
        eyebrow={<><Bi en={s.subject.name_en} hi={s.subject.name_hi ?? s.subject.name_en} /> · <Bi en={paper.label.en} hi={paper.label.hi} /> · {unit.node.code}</>}
        sa={unit.node.name}
        meta={[unit.node.term ? `Term ${unit.node.term}` : "", unit.node.marks ? `${unit.node.marks} marks` : ""].filter(Boolean).join(" · ")}
        chips={cover}
        progressIds={samhita.length ? samhita.map((e) => e.content_id) : undefined}
      />
      <ChapterHub read={read} notes={notesPanel} practice={practice} counts={{ notes: notes.length, practice: unit.mcq }} />
    </div>
  );
}
