import { describe, expect, it } from "vitest";
import { computeStreak, recentDays } from "../src/streak";
import { dailyIndex, pickDailyShloka } from "../src/daily";
import { addDays, daysBetween } from "../src/dates";

describe("streaks", () => {
  it("counts a streak ending today", () => {
    const s = computeStreak(["2026-03-01", "2026-03-02", "2026-03-03"], "2026-03-03");
    expect(s).toMatchObject({ current: 3, longest: 3, studied_today: true, total_days: 3 });
  });
  it("keeps yesterday's streak alive before today's study", () => {
    expect(computeStreak(["2026-03-01", "2026-03-02"], "2026-03-03").current).toBe(2);
  });
  it("breaks after a missed day and tracks the longest run", () => {
    const s = computeStreak(["2026-02-01", "2026-02-02", "2026-02-03", "2026-02-04", "2026-03-01"], "2026-03-03");
    expect(s.current).toBe(0);
    expect(s.longest).toBe(4);
  });
  it("crosses month and leap-year boundaries", () => {
    expect(computeStreak(["2028-02-28", "2028-02-29", "2028-03-01"], "2028-03-01").current).toBe(3);
    expect(addDays("2026-12-31", 1)).toBe("2027-01-01");
    expect(daysBetween("2026-12-25", "2027-01-01")).toBe(7);
  });
  it("lists recent days oldest first", () => {
    const r = recentDays(["2026-03-03"], 3, "2026-03-03");
    expect(r).toEqual([
      { day: "2026-03-01", studied: false },
      { day: "2026-03-02", studied: false },
      { day: "2026-03-03", studied: true },
    ]);
  });
});

describe("daily shloka", () => {
  it("is stable per day and changes across days", () => {
    expect(dailyIndex(120, "2026-12-01")).toBe(dailyIndex(120, "2026-12-01"));
    const seen = new Set(Array.from({ length: 30 }, (_, i) => dailyIndex(120, addDays("2026-12-01", i))));
    expect(seen.size).toBe(30);
  });
  it("picks an item from the set", () => {
    const set = {
      schema_version: 1 as const,
      content_id: "daily-shloka.set",
      kind: "daily_shloka_set" as const,
      selection_note: "x",
      items: [{ chapter_id: "a.b", verse_id: "a.b.1" }],
    };
    expect(pickDailyShloka(set, "2026-01-01").verse_id).toBe("a.b.1");
  });
});
