/** Study streak calculation from the set of days the learner studied. */
import { addDays, dayKey, daysBetween } from "./dates";

export type StreakSummary = {
  current: number;
  longest: number;
  studied_today: boolean;
  total_days: number;
  last_study_day?: string;
};

/**
 * `current` counts consecutive days ending today — or ending yesterday, so a
 * streak is not shown as broken before the learner has had a chance to study today.
 */
export function computeStreak(days: Iterable<string>, today: string = dayKey()): StreakSummary {
  const set = new Set(days);
  const sorted = [...set].filter((d) => d <= today).sort();
  let longest = 0;
  let run = 0;
  let prev: string | undefined;
  for (const d of sorted) {
    run = prev && daysBetween(prev, d) === 1 ? run + 1 : 1;
    longest = Math.max(longest, run);
    prev = d;
  }
  const studiedToday = set.has(today);
  let current = 0;
  let cursor = studiedToday ? today : addDays(today, -1);
  while (set.has(cursor)) {
    current++;
    cursor = addDays(cursor, -1);
  }
  return {
    current,
    longest,
    studied_today: studiedToday,
    total_days: sorted.length,
    last_study_day: sorted[sorted.length - 1],
  };
}

/** Last `n` days ending today, oldest first, with whether each was studied (for a heatmap row). */
export function recentDays(days: Iterable<string>, n: number, today: string = dayKey()): { day: string; studied: boolean }[] {
  const set = new Set(days);
  return Array.from({ length: n }, (_, i) => {
    const day = addDays(today, i - (n - 1));
    return { day, studied: set.has(day) };
  });
}
