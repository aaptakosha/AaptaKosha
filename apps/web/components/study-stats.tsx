"use client";
/** Small client read-outs for cards: best score from local attempts, flashcard deck progress. */
import { bestScore, deckProgress, scoreMatch } from "@aaptakosha/core";
import { useMemo } from "react";
import { useLocale, useUserData } from "./providers";

export type ScoreScope = { assessments: string[] } | { subject: string } | { mock: true };

function matcher(s: ScoreScope) {
  if ("assessments" in s) return scoreMatch.assessment(s.assessments);
  if ("subject" in s) return scoreMatch.subject(s.subject);
  return scoreMatch.mock();
}

/** "Best 80% · 3 attempts", or "Not attempted yet". Empty until device data is read. */
export function BestScore({ scope }: { scope: ScoreScope }) {
  const { data, ready } = useUserData();
  const { locale } = useLocale();
  if (!ready) return null;
  const s = bestScore(data.attempts, matcher(scope));
  if (!s.attempts) return <span className="kscore-empty">{locale === "hi" ? "अभी प्रयास नहीं" : "Not attempted yet"}</span>;
  return <span>{locale === "hi" ? `सर्वश्रेष्ठ ${s.best}% · ${s.attempts} प्रयास` : `Best ${s.best}% · ${s.attempts} attempt${s.attempts === 1 ? "" : "s"}`}</span>;
}

/** "5 due · 12 new · 40% mastered" for a deck's card ids. */
export function DeckStats({ ids }: { ids: string[] }) {
  const { data, ready } = useUserData();
  const { locale } = useLocale();
  const p = useMemo(() => (ready ? deckProgress(ids, data.cards) : undefined), [ids, data.cards, ready]);
  if (!p) return null;
  return locale === "hi" ? (
    <span>{p.due} बकाया · {p.fresh} नए · {p.masteredPercent}% पक्के</span>
  ) : (
    <span>{p.due} due · {p.fresh} new · {p.masteredPercent}% mastered</span>
  );
}
