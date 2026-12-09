import { describe, expect, it } from "vitest";
import { Assessment as AssessmentSchema, type Assessment, type Question } from "../src/schema";
import { assemblePapers, buildMockTest, paperKey, questionPool, scorePaper, scoreQuiz } from "../src/quiz";

const q = (id: string, n: number, extra: Partial<Question> = {}): Question => ({
  question_id: id,
  prompt_hi: "Q",
  options: ["o1", "o2", "o3", "o4"].map((o) => ({ option_id: o, text_hi: o })),
  correct_option_ids: ["o1"],
  points: 1,
  source_number: n,
  ...extra,
});

const paper = (part: number, parts = 2) => ({
  exam: "AIAPGET",
  year: 2024,
  stream: "Ayurveda",
  exam_date: "2024-07-06",
  total_questions: 4,
  duration_minutes: 120,
  marks_correct: 4,
  marks_wrong: -1,
  part,
  parts,
  attribution: "Question paper published by NTA; answers from NTA final answer key",
  answer_key: "final" as const,
});

const set = (id: string, part: number, questions: Question[]): Assessment => ({
  schema_version: 1,
  content_id: id,
  kind: "assessment",
  title_hi: id,
  subject_id: "AIAPGET",
  mode: "pyq",
  status: "published",
  paper: paper(part),
  questions,
});

describe("scorePaper (+4 / −1)", () => {
  const qs = [
    q("a", 1),
    q("b", 2, { correct_option_ids: ["o1", "o4"] }),
    q("c", 3),
    q("d", 4),
    q("e", 5, { correct_option_ids: [], answer_status: "dropped" }),
    q("f", 6, { correct_option_ids: [], answer_status: "not_published" }),
  ];
  it("adds 4 per right answer, takes 1 per wrong answer, 0 for blank", () => {
    const s = scorePaper(qs, { a: "o1", b: "o4", c: "o2" }, { correct: 4, wrong: -1 });
    expect(s).toMatchObject({ total: 6, keyed: 4, correct: 2, incorrect: 1, unanswered: 1, attempted: 3 });
    // 4 + 4 − 1 + 0 + dropped 4
    expect(s.score).toBe(11);
    expect(s.max_score).toBe(20);
  });
  it("gives dropped questions full marks whatever was chosen and leaves unpublished ones out", () => {
    const s = scorePaper(qs, { e: "o3", f: "o2" }, { correct: 4, wrong: -1 });
    expect(s.dropped).toBe(1);
    expect(s.unkeyed).toBe(1);
    expect(s.score).toBe(4);
    expect(s.attempted).toBe(2);
  });
  it("a paper with no published key scores nothing and marks nothing wrong", () => {
    const s = scorePaper([qs[5]!], { f: "o1" }, { correct: 4, wrong: -1 });
    expect(s).toMatchObject({ score: 0, max_score: 0, incorrect: 0, unkeyed: 1 });
  });
});

describe("unofficial answers in practice and mock tests", () => {
  it("scoreQuiz does not mark dropped or unpublished questions", () => {
    const s = scoreQuiz([q("a", 1), q("f", 2, { correct_option_ids: [], answer_status: "not_published" })], { a: "o1", f: "o1" });
    expect(s).toMatchObject({ correct: 1, incorrect: 0, max_score: 1 });
  });
  it("mock tests only draw questions that have an official answer", () => {
    const a = set("x.01", 1, [q("x.01.q1", 1), q("x.01.q2", 2, { correct_option_ids: [], answer_status: "not_published" })]);
    const t = buildMockTest(questionPool([a]), { count: 10, seed: 1 });
    expect(t.questions.map((x) => x.question_id)).toEqual(["x.01.q1"]);
  });
});

describe("assemblePapers", () => {
  it("joins the parts of one paper in question order", () => {
    const p2 = set("aiapget.2024.ayurveda.02", 2, [q("p2.q4", 4), q("p2.q3", 3)]);
    const p1 = set("aiapget.2024.ayurveda.01", 1, [q("p1.q1", 1), q("p1.q2", 2)]);
    const full = assemblePapers([p2, p1])[0]!;
    expect(full.key).toBe("aiapget-2024-ayurveda");
    expect(full.parts).toEqual(["aiapget.2024.ayurveda.01", "aiapget.2024.ayurveda.02"]);
    expect(full.questions.map((x) => x.source_number)).toEqual([1, 2, 3, 4]);
    expect(full.paper.duration_minutes).toBe(120);
  });
  it("ignores assessments that are not exam papers", () => {
    const { paper: _p, ...plain } = set("c", 1, [q("c.q1", 1)]);
    expect(assemblePapers([plain])).toEqual([]);
  });
  it("paperKey is url-safe", () => {
    expect(paperKey({ exam: "AIAPGET", year: 2019, stream: "Ayurveda" })).toBe("aiapget-2019-ayurveda");
  });
});

describe("schema: answer status", () => {
  const base = set("s", 1, []);
  it("rejects an official question without a correct option", () => {
    expect(AssessmentSchema.safeParse({ ...base, questions: [q("s.q1", 1, { correct_option_ids: [] })] }).success).toBe(false);
  });
  it("accepts a not-published question without a correct option", () => {
    expect(AssessmentSchema.safeParse({ ...base, questions: [q("s.q1", 1, { correct_option_ids: [], answer_status: "not_published" })] }).success).toBe(true);
  });
  it("rejects a not-published question that carries an answer", () => {
    expect(AssessmentSchema.safeParse({ ...base, questions: [q("s.q1", 1, { answer_status: "not_published" })] }).success).toBe(false);
  });
});
