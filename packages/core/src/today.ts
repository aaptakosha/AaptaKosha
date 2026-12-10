/** Today's study on Home (web bento and Android Home): the MCQ of the day and the quick links. */
import type { Assessment } from "./schema";
import { dayKey } from "./dates";

export type DailyMcq = { id: string; set: string; prompt: string; options: { id: string; text: string }[]; correct: string };

/**
 * A month of single-answer MCQs (official keys only, short prompts) taken evenly from the given
 * chapter-test sets; {@link pickDailyMcq} shows one per day. Pass the non-PYQ assessments.
 */
export function dailyMcqPool(sets: readonly Assessment[]): DailyMcq[] {
  const pool = sets.flatMap((a) =>
    a.questions
      .filter((q) => q.correct_option_ids.length === 1 && (q.answer_status ?? "official") === "official" && q.prompt_hi.length < 220)
      .map((q) => ({ id: q.question_id, set: a.content_id, prompt: q.prompt_hi, options: q.options.map((o) => ({ id: o.option_id, text: o.text_hi })), correct: q.correct_option_ids[0]! })),
  );
  const step = Math.max(1, Math.floor(pool.length / 31));
  return pool.filter((_, i) => i % step === 0).slice(0, 31);
}

/** Same question for everyone on a given day. */
export function pickDailyMcq<T>(pool: readonly T[], day: string = dayKey()): T | undefined {
  if (!pool.length) return undefined;
  const d = new Date(`${day}T00:00:00Z`);
  return pool[Math.floor(d.getTime() / 86_400_000) % pool.length];
}

/** Quick links on Home. `href` is the website path; the app maps it to its own screen. */
export const TODAY_QUICK_LINKS: readonly { href: string; en: string; hi: string }[] = [
  { href: "/samhita", en: "Samhitas", hi: "संहिताएँ" },
  { href: "/curriculum", en: "Curriculum", hi: "पाठ्यक्रम" },
  { href: "/practice", en: "Practice", hi: "अभ्यास" },
  { href: "/mock", en: "Mock test", hi: "मॉक टेस्ट" },
  { href: "/notes", en: "Notes", hi: "नोट्स" },
  { href: "/dravya", en: "Dravya", hi: "द्रव्य" },
];
