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
