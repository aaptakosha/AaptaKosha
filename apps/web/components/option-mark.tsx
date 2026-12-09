"use client";
import { useLocale } from "./providers";

/**
 * Non-colour marker for a revealed option, so right/wrong does not rest on green/red alone:
 * a visible ✓ / ✗ plus words for screen readers ("correct answer", "your answer").
 */
export function OptionMark({ correct, chosen }: { correct: boolean; chosen: boolean }) {
  const { t } = useLocale();
  if (!correct && !chosen) return null;
  const words = [chosen ? t("pyq_your_answer") : null, correct ? t("pyq_correct_answer") : null].filter(Boolean).join(", ");
  return (
    <span className={correct ? "option-mark ok" : "option-mark bad"}>
      <span aria-hidden="true">{correct ? "✓" : "✗"}</span>
      <span className="option-mark-text">{words}</span>
    </span>
  );
}
