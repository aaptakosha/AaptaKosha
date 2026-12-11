/**
 * Order of a title given in two scripts (Devanagari name + English / IAST name).
 * English mode: English title is the big primary line and Hindi the small one under it; Hindi mode: the reverse.
 * Falls back to whichever exists. Returns `{ sa, en }` = { primary, secondary } to spread into LevelCard / LevelCover.
 */
export type TitleLocale = "hi" | "en";

export function titlePair(locale: TitleLocale, hi?: string | null, en?: string | null): { sa: string; en?: string } {
  const h = hi?.trim() ? hi : undefined;
  const e = en?.trim() ? en : undefined;
  const [first, second] = locale === "hi" ? [h ?? e, h ? e : undefined] : [e ?? h, e ? h : undefined];
  return { sa: first ?? "", en: second && second !== first ? second : undefined };
}

/** Primary title (UI language) and the other-script line, appending optional extra parts to the small line. */
export function titleLines(locale: TitleLocale, hi?: string | null, en?: string | null, ...extra: (string | false | null | undefined)[]): { main: string; sub: string } {
  const p = titlePair(locale, hi, en);
  return { main: p.sa, sub: [p.en, ...extra].filter(Boolean).join(" · ") };
}
