"use client";
/**
 * The level grids, ordered by the reader's year.
 *
 * The cards themselves are server-rendered data handed down as plain props; only the ORDER and the
 * "Your year" marker depend on the choice, and that choice lives on the device until it syncs.
 * Wording of the marker is the app's (`year_your` in core i18n), not a second phrase.
 */
import { translate, yearFirst } from "@aaptakosha/core";
import { CardGrid, CollectionCard, type Chip } from "./cards";
import { BestScore } from "./study-stats";
import { useYear } from "./year";

const ORD = ["1st", "2nd", "3rd"];

/** "Your year", the same words the app uses (core i18n key year_your), in both site languages. */
const yourYear: Chip = { label: { en: translate("en", "year_your"), hi: translate("hi", "year_your") }, tone: "accent" };

export type YearCardData = { year: number; href?: string; sa: string; en?: string; chips: Chip[] };

/** /curriculum: the reader's own year first and marked; every other year stays one card away. */
export function CurriculumYearCards({ years }: { years: YearCardData[] }) {
  const { year } = useYear();
  return (
    <CardGrid>
      {yearFirst(years, year).map((y) => (
        <CollectionCard
          key={y.year}
          href={y.href}
          number={ORD[y.year - 1]}
          sa={y.sa}
          en={y.en}
          chips={year === y.year ? [yourYear, ...y.chips] : y.chips}
        />
      ))}
    </CardGrid>
  );
}

export type SamhitaCardData = {
  id: string;
  number?: string;
  sa: string;
  en?: string;
  sub?: { hi: string; en: string };
  chips: Chip[];
  progressIds: string[];
  accent?: string;
  /** Chapters of this text that belong to each year (from the curriculum + registry), computed on the server. */
  mine: Record<string, number>;
};

/** /samhita: that year's texts first inside their group, marked with the app's "Your year". */
export function SamhitaTextCards({ texts }: { texts: SamhitaCardData[] }) {
  const { year } = useYear();
  const mineOf = (t: SamhitaCardData) => (year ? (t.mine[String(year)] ?? 0) : 0);
  const ordered = [...texts].sort((a, b) => mineOf(b) - mineOf(a));
  return (
    <CardGrid>
      {ordered.map((t) => {
        const chips = mineOf(t) > 0 ? [yourYear, ...t.chips] : t.chips;
        return (
          <CollectionCard
            key={t.id}
            href={`/samhita/${t.id}`}
            number={t.number}
            sa={t.sa}
            en={t.en}
            sub={t.sub}
            chips={chips}
            progressIds={t.progressIds}
            accent={t.accent}
          />
        );
      })}
    </CardGrid>
  );
}

export type SubjectCardData = { id: string; number?: string; sa: string; en?: string; chips: Chip[] };

/** /practice/subjects: the year's subjects first, so practice opens on the reader's own year. */
export function SubjectPracticeCards({ subjects, yearOf }: { subjects: SubjectCardData[]; yearOf: Record<string, number> }) {
  const { year } = useYear();
  const ordered = year ? [...subjects].sort((a, b) => Number(yearOf[b.id] === year) - Number(yearOf[a.id] === year)) : subjects;
  return (
    <CardGrid>
      {ordered.map((s) => (
        <CollectionCard
          key={s.id}
          href={`/practice/subject/${s.id}`}
          number={s.number}
          sa={s.sa}
          en={s.en}
          chips={yearOf[s.id] === year ? [yourYear, ...s.chips] : s.chips}
          extra={<BestScore scope={{ subject: s.id }} />}
        />
      ))}
    </CardGrid>
  );
}
