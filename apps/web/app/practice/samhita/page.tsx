import type { Metadata } from "next";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { samhitaPractice } from "@/lib/practice";
import { accentClass, SAMHITA_SHORT } from "@/lib/samhita-style";

export const metadata: Metadata = { title: "Samhita-wise practice", description: "Chapter-wise MCQs for Charaka, Sushruta, Ashtanga Hridaya, Madhava Nidana and other samhitas, linked to each chapter in the reader.", alternates: { canonical: "/practice/samhita" } };

export default function SamhitaPractice() {
  const texts = samhitaPractice();
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "Samhita-wise", hi: "संहितानुसार" } }]} />
      <h1><Bi en="Samhita-wise practice" hi="संहितानुसार अभ्यास" /></h1>
      <CardGrid>
        {texts.map((t) => (
          <CollectionCard
            key={t.text.text_id}
            href={t.chapters ? `/practice/samhita/${t.text.text_id}` : undefined}
            number={SAMHITA_SHORT[t.text.text_id]?.en}
            sa={t.text.title.sa}
            en={t.text.title.en}
            chips={[chips.mcq(t.mcq), { label: { en: `${t.chapters} ch`, hi: `${t.chapters} अध्याय` } }]}
            accent={accentClass(t.text.text_id)}
          />
        ))}
      </CardGrid>
    </div>
  );
}
