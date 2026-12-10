import { describe, expect, it } from "vitest";
import { DEFAULT_REMINDERS, formatReminderTime, parseReminderSettings, planReminders } from "../src/reminders";

describe("reminders", () => {
  it("parses settings with defaults", () => {
    expect(parseReminderSettings(null)).toEqual(DEFAULT_REMINDERS);
    const s = parseReminderSettings(JSON.stringify({ shloka: { on: false, hour: 6, minute: 30 }, streak: { hour: 99 } }));
    expect(s.shloka).toEqual({ on: false, hour: 6, minute: 30 });
    expect(s.streak).toEqual(DEFAULT_REMINDERS.streak);
    expect(formatReminderTime(s.shloka)).toBe("06:30");
  });
  it("plans shloka daily, streak only when not studied today, cards only when due", () => {
    const now = new Date(2026, 11, 10, 12, 0);
    const cardDueAt = [new Date(2026, 11, 12, 9, 0).toISOString(), new Date(2026, 11, 12, 17, 0).toISOString()];
    const plan = planReminders({ settings: DEFAULT_REMINDERS, now, studiedToday: true, cardDueAt, days: 3 });
    const by = (k: string) => plan.filter((p) => p.kind === k).map((p) => p.day);
    expect(by("shloka")).toEqual(["2026-12-11", "2026-12-12"]); // 07:00 today already past
    expect(by("streak")).toEqual(["2026-12-11", "2026-12-12"]); // studied today
    expect(plan.filter((p) => p.kind === "cards")).toMatchObject([{ day: "2026-12-12", count: 2 }]);
    const notYet = planReminders({ settings: DEFAULT_REMINDERS, now, studiedToday: false, cardDueAt: [], days: 1 });
    expect(notYet.map((p) => p.kind)).toEqual(["streak"]);
    const off = planReminders({ settings: { ...DEFAULT_REMINDERS, shloka: { on: false, hour: 7, minute: 0 } }, now, studiedToday: false, cardDueAt: [], days: 2 });
    expect(off.some((p) => p.kind === "shloka")).toBe(false);
  });
});
