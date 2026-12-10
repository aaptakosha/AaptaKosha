import { bestScore, scoreMatch, type QuizAttempt } from "@aaptakosha/core";

/** "Best 80% · 3 attempts" / "Not attempted yet" for a card's score line. */
export function scoreLine(attempts: Record<string, QuizAttempt | undefined>, match: (a: QuizAttempt) => boolean, locale: "hi" | "en"): string {
  const s = bestScore(attempts, match);
  if (!s.attempts) return locale === "hi" ? "अभी प्रयास नहीं" : "Not attempted yet";
  return locale === "hi" ? `सर्वश्रेष्ठ ${s.best}% · ${s.attempts} प्रयास` : `Best ${s.best}% · ${s.attempts} attempt${s.attempts === 1 ? "" : "s"}`;
}

export { scoreMatch };
