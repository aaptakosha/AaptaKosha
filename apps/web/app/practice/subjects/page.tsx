import type { Metadata } from "next";
import { subjectName } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { practiceOverview } from "@/lib/practice";

export const metadata: Metadata = { title: "Subject-wise practice", description: "MCQ practice by BAMS subject: Padartha Vijnanam, Kriya Sharir, Rachana Sharir, Dravyaguna, Rasashastra and more, with answers and explanations.", alternates: { canonical: "/practice/subjects" } };

export default async function SubjectsPractice() {
  const o = await practiceOverview();
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "Subject-wise", hi: "विषयानुसार" } }]} />
      <h1><Bi en="Subject-wise practice" hi="विषयानुसार अभ्यास" /></h1>
      <CardGrid>
        {o.subjects.map((s) => {
          const mcq = s.sets.reduce((a, e) => a + (e.question_count ?? 0), 0);
          return (
            <CollectionCard key={s.id} href={`/practice/subject/${s.id}`} number={s.id.replace(/^AyUG-/, "")} sa={subjectName(s.id, "hi")} en={subjectName(s.id, "en")} chips={[chips.mcq(mcq), chips.sets(s.sets.length)]} extra={<BestScore scope={{ subject: s.id }} />} />
          );
        })}
      </CardGrid>
    </div>
  );
}
