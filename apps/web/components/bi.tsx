"use client";
import type { ReactNode } from "react";
import { useLocale } from "./providers";

/** Inline bilingual text: shows the Hindi or English version for the chosen UI language. */
export function Bi({ hi, en }: { hi: ReactNode; en: ReactNode }) {
  const { locale } = useLocale();
  return <span lang={locale}>{locale === "hi" ? hi : en}</span>;
}
