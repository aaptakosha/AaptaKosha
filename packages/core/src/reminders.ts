/**
 * Study reminders (Android local notifications): what to schedule for the next days, from the
 * learner's reminder settings and their data. Pure, so it is tested here and the app only turns
 * the plan into scheduled notifications.
 */
import { addDays, dayKey } from "./dates";

export type ReminderKind = "shloka" | "streak" | "cards";
export const REMINDER_KINDS: readonly ReminderKind[] = ["shloka", "streak", "cards"];
export type ReminderTime = { on: boolean; hour: number; minute: number };
export type ReminderSettings = Record<ReminderKind, ReminderTime>;
export const REMINDERS_KEY = "aaptakosha:reminders";
export const DEFAULT_REMINDERS: ReminderSettings = {
  shloka: { on: true, hour: 7, minute: 0 },
  streak: { on: true, hour: 20, minute: 0 },
  cards: { on: true, hour: 18, minute: 0 },
};
/** Where a reminder opens (app path; the notification carries it as aaptakosha://<path>). */
export const REMINDER_PATHS: Record<ReminderKind, string> = { shloka: "/daily-shloka", streak: "/", cards: "/flashcards" };

const int = (v: unknown, lo: number, hi: number, d: number) => (typeof v === "number" && Number.isInteger(v) && v >= lo && v <= hi ? v : d);

export function parseReminderSettings(raw: unknown): ReminderSettings {
  let parsed: unknown;
  try {
    parsed = typeof raw === "string" ? JSON.parse(raw) : raw;
  } catch {
    parsed = undefined;
  }
  const src = (parsed && typeof parsed === "object" ? parsed : {}) as Partial<Record<ReminderKind, Partial<ReminderTime>>>;
  const out = {} as ReminderSettings;
  for (const k of REMINDER_KINDS) {
    const d = DEFAULT_REMINDERS[k];
    const s = src[k] ?? {};
    out[k] = { on: typeof s.on === "boolean" ? s.on : d.on, hour: int(s.hour, 0, 23, d.hour), minute: int(s.minute, 0, 59, d.minute) };
  }
  return out;
}

export type PlannedReminder = { kind: ReminderKind; day: string; at: Date; count?: number };

/**
 * Reminders for today and the next `days - 1` days, in time order:
 * - shloka: every day at its time;
 * - streak: every day at its time, except today when the learner has already studied;
 * - cards: on days when at least one flashcard is due by that time (count = cards due then).
 * Times already past are skipped. Re-plan whenever settings, today's study or card due dates change.
 */
export function planReminders(input: { settings: ReminderSettings; now?: Date; studiedToday: boolean; cardDueAt: readonly string[]; days?: number }): PlannedReminder[] {
  const now = input.now ?? new Date();
  const today = dayKey(now);
  const due = input.cardDueAt.map((d) => Date.parse(d)).filter((t) => Number.isFinite(t));
  const out: PlannedReminder[] = [];
  for (let i = 0; i < (input.days ?? 7); i++) {
    const day = addDays(today, i);
    for (const kind of REMINDER_KINDS) {
      const r = input.settings[kind];
      if (!r.on) continue;
      const [y, m, d] = day.split("-").map(Number);
      const at = new Date(y!, m! - 1, d!, r.hour, r.minute, 0, 0);
      if (at.getTime() <= now.getTime()) continue;
      if (kind === "streak" && i === 0 && input.studiedToday) continue;
      if (kind === "cards") {
        const count = due.filter((t) => t <= at.getTime()).length;
        if (!count) continue;
        out.push({ kind, day, at, count });
        continue;
      }
      out.push({ kind, day, at });
    }
  }
  return out.sort((a, b) => a.at.getTime() - b.at.getTime());
}

/** "07:00" */
export function formatReminderTime(r: Pick<ReminderTime, "hour" | "minute">): string {
  return `${String(r.hour).padStart(2, "0")}:${String(r.minute).padStart(2, "0")}`;
}
