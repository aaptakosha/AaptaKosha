import type { Metadata } from "next";
import { Bi } from "@/components/bi";
import { Breadcrumbs, chips, type Chip } from "@/components/cards";
import { YearPicker, type PickableYear } from "@/components/year-picker";
import { CurriculumYearCards, type YearCardData } from "@/components/year-order";
import { curriculumYears } from "@/lib/curriculum";
import { curriculumPaths, type ProfYear } from "@aaptakosha/core";

export const metadata: Metadata = { title: "BAMS curriculum", description: "The NCISM BAMS curriculum year by year (First, Second and Third Professional): subjects, papers and units, each linked to notes, samhita reading and MCQs.", alternates: { canonical: "/curriculum" } };

/**
 * Level 1: the three NCISM professional years.
 * A signed-in reader who has not answered the year question yet sees the picker here: this is the
 * page the answer re-orders, and it is the app's Curriculum tab, so the question lands where its
 * effect is visible. The picker is a card, never a gate: the years render for everyone.
 */
export default async function CurriculumPage() {
  const years = await curriculumYears();
  const pickable: PickableYear[] = years.map((y) => ({
    year: y.year,
    hi: y.title.hi,
    en: y.title.en,
    subjects: y.subjects.map((s) => ({ hi: s.subject.name_hi ?? s.subject.name_en, en: s.subject.name_en })),
  }));
  const cards: YearCardData[] = years.map((y) => {
    const units = y.subjects.reduce((a, s) => a + s.units, 0);
    const live = y.subjects.reduce((a, s) => a + s.liveUnits, 0);
    const c: Chip[] = [{ label: { en: `${y.subjects.length} subjects`, hi: `${y.subjects.length} विषय` } }];
    if (y.live) c.push(chips.units(live, units));
    else c.push(chips.soon());
    const notes = y.subjects.reduce((a, s) => a + s.notes, 0);
    if (notes) c.push(chips.notes(notes));
    return { year: y.year as ProfYear, href: y.curriculum ? curriculumPaths.year(y.year) : undefined, sa: y.title.hi, en: y.title.en, chips: c };
  });
  return (
    <div className="stack">
      <div>
        <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Curriculum", hi: "पाठ्यक्रम" } }]} />
        <h1><Bi en="BAMS curriculum (NCISM)" hi="बी.ए.एम.एस. पाठ्यक्रम (NCISM)" /></h1>
        <p className="muted"><Bi en="Three professional years: year → subject → paper and unit → topic hub with Read · Notes · Practice. The Third Professional is the final year." hi="तीन व्यावसायिक वर्ष: वर्ष → विषय → प्रश्नपत्र व इकाई → पढ़ें · नोट्स · अभ्यास। तृतीय व्यावसायिक ही अन्तिम वर्ष है।" /></p>
      </div>
      <YearPicker years={pickable} />
      <CurriculumYearCards years={cards} />
    </div>
  );
}
