import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { samhitaPaths } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard } from "@/components/cards";
import { BestScore } from "@/components/study-stats";
import { samhitaPractice } from "@/lib/practice";
import { accentClass } from "@/lib/samhita-style";
import { describe, pageMeta } from "@/lib/seo";

export const dynamicParams = false;

export function generateStaticParams() {
  return samhitaPractice().filter((t) => t.chapters).map((t) => ({ text: t.text.text_id }));
}

type Params = { params: Promise<{ text: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { text } = await params;
  const t = samhitaPractice().find((x) => x.text.text_id === text);
  const name = t?.text.title.en ?? text;
  return pageMeta(`/practice/samhita/${text}`, `${name} practice`, describe(`${name} (${t?.text.title.sa ?? ""}) chapter-wise MCQs${t ? `: ${t.mcq} questions across ${t.chapters} chapters` : ""}, with answers and explanations, linked to the samhita reader.`));
}

/** Chapters of one Samhita that have MCQs; each card opens the chapter hub's Practice tab. */
export default async function SamhitaTextPractice({ params }: Params) {
  const { text } = await params;
  const t = samhitaPractice().find((x) => x.text.text_id === text);
  if (!t) notFound();
  const acc = accentClass(text);
  return (
    <div className={`stack ${acc}`}>
      <Breadcrumbs items={[{ label: { en: "Practice", hi: "अभ्यास" }, href: "/practice" }, { label: { en: "Samhita-wise", hi: "संहितानुसार" }, href: "/practice/samhita" }, { label: { en: t.text.title.en, hi: t.text.title.sa } }]} />
      <CoverCard accent={acc} eyebrow={<Bi en="Samhita-wise practice" hi="संहितानुसार अभ्यास" />} sa={t.text.title.sa} en={t.text.title.en} chips={[chips.mcq(t.mcq), { label: { en: `${t.chapters} ch`, hi: `${t.chapters} अध्याय` } }]} />
      {t.divisions.filter((d) => d.chapters.length).map((d) => (
        <section key={d.division.id} className="kgroup">
          <div className="kgroup-head"><h2 lang="sa"><Bi en={d.division.title.en} hi={d.division.title.sa} /></h2></div>
          <CardGrid>
            {d.chapters.map((s) => (
              <CollectionCard
                key={s.chapter.id}
                href={`${samhitaPaths.hub(text, d.division.id, s.chapter.slug)}#practice`}
                number={s.chapter.label}
                sa={s.chapter.sa}
                en={s.chapter.iast}
                chips={[chips.mcq(s.links.mcq ?? 0), chips.sets(s.links.sets?.length ?? 0)]}
                extra={<BestScore scope={{ assessments: s.links.sets ?? [] }} />}
                accent={acc}
              />
            ))}
          </CardGrid>
        </section>
      ))}
    </div>
  );
}
