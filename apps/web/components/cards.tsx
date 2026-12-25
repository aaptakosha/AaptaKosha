/**
 * Card building blocks for the level pages (Samhita → text → sthana → chapter hub):
 * a cover card for the level itself, collection cards for its children, chips and breadcrumbs.
 * Manuscript look in the site palette: ivory leaf, forest-green progress, turmeric accents, serif Devanagari.
 */
import "./cards.css";
import Link from "next/link";
import type { ReactNode } from "react";
import { Bi, TitlePair } from "./bi";
import { ProgressRing } from "./progress-ring";

export type BiText = { en: string; hi: string };
export type Chip = { label: BiText; tone?: "plain" | "pending" | "accent" };

/** Up to three small chips ("12 ch", "Notes", "MCQ 40", "Review pending"). */
export function ChipRow({ chips }: { chips: Chip[] }) {
  const shown = chips.slice(0, 3);
  if (!shown.length) return null;
  return (
    <ul className="chip-row">
      {shown.map((c, i) => (
        <li key={i} className={`kchip kchip-${c.tone ?? "plain"}`}><Bi en={c.label.en} hi={c.label.hi} /></li>
      ))}
    </ul>
  );
}

export type Crumb = { label: BiText | string; href?: string };

/** Breadcrumb trail; the last item is the current page. */
export function Breadcrumbs({ items }: { items: Crumb[] }) {
  return (
    <nav className="kcrumbs" aria-label="Breadcrumb">
      <ol>
        {items.map((c, i) => {
          const label = typeof c.label === "string" ? <span lang="sa">{c.label}</span> : <Bi en={c.label.en} hi={c.label.hi} />;
          const last = i === items.length - 1;
          return (
            <li key={i}>
              {c.href && !last ? <Link href={c.href} prefetch={false}>{label}</Link> : <span aria-current={last ? "page" : undefined}>{label}</span>}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

/**
 * A child card: title in the UI language big, the other script small under it (English mode: English
 * big, Devanagari small; Hindi mode: the reverse), an optional meta line, number, progress ring and chips.
 * Without an href it is greyed out with "Coming soon".
 */
export function CollectionCard({
  href,
  number,
  sa,
  en,
  meta,
  sub,
  chips = [],
  progressIds,
  accent,
  extra,
}: {
  href?: string;
  extra?: ReactNode;
  number?: string;
  /** Devanagari (Sanskrit/Hindi) title */
  sa: string;
  /** English / IAST title, if there is one */
  en?: string;
  /** Small non-title line (term, marks …) shown under the title in both languages */
  meta?: string;
  sub?: BiText;
  chips?: Chip[];
  progressIds?: string[];
  accent?: string;
}) {
  const body = (
    <>
      <span className="kcard-top">
        {number ? <span className="kcard-no">{number}</span> : <span />}
        {href && progressIds?.length ? <ProgressRing ids={progressIds} size={34} /> : null}
      </span>
      <TitlePair hi={sa} en={en} className="kcard-sa" subClassName="kcard-en" />
      {meta ? <span className="kcard-en">{meta}</span> : null}
      {sub ? <span className="kcard-sub"><Bi en={sub.en} hi={sub.hi} /></span> : null}
      {href && extra ? <span className="kcard-extra">{extra}</span> : null}
      {href ? <ChipRow chips={chips} /> : <span className="kcard-soon"><Bi en="Coming soon" hi="जल्द आ रहा है" /></span>}
    </>
  );
  return (
    <li className={`kcard${href ? "" : " kcard-off"}${accent ? ` ${accent}` : ""}`}>
      {href ? <Link href={href} prefetch={false} className="kcard-link">{body}</Link> : <div className="kcard-link" aria-disabled="true">{body}</div>}
    </li>
  );
}

export function CardGrid({ children, label }: { children: ReactNode; label?: string }) {
  return <ul className="kgrid" aria-label={label}>{children}</ul>;
}

/** The level's own card: eyebrow, title pair (UI language big, other script small), progress ring, chips, actions and intro. */
export function CoverCard({
  accent,
  eyebrow,
  sa,
  en,
  meta,
  tagline,
  chips = [],
  progressIds,
  actions,
  children,
}: {
  accent?: string;
  eyebrow?: ReactNode;
  sa: string;
  en?: string;
  meta?: string;
  tagline?: BiText;
  chips?: Chip[];
  progressIds?: string[];
  actions?: ReactNode;
  children?: ReactNode;
}) {
  return (
    <section className={`kcover ${accent ?? ""}`}>
      <div className="kcover-head">
        <div className="kcover-titles">
          {eyebrow ? <p className="kcover-eyebrow">{eyebrow}</p> : null}
          <TitlePair hi={sa} en={en} as="h1" subAs="p" className="kcover-sa" subClassName="kcover-en" />
          {meta ? <p className="kcover-en">{meta}</p> : null}
          {tagline ? <p className="kcover-tag"><Bi en={tagline.en} hi={tagline.hi} /></p> : null}
          <ChipRow chips={chips} />
        </div>
        {progressIds?.length ? <ProgressRing ids={progressIds} size={76} labelled /> : null}
      </div>
      {actions ? <div className="kcover-actions">{actions}</div> : null}
      {children}
    </section>
  );
}

/** "AI-drafted · review pending" label for editorial intros. */
export function DraftLabel() {
  return (
    <p className="kdraft">
      <Bi en="AI-drafted · review pending" hi="AI-ड्राफ़्ट · समीक्षा शेष" />
    </p>
  );
}

// ------------------------------------------------------------- chip helpers

export const chips = {
  chapters: (written: number, total: number): Chip => ({
    label: written === total ? { en: `${total} ch`, hi: `${total} अध्याय` } : { en: `${written}/${total} ch`, hi: `${written}/${total} अध्याय` },
  }),
  notes: (n: number): Chip => ({ label: n > 1 ? { en: `Notes ${n}`, hi: `नोट्स ${n}` } : { en: "Notes", hi: "नोट्स" }, tone: "accent" }),
  mcq: (n: number): Chip => ({ label: { en: `MCQ ${n}`, hi: `MCQ ${n}` } }),
  dravya: (n: number): Chip => ({ label: n > 1 ? { en: `Dravya ${n}`, hi: `द्रव्य ${n}` } : { en: "Dravya", hi: "द्रव्य" } }),
  cards: (n: number): Chip => ({ label: { en: `Cards ${n}`, hi: `कार्ड ${n}` } }),
  verses: (n: number): Chip => ({ label: { en: `${n} verses`, hi: `${n} श्लोक` } }),
  topics: (n: number): Chip => ({ label: { en: `${n} topics`, hi: `${n} विषय-बिन्दु` } }),
  units: (live: number, total: number): Chip => ({ label: live === total ? { en: `${total} units`, hi: `${total} इकाइयाँ` } : { en: `${live}/${total} units`, hi: `${live}/${total} इकाइयाँ` } }),
  papers: (n: number): Chip => ({ label: { en: `${n} paper${n === 1 ? "" : "s"}`, hi: `${n} प्रश्नपत्र` } }),
  sets: (n: number): Chip => ({ label: { en: `${n} set${n === 1 ? "" : "s"}`, hi: `${n} सेट` } }),
  soon: (): Chip => ({ label: { en: "Coming soon", hi: "जल्द आ रहा है" }, tone: "pending" }),
  pending: (): Chip => ({ label: { en: "Review pending", hi: "समीक्षा शेष" }, tone: "pending" }),
  textSoon: (): Chip => ({ label: { en: "Text soon", hi: "मूल पाठ जल्द" }, tone: "pending" }),
};
