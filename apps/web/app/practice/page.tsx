import type { Metadata } from "next";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard, type Chip } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { content } from "@/lib/content";
import { practiceOverview } from "@/lib/practice";
import { MOCK_TEST } from "@aaptakosha/core";

export const metadata: Metadata = { title: "MCQ practice", description: "Free BAMS MCQ practice: samhita-wise and subject-wise sets, P-NET (AIAPGET) previous-year papers and timed mock tests, every question with an explanation.", alternates: { canonical: "/practice" } };

/** Level 1: practice sections as cards. */
export default async function PracticePage() {
  const o = await practiceOverview();
  const bank = content.list("assessment").reduce((a, e) => a + (e.question_count ?? 0), 0);
  const cover: Chip[] = [chips.mcq(bank), chips.sets(content.list("assessment").length)];
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Practice", hi: "अभ्यास" } }]} />
      <CoverCard eyebrow={<Bi en="MCQ practice" hi="MCQ अभ्यास" />} sa="अभ्यास" en="Practice" chips={cover} tagline={{ en: "Pick a way to practise. Your best score shows on each card.", hi: "अभ्यास का तरीका चुनें। हर कार्ड पर आपका सर्वश्रेष्ठ अंक दिखता है।" }} />
      <CardGrid>
        <CollectionCard href="/practice/subjects" number="1" sa="विषयानुसार" en="Subject-wise" sub={{ en: `${o.subjects.length} subjects`, hi: `${o.subjects.length} विषय` }} chips={[chips.mcq(o.subjectMcq)]} />
        <CollectionCard href="/practice/samhita" number="2" sa="संहितानुसार" en="Samhita-wise" sub={{ en: `${o.samhitaChapters} chapters with MCQs`, hi: `MCQ वाले ${o.samhitaChapters} अध्याय` }} chips={[chips.mcq(o.samhitaMcq)]} />
        <CollectionCard href="/practice/aiapget" number="3" sa="P-NET (AIAPGET) पूर्व-प्रश्न" en="P-NET (AIAPGET) previous years" sub={{ en: o.aiapget.map((y) => y.year).join(" · "), hi: o.aiapget.map((y) => y.year).join(" · ") }} chips={[chips.mcq(o.aiapgetMcq), { label: { en: "Official NTA", hi: "आधिकारिक NTA" } }]} />
        <CollectionCard href="/mock" number="4" sa="समयबद्ध मॉक टेस्ट" en="Timed mock test" sub={{ en: `${o.mockSize} questions · ${MOCK_TEST.secondsPerQuestion} s each`, hi: `${o.mockSize} प्रश्न · ${MOCK_TEST.secondsPerQuestion} सेकंड प्रति प्रश्न` }} chips={[{ label: { en: "Timed", hi: "समयबद्ध" }, tone: "accent" }]} extra={<BestScore scope={{ mock: true }} />} />
        <CollectionCard href="/flashcards" number="5" sa="फ़्लैशकार्ड" en="Flashcards" sub={{ en: "Spaced repetition decks by subject", hi: "विषयवार अन्तराल-पुनरावृत्ति डेक" }} chips={[{ label: { en: "SM-2", hi: "SM-2" } }]} />
      </CardGrid>
      <span id="aiapget-pyq" />
    </div>
  );
}
