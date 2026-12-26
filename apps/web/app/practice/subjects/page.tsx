import type { Metadata } from "next";
import { subjectName, subjectYearMap } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, chips, type Chip } from "@/components/cards";
import { SubjectPracticeCards, type SubjectCardData } from "@/components/year-order";
import { content } from "@/lib/content";
import { practiceOverview } from "@/lib/practice";

export const metadata: Metadata = { title: "Subject-wise practice", description: "MCQ practice by BAMS subject: Padartha Vijnanam, Kriya Sharir, Rachana Sharir, Dravyaguna, Rasashastra and more, with answers and explanations.", alternates: { canonical: "/practice/subjects" } };

/** Subject-wise practice, opening on the reader's own year: its subjects come first. */
export default async function SubjectsPractice() {
  const o = await practiceOverview();
  const yearOf = Object.fromEntries(subjectYearMap(await content.getMany("curriculum")));
  const subjects: SubjectCardData[] = o.subjects.map((s) => {
    const mcq = s.sets.reduce((a, e) => a + (e.question_count ?? 0), 0);
    const c: Chip[] = [chips.mcq(mcq), chips.sets(s.sets.length)];
    return { id: s.id, number: s.id.replace(/^AyUG-/, ""), sa: subjectName(s.id, "hi"), en: subjectName(s.id, "en"), chips: c };
  });
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "Subject-wise", hi: "विषयानुसार" } }]} />
      <h1><Bi en="Subject-wise practice" hi="विषयानुसार अभ्यास" /></h1>
      <SubjectPracticeCards subjects={subjects} yearOf={yearOf} />
    </div>
  );
}
