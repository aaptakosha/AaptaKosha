import type { Metadata } from "next";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { practiceOverview } from "@/lib/practice";

export const metadata: Metadata = { title: "P-NET (AIAPGET) previous year papers", description: "P-NET (AIAPGET) Ayurveda previous-year papers from the official NTA question papers, year by year, as timed tests with answer keys and explanations.", alternates: { canonical: "/practice/aiapget" } };

export default async function AiapgetYears() {
  const { aiapget } = await practiceOverview();
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "P-NET (AIAPGET)", hi: "P-NET (AIAPGET)" } }]} />
      <h1><Bi en="P-NET (AIAPGET) previous year papers" hi="P-NET (AIAPGET) पिछले वर्षों के प्रश्नपत्र" /></h1>
      <p className="muted"><Bi en="Official NTA papers (Ayurveda), with the questions we could include. Full paper timed at +4 / −1, or practise part by part." hi="आधिकारिक NTA प्रश्नपत्र (आयुर्वेद), उपलब्ध प्रश्नों के साथ। पूरा प्रश्नपत्र समयबद्ध (+4 / −1), या भागवार अभ्यास।" /></p>
      <CardGrid>
        {aiapget.map((y) => (
          <CollectionCard key={`${y.year}.${y.stream}`} href={`/practice/aiapget/${y.year}`} number={String(y.year)} sa={`P-NET (AIAPGET) ${y.year}`} en={y.stream === "ayurveda" ? "Ayurveda" : y.stream} chips={[chips.mcq(y.questions), { label: { en: `${y.parts.length} parts`, hi: `${y.parts.length} भाग` } }]} extra={<BestScore scope={{ assessments: y.parts.map((p) => p.content_id) }} />} />
        ))}
      </CardGrid>
    </div>
  );
}
