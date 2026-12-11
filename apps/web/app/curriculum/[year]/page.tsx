import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard, type Chip } from "@/components/cards";
import { curriculumYears } from "@/lib/curriculum";
import { curriculumPaths } from "@aaptakosha/core";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export async function generateStaticParams() {
  return (await curriculumYears()).filter((y) => y.curriculum).map((y) => ({ year: String(y.year) }));
}

type Params = { params: Promise<{ year: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { year } = await params;
  const y = (await curriculumYears()).find((x) => String(x.year) === year);
  const name = y?.title.en ?? "Curriculum";
  return pageMeta(`/curriculum/${year}`, name, describe(`${name} BAMS (NCISM): ${y ? y.subjects.map((s) => s.subject.name_en).join(", ") : "subjects"} — papers, units, notes and MCQ practice.`));
}

/** Level 2: one professional year → its subject cards. */
export default async function CurriculumYearPage({ params }: Params) {
  const { year } = await params;
  const y = (await curriculumYears()).find((x) => String(x.year) === year);
  if (!y?.curriculum) notFound();
  const units = y.subjects.reduce((a, s) => a + s.units, 0);
  const cover: Chip[] = [{ label: { en: `${y.subjects.length} subjects`, hi: `${y.subjects.length} विषय` } }, { label: { en: `${units} units`, hi: `${units} इकाइयाँ` } }];
  if (!y.live) cover.push(chips.soon());
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Curriculum", hi: "पाठ्यक्रम" }, href: "/curriculum" }, { label: { en: y.short.en, hi: y.short.hi } }]} />
      <CoverCard eyebrow={<Bi en={`NCISM ${y.curriculum.version}`} hi={`NCISM ${y.curriculum.version}`} />} sa={y.title.hi} en={y.title.en} chips={cover}>
        {!y.live && (
          <p className="kcover-intro muted">
            <Bi en="The syllabus for this year is mapped, but notes, Samhita links and MCQs are not written yet. Subjects open as their content arrives." hi="इस वर्ष का पाठ्यक्रम दर्ज है, पर नोट्स, संहिता-लिंक और MCQ अभी लिखे नहीं गए। सामग्री आते ही विषय खुलेंगे।" />
          </p>
        )}
      </CoverCard>
      <CardGrid>
        {y.subjects.map((s) => {
          const c: Chip[] = [chips.papers(s.papers.length), chips.units(s.liveUnits, s.units)];
          if (s.notes) c.push(chips.notes(s.notes));
          else if (s.mcq) c.push(chips.mcq(s.mcq));
          return (
            <CollectionCard
              key={s.subject.subject_id}
              href={s.live ? curriculumPaths.subject(y.year, s.subject.subject_id) : undefined}
              number={s.subject.subject_id.replace(/^AyUG-/, "")}
              sa={s.subject.name_hi ?? s.subject.name_en}
              en={s.subject.name_en}
              chips={c}
            />
          );
        })}
      </CardGrid>
    </div>
  );
}
