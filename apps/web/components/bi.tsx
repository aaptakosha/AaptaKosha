"use client";
import type { ReactNode } from "react";
import { useLocale } from "./providers";

/** Inline bilingual text: shows the Hindi or English version for the chosen UI language. */
export function Bi({ hi, en }: { hi: ReactNode; en: ReactNode }) {
  const { locale } = useLocale();
  return <span lang={locale}>{locale === "hi" ? hi : en}</span>;
}

/**
 * A label shown in both languages: the UI language first, the other one after it
 * (e.g. "First Professional BAMS · प्रथम व्यावसायिक बी.ए.एम.एस."). Falls back to whichever exists.
 */
export function Duo({ hi, en, sep = " · ", subClassName = "muted" }: { hi?: ReactNode; en?: ReactNode; sep?: string; subClassName?: string }) {
  const { locale } = useLocale();
  const first = locale === "hi" ? (hi ?? en) : (en ?? hi);
  const second = locale === "hi" ? (hi != null ? en : null) : (en != null ? hi : null);
  const firstLang = first === hi ? "hi" : "en";
  return (
    <>
      <span lang={firstLang}>{first}</span>
      {second != null && second !== "" && (
        <span className={subClassName} lang={firstLang === "hi" ? "en" : "hi"}>{sep}{second}</span>
      )}
    </>
  );
}

/**
 * A title given in two scripts (Devanagari name + English / IAST name): the UI language's version is the
 * big primary title and the other one the small line under it. English mode → English big, Hindi small;
 * Hindi mode → the reverse. Falls back to whichever exists. Pass the classes for the big and small lines.
 */
export function TitlePair({
  hi,
  en,
  hiLang = "sa",
  enLang = "sa-Latn",
  as: Tag = "span",
  subAs: SubTag = "span",
  className,
  subClassName,
  srSep,
}: {
  /** visually hidden text between the two lines (e.g. ", ") so screen readers pause */
  srSep?: string;
  hi?: string;
  en?: string;
  hiLang?: string;
  enLang?: string;
  as?: "span" | "h1" | "h2" | "h3" | "p";
  subAs?: "span" | "p";
  className?: string;
  subClassName?: string;
}) {
  const { locale } = useLocale();
  const h = hi?.trim() ? hi : undefined;
  const e = en?.trim() ? en : undefined;
  const hiFirst = locale === "hi" ? !!h : !e;
  const [first, firstLang, second, secondLang] = hiFirst ? [h, hiLang, e, enLang] : [e, enLang, h, hiLang];
  return (
    <>
      {first ? <Tag className={className} lang={firstLang}>{first}</Tag> : null}
      {second && second !== first && srSep ? <span className="sr-only">{srSep}</span> : null}
      {second && second !== first ? <SubTag className={subClassName} lang={secondLang}>{second}</SubTag> : null}
    </>
  );
}

/** Renders one of two blocks for the UI language, with no wrapper element (for block-level markup). */
export function ByLocale({ hi, en }: { hi: ReactNode; en: ReactNode }) {
  const { locale } = useLocale();
  return <>{locale === "hi" ? hi : en}</>;
}
