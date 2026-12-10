import { describe, expect, it } from "vitest";
import { aiapgetYears, bestScore, deckProgress, groupBySubject, scoreMatch, subjectSummary } from "../src/study-cards";
import type { RegistryEntry } from "../src/schema";
import type { QuizAttempt } from "../src/userdata";

const att = (over: Partial<QuizAttempt>): QuizAttempt => ({
  id: Math.random().toString(36),
  mode: "practice",
  subject_ids: [],
  total: 10,
  correct: 5,
  score: 5,
  max_score: 10,
  duration_seconds: 60,
  answers: {},
  started_at: "2026-12-01T00:00:00Z",
  completed_at: "2026-12-01T00:01:00Z",
  ...over,
});

const reg = (id: string, over: Partial<RegistryEntry> = {}): RegistryEntry => ({ content_id: id, kind: "assessment", path: `${id}.json`, order: 1, ...over });

describe("study cards", () => {
  it("best score per assessment and subject", () => {
    const a = { x: att({ assessment_id: "t1", score: 7 }), y: att({ assessment_id: "t1", score: 9 }), z: att({ subject_ids: ["S"], score: 4 }), m: att({ mode: "mock", score: -2 }) };
    expect(bestScore(a, scoreMatch.assessment(["t1"]))).toEqual({ best: 90, attempts: 2 });
    expect(bestScore(a, scoreMatch.subject("S"))).toEqual({ best: 40, attempts: 1 });
    expect(bestScore(a, scoreMatch.mock())).toEqual({ best: 0, attempts: 1 });
    expect(bestScore({}, scoreMatch.mock())).toEqual({ best: 0, attempts: 0 });
  });

  it("groups AIAPGET parts by year, newest first", () => {
    const ys = aiapgetYears([reg("aiapget.2022.ayurveda.02", { question_count: 3 }), reg("aiapget.2022.ayurveda.01", { question_count: 2 }), reg("aiapget.2025.ayurveda.01"), reg("charaka.sutra.01.revision")]);
    expect(ys.map((y) => y.year)).toEqual([2025, 2022]);
    expect(ys[1]!.parts.map((p) => p.content_id)).toEqual(["aiapget.2022.ayurveda.01", "aiapget.2022.ayurveda.02"]);
    expect(ys[1]!.questions).toBe(5);
  });

  it("summarises a subject's papers and units", () => {
    const entries = new Map([["n1", reg("n1", { kind: "study_note" })], ["q1", reg("q1", { question_count: 12 })]]);
    const s = subjectSummary(
      {
        subject_id: "S",
        name_en: "S",
        nodes: [
          { node_id: "p1", node_type: "paper", code: "I", name: "Paper I", status: "x", children: [
            { node_id: "u1", node_type: "unit", code: "1", name: "U1", status: "x", content_ids: ["n1"], children: [{ node_id: "t1", node_type: "topic", code: "1.1", name: "T", status: "x", content_ids: ["q1"] }] },
            { node_id: "u2", node_type: "unit", code: "2", name: "U2", status: "x" },
          ] },
        ],
      },
      (id) => entries.get(id),
    );
    expect(s.units).toBe(2);
    expect(s.liveUnits).toBe(1);
    expect(s.papers[0]!.units[0]).toMatchObject({ topics: 1, notes: 1, mcq: 12, live: true });
    expect(s.papers[0]!.units[1]!.live).toBe(false);
  });

  it("deck progress counts new, due and mastered", () => {
    const now = new Date("2026-12-10T00:00:00Z");
    const p = deckProgress(["a", "b", "c"], { a: { card_id: "a", ease: 2.5, interval_days: 30, repetitions: 4, due_at: "2027-01-01T00:00:00Z", lapses: 0, last_reviewed_at: "2026-12-01T00:00:00Z" } as never }, now);
    expect(p).toMatchObject({ total: 3, fresh: 2, due: 0, mastered: 1, masteredPercent: 33 });
  });

  it("groups by subject in curriculum order", () => {
    const g = groupBySubject(["a:B", "b:A", "c"], (s) => s.split(":")[1], ["A", "B"]);
    expect(g.map((x) => x.subject)).toEqual(["A", "B", "other"]);
  });
});
