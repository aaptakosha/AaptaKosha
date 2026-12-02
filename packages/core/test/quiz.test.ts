import { describe, expect, it } from "vitest";
import type { Assessment, Question } from "../src/schema";
import { buildMockTest, formatClock, optionLetter, questionPool, remainingSeconds, scoreQuiz, withShuffledOptions } from "../src/quiz";

const q = (id: string, correct: string, points = 1): Question => ({
  question_id: id,
  prompt_hi: "प्रश्न",
  options: ["a", "b", "c", "d"].map((o) => ({ option_id: o, text_hi: o })),
  correct_option_ids: [correct],
  points,
});

describe("scoreQuiz", () => {
  const qs = [q("q1", "a"), q("q2", "b"), q("q3", "c", 2)];
  it("counts correct, incorrect and unanswered", () => {
    const s = scoreQuiz(qs, { q1: "a", q2: "c" });
    expect(s).toMatchObject({ total: 3, correct: 1, incorrect: 1, unanswered: 1, score: 1, max_score: 4, percent: 25 });
    expect(s.results[1]).toMatchObject({ is_correct: false, selected: "c" });
  });
  it("supports negative marking without going below 0%", () => {
    const s = scoreQuiz(qs, { q1: "b", q2: "c", q3: "a" }, { negativeMarking: 0.25 });
    expect(s.score).toBe(-1);
    expect(s.percent).toBe(0);
  });
  it("handles an empty quiz", () => {
    expect(scoreQuiz([], {}).percent).toBe(0);
  });
});

describe("mock test", () => {
  const mk = (id: string, subject: string, n: number): Assessment => ({
    schema_version: 1,
    content_id: id,
    kind: "assessment",
    title_hi: id,
    subject_id: subject,
    chapter_ref: id,
    mode: "x",
    status: "published",
    questions: Array.from({ length: n }, (_, i) => q(`${id}.q${i}`, "a")),
  });
  const pool = questionPool([mk("ch.one", "S1", 10), mk("ch.two", "S1", 10), mk("ch.three", "S2", 10)]);

  it("filters the pool by subject", () => {
    expect(questionPool([mk("ch.one", "S1", 3), mk("ch.two", "S2", 4)], ["S2"])).toHaveLength(4);
  });
  it("is reproducible for a seed and spreads across chapters", () => {
    const a = buildMockTest(pool, { count: 9, seed: "seed-1" });
    const b = buildMockTest(pool, { count: 9, seed: "seed-1" });
    expect(a.questions.map((x) => x.question_id)).toEqual(b.questions.map((x) => x.question_id));
    const perChapter = new Set(a.questions.map((x) => x.chapter_ref));
    expect(perChapter.size).toBe(3);
    expect(new Set(a.questions.map((x) => x.question_id)).size).toBe(9);
    expect(a.duration_seconds).toBe(9 * 60);
  });
  it("caps the count at the pool size", () => {
    expect(buildMockTest(pool, { count: 500, seed: 1 }).questions).toHaveLength(30);
  });
  it("computes the timer", () => {
    expect(remainingSeconds(0, 60, 15_500)).toBe(45);
    expect(remainingSeconds(0, 60, 120_000)).toBe(0);
    expect(formatClock(605)).toBe("10:05");
  });
});

describe("option shuffle", () => {
  const base = Array.from({ length: 40 }, (_, i) => q(`s.q${i}`, "a"));
  it("is stable for the same attempt seed and keeps option ids", () => {
    const a = withShuffledOptions(base, "attempt-1");
    const b = withShuffledOptions(base, "attempt-1");
    expect(a.map((x) => x.options.map((o) => o.option_id))).toEqual(b.map((x) => x.options.map((o) => o.option_id)));
    for (const x of a) expect([...x.options.map((o) => o.option_id)].sort()).toEqual(["a", "b", "c", "d"]);
    expect(scoreQuiz(a, Object.fromEntries(a.map((x) => [x.question_id, "a"]))).correct).toBe(40);
  });
  it("spreads the correct answer across positions and changes with the seed", () => {
    const a = withShuffledOptions(base, "attempt-1");
    const pos = new Set(a.map((x) => x.options.findIndex((o) => o.option_id === "a")));
    expect(pos.size).toBe(4);
    const c = withShuffledOptions(base, "attempt-2");
    expect(c.map((x) => x.options[0]!.option_id)).not.toEqual(a.map((x) => x.options[0]!.option_id));
  });
  it("shuffles mock tests by default", () => {
    const pool = questionPool([{ schema_version: 1, content_id: "c", kind: "assessment", title_hi: "c", subject_id: "S", mode: "x", status: "p", questions: base }]);
    const t = buildMockTest(pool, { count: 40, seed: "m" });
    expect(new Set(t.questions.map((x) => x.options.findIndex((o) => o.option_id === "a"))).size).toBe(4);
    const plain = buildMockTest(pool, { count: 40, seed: "m", shuffleOptions: false });
    expect(plain.questions.every((x) => x.options[0]!.option_id === "a")).toBe(true);
  });
  it("labels options by position", () => {
    expect([0, 1, 2, 3].map(optionLetter).join("")).toBe("ABCD");
  });
});
