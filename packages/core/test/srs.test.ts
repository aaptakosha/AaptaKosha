import { describe, expect, it } from "vitest";
import { buildQueue, DEFAULT_EASE, gradeForButton, isDue, MIN_EASE, newCardState, nextEase, review } from "../src/srs";

const t0 = new Date("2026-01-01T08:00:00.000Z");
const days = (d: Date, n: number) => new Date(d.getTime() + n * 86_400_000);

describe("SM-2", () => {
  it("uses the classic 1, 6, interval×EF schedule for good answers", () => {
    const s1 = review(undefined, "c", 4, t0);
    expect(s1.repetitions).toBe(1);
    expect(s1.interval_days).toBe(1);
    expect(s1.ease).toBeCloseTo(DEFAULT_EASE, 5); // grade 4 keeps EF
    const s2 = review(s1, "c", 4, days(t0, 1));
    expect(s2.interval_days).toBe(6);
    const s3 = review(s2, "c", 4, days(t0, 7));
    expect(s3.interval_days).toBe(15); // round(6 * 2.5)
    expect(new Date(s3.due_at).toISOString()).toBe(days(days(t0, 7), 15).toISOString());
  });

  it("updates ease per the SM-2 formula and clamps at 1.3", () => {
    expect(nextEase(2.5, 5)).toBeCloseTo(2.6, 5);
    expect(nextEase(2.5, 3)).toBeCloseTo(2.36, 5);
    expect(nextEase(2.5, 0)).toBeCloseTo(1.7, 5);
    expect(nextEase(1.3, 0)).toBe(MIN_EASE);
  });

  it("resets repetitions on a failed recall and counts a lapse", () => {
    let s = review(undefined, "c", 5, t0);
    s = review(s, "c", 5, days(t0, 1));
    const failed = review(s, "c", 1, days(t0, 7));
    expect(failed.repetitions).toBe(0);
    expect(failed.interval_days).toBe(0);
    expect(failed.lapses).toBe(1);
    expect(new Date(failed.due_at).getTime() - days(t0, 7).getTime()).toBe(10 * 60 * 1000);
  });

  it("rejects invalid grades", () => {
    expect(() => review(undefined, "c", 7 as never, t0)).toThrow(RangeError);
  });

  it("maps buttons to grades", () => {
    expect(gradeForButton("again")).toBe(1);
    expect(gradeForButton("easy")).toBe(5);
  });

  it("builds a queue with due cards first then limited new cards", () => {
    const due = { ...newCardState("a", t0), due_at: days(t0, -2).toISOString() };
    const later = { ...newCardState("b", t0), due_at: days(t0, 5).toISOString() };
    const due2 = { ...newCardState("c", t0), due_at: days(t0, -1).toISOString() };
    const q = buildQueue(["a", "b", "c", "n1", "n2", "n3"], { a: due, b: later, c: due2 }, { now: t0, newLimit: 2 });
    expect(q).toEqual(["a", "c", "n1", "n2"]);
    expect(isDue(later, t0)).toBe(false);
    expect(isDue(undefined, t0)).toBe(true);
  });
});
