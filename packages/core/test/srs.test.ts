import { describe, expect, it } from "vitest";
import { buildQueue, type CardState, DEFAULT_EASE, gradeForButton, introducedOn, isDue, MIN_EASE, newCardState, newCardsIntroducedToday, nextDueAt, nextEase, review, studyQueue } from "../src/srs";
import { mergeUserData, emptyUserData, recordReview } from "../src/userdata";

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

  it("stamps introduced_at on the first review only", () => {
    const s1 = review(undefined, "c", 1, t0);
    expect(s1.introduced_at).toBe(t0.toISOString());
    const s2 = review(s1, "c", 4, days(t0, 1));
    expect(s2.introduced_at).toBe(t0.toISOString());
  });
});

describe("daily new-card cap", () => {
  const ids = Array.from({ length: 30 }, (_, i) => `n${i}`);
  const min = (d: Date, m: number) => new Date(d.getTime() + m * 60_000);

  it("counters drop as new cards are graded and the new pool does not refill", () => {
    let states: Record<string, CardState> = {};
    let q = studyQueue(ids, states, { now: t0, newLimit: 20 });
    expect([q.due, q.fresh, q.queue.length]).toEqual([0, 20, 20]);
    // grade three new cards Good, one Again, re-reading "now" after each grade
    let now = t0;
    for (const [i, g] of [[0, 4], [1, 4], [2, 4], [3, 1]] as const) {
      now = min(t0, i + 1);
      const id = q.queue[0]!;
      states = { ...states, [id]: review(states[id], id, g, now) };
      q = studyQueue(ids, states, { now, newLimit: 20 });
    }
    expect(q.introducedToday).toBe(4);
    expect(q.fresh).toBe(16);
    expect(q.due).toBe(0);
    expect(q.queue).not.toContain("n0");
    // the "Again" card returns once its relearn delay has passed, as a due card
    const later = min(now, 11);
    q = studyQueue(ids, states, { now: later, newLimit: 20 });
    expect(q.due).toBe(1);
    expect(q.queue[0]).toBe("n3");
    expect(q.fresh).toBe(16);
    expect(nextDueAt(ids, states, now)?.toISOString()).toBe(states.n3!.due_at);
  });

  it("stops offering new cards once the cap is used, and resets the next day", () => {
    let states: Record<string, CardState> = {};
    for (const id of ids.slice(0, 20)) states = { ...states, [id]: review(undefined, id, 4, t0) };
    const today = studyQueue(ids, states, { now: min(t0, 5), newLimit: 20 });
    expect([today.due, today.fresh, today.queue.length]).toEqual([0, 0, 0]);
    expect(buildQueue(ids, states, { now: min(t0, 5), newLimit: 20 })).toEqual([]);
    const tomorrow = studyQueue(ids, states, { now: days(t0, 1), newLimit: 20 });
    expect(tomorrow.due).toBe(20); // yesterday's cards are due (interval 1 day)
    expect(tomorrow.fresh).toBe(10); // only 10 unseen cards left
    expect(tomorrow.introducedToday).toBe(0);
  });

  it("counts cards introduced today in other decks against the cap", () => {
    const other = Object.fromEntries(["x1", "x2", "x3"].map((id) => [id, review(undefined, id, 4, t0)]));
    expect(newCardsIntroducedToday(other, t0)).toBe(3);
    expect(studyQueue(ids, other, { now: t0, newLimit: 20 }).fresh).toBe(17);
  });

  it("falls back to review history for synced states without introduced_at", () => {
    const { introduced_at: _drop, ...synced } = review(undefined, "s", 4, t0);
    void _drop;
    expect(introducedOn(synced, t0)).toBe(true);
    expect(introducedOn(synced, days(t0, 1))).toBe(false);
    const old: CardState = { ...newCardState("o", t0), repetitions: 3, interval_days: 15, last_reviewed_at: t0.toISOString() };
    expect(introducedOn(old, t0)).toBe(false);
  });

  it("keeps introduced_at through a merge with a server copy that lacks it", () => {
    const local = recordReview(emptyUserData(), "c", 4, t0);
    const { introduced_at: _x, ...serverCard } = review(local.cards.c, "c", 4, days(t0, 1));
    void _x;
    const remote = { ...emptyUserData(), cards: { c: serverCard as CardState } };
    const merged = mergeUserData(local, remote);
    expect(merged.cards.c!.repetitions).toBe(2);
    expect(merged.cards.c!.introduced_at).toBe(t0.toISOString());
  });
});

describe("sync of card states", () => {
  it("does not send the local-only introduced_at column", async () => {
    const { pushUserData } = await import("../src/sync");
    const sent: Record<string, Record<string, unknown>[]> = {};
    const client = {
      from: (table: string) => ({
        select: () => { throw new Error("unused"); },
        upsert: (rows: Record<string, unknown>[]) => {
          (sent[table] ??= []).push(...rows);
          return Promise.resolve({ error: null });
        },
      }),
    };
    const data = recordReview(emptyUserData(), "c", 4, t0);
    expect(data.cards.c!.introduced_at).toBeDefined();
    await pushUserData(client as never, "user-1", data);
    expect(sent.flashcard_reviews).toHaveLength(1);
    expect(sent.flashcard_reviews![0]).not.toHaveProperty("introduced_at");
    expect(sent.flashcard_reviews![0]).toMatchObject({ card_id: "c", user_id: "user-1", repetitions: 1 });
  });
});
