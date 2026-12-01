/** Progress dashboard aggregation (pure). */
import type { RegistryEntry } from "./schema";
import { buildQueue, isMature } from "./srs";
import { computeStreak, recentDays } from "./streak";
import type { UserData } from "./userdata";
import { liveBookmarks, liveNotes } from "./userdata";
import { dayKey } from "./dates";

export type Dashboard = {
  streak: ReturnType<typeof computeStreak>;
  last14: ReturnType<typeof recentDays>;
  chapters: { started: number; completed: number; total: number };
  byText: { text_id: string; completed: number; started: number; total: number }[];
  quizzes: { attempts: number; average_percent: number; best_percent: number; questions_answered: number };
  cards: { seen: number; mature: number; due_now: number };
  bookmarks: number;
  notes: number;
  minutes_this_week: number;
  continue_reading?: { content_id: string; last_verse_id?: string; percent: number };
};

export function computeDashboard(
  data: UserData,
  chapterEntries: readonly RegistryEntry[],
  allCardIds: readonly string[],
  now: Date = new Date(),
): Dashboard {
  const today = dayKey(now);
  const days = Object.keys(data.study_days);
  const prog = Object.values(data.progress);
  const chapterIds = new Set(chapterEntries.map((e) => e.content_id));
  const chProg = prog.filter((p) => chapterIds.has(p.content_id));
  const texts = new Map<string, { completed: number; started: number; total: number }>();
  for (const e of chapterEntries) {
    const t = e.text_id ?? "other";
    const row = texts.get(t) ?? { completed: 0, started: 0, total: 0 };
    row.total++;
    const p = data.progress[e.content_id];
    if (p?.status === "completed") row.completed++;
    else if (p) row.started++;
    texts.set(t, row);
  }
  const attempts = Object.values(data.attempts);
  const percents = attempts.map((a) => (a.max_score ? (Math.max(0, a.score) / a.max_score) * 100 : 0));
  const cardStates = Object.values(data.cards);
  const week = recentDays(days, 7, today).map((d) => d.day);
  const latest = chProg.filter((p) => p.status !== "completed").sort((a, b) => b.updated_at.localeCompare(a.updated_at))[0];
  return {
    streak: computeStreak(days, today),
    last14: recentDays(days, 14, today),
    chapters: {
      started: chProg.filter((p) => p.status === "started").length,
      completed: chProg.filter((p) => p.status === "completed").length,
      total: chapterEntries.length,
    },
    byText: [...texts.entries()].map(([text_id, v]) => ({ text_id, ...v })),
    quizzes: {
      attempts: attempts.length,
      average_percent: percents.length ? Math.round(percents.reduce((a, b) => a + b, 0) / percents.length) : 0,
      best_percent: percents.length ? Math.round(Math.max(...percents)) : 0,
      questions_answered: attempts.reduce((a, b) => a + b.total, 0),
    },
    cards: {
      seen: cardStates.length,
      mature: cardStates.filter(isMature).length,
      due_now: buildQueue(allCardIds, data.cards, { now, newLimit: 0 }).length,
    },
    bookmarks: liveBookmarks(data).length,
    notes: liveNotes(data).length,
    minutes_this_week: week.reduce((a, d) => a + (data.study_days[d]?.minutes ?? 0), 0),
    continue_reading: latest ? { content_id: latest.content_id, last_verse_id: latest.last_verse_id, percent: latest.percent } : undefined,
  };
}
