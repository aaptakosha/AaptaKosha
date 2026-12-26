import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { aiapgetYears, assemblePapers, isPyqEntry } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { content } from "@/lib/content";
import { pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return aiapgetYears(content.list("assessment")).map((y) => ({ year: String(y.year) }));
}

type Params = { params: Promise<{ year: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { year } = await params;
  return pageMeta(`/practice/aiapget/${year}`, `P-NET (AIAPGET) ${year}`, `P-NET (AIAPGET) ${year} Ayurveda previous-year questions from the official NTA paper: the full timed paper and each part, with answer keys and explanations.`);
}

/** One AIAPGET year: the full timed paper, then each part. */
export default async function AiapgetYear({ params }: Params) {
  const { year } = await params;
  const y = aiapgetYears(content.list("assessment")).find((x) => String(x.year) === year);
  if (!y) notFound();
  const paper = assemblePapers(await content.getMany("assessment", isPyqEntry)).find((p) => String(p.paper.year) === year);
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "P-NET (AIAPGET)", hi: "P-NET (AIAPGET)" }, href: "/practice/aiapget" }, { label: String(y.year) }]} />
      <CoverCard eyebrow={<Bi en="Official NTA paper" hi="आधिकारिक NTA प्रश्नपत्र" />} sa={`P-NET (AIAPGET) ${y.year}`} en={y.stream === "ayurveda" ? "Ayurveda" : y.stream} chips={[chips.mcq(y.questions)]} />
      <CardGrid>
        {paper ? (
          <CollectionCard href={`/practice/paper/${paper.key}`} number="⏱" sa="पूर्ण प्रश्नपत्र" en="Full paper (timed)" sub={{ en: `${paper.questions.length}/${paper.paper.total_questions} questions · ${paper.paper.duration_minutes} min · +${paper.paper.marks_correct} / ${paper.paper.marks_wrong}`, hi: `${paper.questions.length}/${paper.paper.total_questions} प्रश्न · ${paper.paper.duration_minutes} मिनट · +${paper.paper.marks_correct} / ${paper.paper.marks_wrong}` }} chips={[{ label: { en: "Timed", hi: "समयबद्ध" }, tone: "accent" }]} />
        ) : null}
        {y.parts.map((p, i) => (
          <CollectionCard key={p.content_id} href={`/practice/${p.content_id}`} number={`Part ${i + 1}`} sa={`भाग ${i + 1}`} en={`Part ${i + 1}`} chips={[chips.mcq(p.question_count ?? 0)]} extra={<BestScore scope={{ assessments: [p.content_id] }} />} />
        ))}
      </CardGrid>
    </div>
  );
}
