import Link from "next/link";
import type { Metadata } from "next";
import { Bi } from "@/components/bi";
import { Breadcrumbs, chips, type Chip } from "@/components/cards";
import { SamhitaTextCards, type SamhitaCardData } from "@/components/year-order";
import { content, titleOf } from "@/lib/content";
import { accentClass, SAMHITA_SHORT } from "@/lib/samhita-style";
import { structures, summaryOfText } from "@/lib/structure";
import { PROF_YEARS, samhitaPaths, subjectYearMap, textYearCounts } from "@aaptakosha/core";

export const metadata: Metadata = { title: "Samhitas", description: "Read the classical Ayurveda samhitas chapter by chapter: Sanskrit shloka with Hindi anuvad, vyakhya and tika, for Charaka, Sushruta, Ashtanga Hridaya and more.", alternates: { canonical: "/samhita" } };

/**
 * Level 1: the six texts as cover cards.
 * A reader who has chosen a year sees that year's texts first, marked "Your year" — which chapters
 * belong to which year comes from the curriculum and the registry, never from a list here, so this
 * is the same count the app shows.
 */
export default async function SamhitaLibrary() {
  const more = content.introNotesWithoutChapters();
  const subjectYears = subjectYearMap(await content.getMany("curriculum"));
  const chapters = content.list("samhita_chapter");
  const counts = new Map(PROF_YEARS.map((y) => [y, textYearCounts(chapters, subjectYears, y)]));
  const cards: SamhitaCardData[] = structures.map((t) => {
    const s = summaryOfText(t);
    const c: Chip[] = [chips.chapters(s.written, s.total)];
    if (s.notes) c.push(chips.notes(s.notes));
    if (s.mcq) c.push(chips.mcq(s.mcq));
    const mine: Record<string, number> = {};
    for (const y of PROF_YEARS) mine[String(y)] = counts.get(y)?.get(t.text_id) ?? 0;
    return {
      id: t.text_id,
      number: SAMHITA_SHORT[t.text_id]?.en,
      sa: t.title.sa,
      en: t.title.en,
      sub: t.tagline,
      chips: c,
      progressIds: s.writtenIds,
      accent: accentClass(t.text_id),
      mine,
    };
  });
  return (
    <div className="stack">
      <div>
        <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Samhitas", hi: "संहिताएँ" } }]} />
        <h1><Bi en="Samhitas" hi="संहिताएँ" /></h1>
        <p className="muted"><Bi en="Classical texts, chapter by chapter. Chapters not yet in the library are shown as Coming soon." hi="शास्त्रीय ग्रन्थ, अध्याय-क्रम से। जो अध्याय अभी पुस्तकालय में नहीं हैं, वे “जल्द आ रहा है” दिखते हैं।" /></p>
      </div>
      <SamhitaTextCards texts={cards} />
      {more.length > 0 && (
        <section className="card">
          <h2 className="text-title"><Bi en="More Samhitas — introductions" hi="अन्य संहिताएँ — परिचय" /></h2>
          <ul className="chapter-list">
            {more.map((e) => (
              <li key={e.content_id}>
                <Link href={e.text_id ? `/samhita/${e.text_id}` : `/study/${e.content_id}`} className="chapter-link">
                  <span className="chapter-name">📖 {titleOf(e)}</span>
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
