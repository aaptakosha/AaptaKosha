import { describe, expect, it } from "vitest";
import {
  defaultExamScope,
  examDayLabel,
  examPaceText,
  examPlan,
  examScopeContent,
  examScopeKey,
  examScopeName,
  examScopes,
  isDayKey,
  parseExamDates,
  parseExamScopeKey,
  withExamDate,
  withoutExamDate,
} from "../src/exam-plan";
import { emptyUserData, type QuizAttempt, type UserData } from "../src/userdata";
import type { Curriculum, CurriculumNode, RegistryEntry } from "../src/schema";

// --------------------------------------------------------------- fixtures

const SUBJECT = "AyUG-TEST";

const chapter = (n: number): RegistryEntry => ({
  content_id: `t.sutra.${String(n).padStart(2, "0")}`,
  kind: "samhita_chapter",
  path: `samhita/t.sutra.${String(n).padStart(2, "0")}.json`,
  text_id: "t",
  section_id: "sutrasthana",
  chapter_no: n,
  order: n,
});

const note = (id: string): RegistryEntry => ({ content_id: id, kind: "study_note", path: `notes/${id}.json`, order: 200 });

const set = (id: string, questions: number): RegistryEntry => ({
  content_id: id,
  kind: "assessment",
  path: `assessments/${id}.json`,
  subject_ids: [SUBJECT],
  question_count: questions,
  order: 300,
});

const ENTRIES: RegistryEntry[] = [
  ...[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(chapter),
  note("note.a"),
  note("note.b"),
  set("set.1", 20),
];

const unit = (id: string, refs: string[]): CurriculumNode => ({
  node_id: id,
  node_type: "unit",
  code: id,
  name: id,
  status: "live",
  content_refs: refs.map((r) => ({ id: r, role: "primary" as const })),
});

const CURRICULA: Curriculum[] = [
  {
    schema_version: 1,
    content_id: "curriculum.y1",
    kind: "curriculum",
    curriculum_id: "ncism-bams",
    version: "2021",
    year: 1,
    title_hi: "प्रथम वर्ष",
    title_en: "First year",
    source: { name: "NCISM" },
    subjects: [
      {
        subject_id: SUBJECT,
        name_en: "Test subject",
        nodes: [
          {
            node_id: `${SUBJECT}-p1`,
            node_type: "paper",
            code: "I",
            name: "Paper I",
            status: "live",
            children: [
              unit("u1", ["t.sutra.01", "t.sutra.02", "t.sutra.03", "t.sutra.04", "note.a", "set.1"]),
              unit("u2", ["t.sutra.05", "t.sutra.06", "t.sutra.07", "t.sutra.08", "note.b"]),
              // a unit with nothing linked yet: counted in the syllabus, not in the material
              unit("u3", []),
            ],
          },
        ],
      },
    ],
  },
];

const scope = { kind: "subject", subjectId: SUBJECT } as const;

/** Learner data with the given content ids read to the end, plus any quiz attempts. */
function dataWith(doneIds: string[] = [], attempts: QuizAttempt[] = []): UserData {
  const d = emptyUserData();
  for (const id of doneIds) d.progress[id] = { content_id: id, status: "completed", percent: 100, updated_at: "2026-12-02T00:00:00.000Z" };
  for (const a of attempts) d.attempts[a.id] = a;
  return d;
}

function attempt(id: string, assessment: string, answered: string[]): QuizAttempt {
  return {
    id,
    mode: "practice",
    assessment_id: assessment,
    subject_ids: [SUBJECT],
    total: answered.length,
    correct: answered.length,
    score: answered.length,
    max_score: answered.length,
    duration_seconds: 600,
    answers: Object.fromEntries(answered.map((q) => [q, "a"])),
    started_at: "2026-12-05T10:00:00.000Z",
    completed_at: "2026-12-05T10:10:00.000Z",
  };
}

const SET_ON = new Date("2026-12-01T10:00:00.000Z");

// ------------------------------------------------------------------ tests

describe("exam scopes and dates", () => {
  it("keys round-trip, and unknown keys are refused", () => {
    expect(examScopeKey({ kind: "year", year: 2 })).toBe("year:2");
    expect(examScopeKey(scope)).toBe(`subject:${SUBJECT}`);
    expect(parseExamScopeKey("year:2")).toEqual({ kind: "year", year: 2 });
    expect(parseExamScopeKey(`subject:${SUBJECT}`)).toEqual(scope);
    expect(parseExamScopeKey("year:9")).toBeUndefined();
    expect(parseExamScopeKey("something")).toBeUndefined();
    expect(parseExamScopeKey("subject:")).toBeUndefined();
  });

  it("saves one date per scope and removes it again", () => {
    const a = withExamDate(emptyUserData(), scope, "2027-01-20", SET_ON);
    expect(a.prefs.exam?.value).toEqual({ [`subject:${SUBJECT}`]: { date: "2027-01-20", set_at: SET_ON.toISOString() } });
    const b = withExamDate(a, { kind: "year", year: 1 }, "2027-02-10", SET_ON);
    expect(examScopes(b).map(examScopeKey)).toEqual([`year:1`, `subject:${SUBJECT}`]);
    const c = withoutExamDate(b, scope, SET_ON);
    expect(examScopes(c).map(examScopeKey)).toEqual(["year:1"]);
  });

  it("drops a malformed saved value instead of guessing a date", () => {
    expect(parseExamDates(undefined)).toEqual({});
    expect(parseExamDates("nope")).toEqual({});
    expect(parseExamDates({ "year:1": { date: "2027-02-31" } })).toEqual({});
    expect(parseExamDates({ "not-a-scope": { date: "2027-01-20" } })).toEqual({});
    expect(parseExamDates({ "year:1": { date: "2027-01-20" } }, SET_ON)).toEqual({
      "year:1": { date: "2027-01-20", set_at: SET_ON.toISOString() },
    });
  });

  it("accepts only real calendar days", () => {
    expect(isDayKey("2027-02-28")).toBe(true);
    expect(isDayKey("2027-02-29")).toBe(false);
    expect(isDayKey("20-01-2027")).toBe(false);
    expect(isDayKey(20)).toBe(false);
  });

  it("prints a day the same in both languages, without shifting the timezone", () => {
    expect(examDayLabel("en", "2027-03-20")).toBe("20 Mar 2027");
    expect(examDayLabel("hi", "2027-03-20")).toBe("20 मार्च 2027");
    expect(examDayLabel("en", "not-a-day")).toBe("not-a-day");
  });
});

describe("exam scope content", () => {
  it("counts only what the curriculum links, and reports breadth separately", () => {
    const c = examScopeContent(scope, ENTRIES, CURRICULA);
    expect(c.chapters).toHaveLength(8);
    expect(c.notes).toEqual(["note.a", "note.b"]);
    expect(c.question_sets).toEqual([{ id: "set.1", questions: 20 }]);
    expect(c.units).toEqual({ total: 3, with_material: 2 });
  });

  it("finds nothing for a subject that is not in the curriculum", () => {
    const c = examScopeContent({ kind: "subject", subjectId: "AyUG-NOPE" }, ENTRIES, CURRICULA);
    expect(c.chapters).toEqual([]);
    expect(c.notes).toEqual([]);
    expect(c.units).toEqual({ total: 0, with_material: 0 });
  });
});

describe("exam plan states", () => {
  it("says there is no date rather than inventing one", () => {
    const plan = examPlan(dataWith(), scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.status).toBe("no_date");
    expect(plan.exam_date).toBeUndefined();
    expect(examPaceText("en", plan)).toBeUndefined();
  });

  it("says the date has passed", () => {
    const data = withExamDate(dataWith(), scope, "2026-12-01", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.status).toBe("date_passed");
    expect(plan.days_left).toBe(-10);
  });

  it("says the paper is today", () => {
    const data = withExamDate(dataWith(), scope, "2026-12-11", SET_ON);
    expect(examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11").status).toBe("exam_today");
  });

  it("says nothing is recorded yet instead of guessing a pace", () => {
    const data = withExamDate(dataWith(), scope, "2027-01-20", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.status).toBe("no_progress");
    expect(plan.primary).toMatchObject({ kind: "chapters", total: 8, done: 0 });
  });

  it("says a scope has no material", () => {
    const data = withExamDate(emptyUserData(), { kind: "year", year: 3 }, "2027-01-20", SET_ON);
    expect(examPlan(data, { kind: "year", year: 3 }, ENTRIES, CURRICULA, "2026-12-11").status).toBe("no_content");
  });

  it("is on pace on the day the date is set", () => {
    const data = withExamDate(dataWith(["t.sutra.01"]), scope, "2027-01-20", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-01");
    expect(plan.elapsed_days).toBe(0);
    expect(plan.primary?.expected_done).toBe(0);
    expect(plan.status).toBe("on_pace");
  });

  it("is on pace while keeping up with the line", () => {
    // 8 chapters, 40 days from setting to the paper; 10 days in, the line is at 2.
    const data = withExamDate(dataWith(["t.sutra.01", "t.sutra.02"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.span_days).toBe(40);
    expect(plan.days_left).toBe(30);
    expect(plan.primary).toMatchObject({ total: 8, done: 2, remaining: 6, expected_done: 2, lag: 0 });
    expect(plan.primary?.per_day).toBe(1);
    expect(plan.status).toBe("on_pace");
  });

  it("keeps a one-item slip inside the quiet band", () => {
    const data = withExamDate(dataWith(["t.sutra.01"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.primary).toMatchObject({ expected_done: 2, done: 1, lag: 1 });
    expect(plan.status).toBe("on_pace"); // one chapter of eight is inside the quiet band
    expect(plan.behind_by).toBe(0);
  });

  it("is a little behind when a couple of items slip", () => {
    // 20 of 40 days in: the line is at 4 of 8 chapters.
    const data = withExamDate(dataWith(["t.sutra.01", "t.sutra.02"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-21");
    expect(plan.primary).toMatchObject({ expected_done: 4, done: 2, lag: 2 });
    expect(plan.status).toBe("slightly_behind");
    expect(plan.behind_by).toBe(2);
  });

  it("is behind when the line is well past, and says by how much", () => {
    const data = withExamDate(dataWith(["t.sutra.01"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-21");
    expect(plan.primary).toMatchObject({ expected_done: 4, done: 1, lag: 3 });
    expect(plan.status).toBe("behind");
    expect(plan.behind_by).toBe(3);
  });

  it("raises the daily target as the days run out, never scolding", () => {
    const data = withExamDate(dataWith(["t.sutra.01", "t.sutra.02"]), scope, "2027-01-10", SET_ON);
    const early = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    const late = examPlan(data, scope, ENTRIES, CURRICULA, "2027-01-09");
    expect(early.primary?.per_day).toBe(1); // 6 left in 30 days
    expect(late.primary?.per_day).toBe(6); // 6 left in 1 day
    expect(examPaceText("en", late)?.detail).toBe("Today: 6 chapters. The daily target already carries the catch-up, so it stays a little larger until the line is level.");
  });

  it("counts questions answered, once each, from the scope's own sets", () => {
    const data = withExamDate(
      dataWith([], [attempt("a1", "set.1", ["q1", "q2", "q3"]), attempt("a2", "set.1", ["q3", "q4"]), attempt("a3", "other.set", ["q9"])]),
      scope,
      "2027-01-10",
      SET_ON,
    );
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    const questions = plan.measures.find((m) => m.kind === "questions");
    expect(questions).toMatchObject({ total: 20, done: 4, remaining: 16 });
    expect(questions?.per_day).toBe(1); // 16 left in 30 days
  });

  it("counts notes read, and keeps chapters first when both exist", () => {
    const data = withExamDate(dataWith(["note.a"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.measures.map((m) => m.kind)).toEqual(["chapters", "notes", "questions"]);
    expect(plan.measures.find((m) => m.kind === "notes")).toMatchObject({ total: 2, done: 1 });
    expect(plan.primary?.kind).toBe("chapters");
  });

  it("says nothing is left when everything in the scope is read", () => {
    const all = ["t.sutra.01", "t.sutra.02", "t.sutra.03", "t.sutra.04", "t.sutra.05", "t.sutra.06", "t.sutra.07", "t.sutra.08", "note.a", "note.b"];
    const data = withExamDate(dataWith(all, [attempt("a1", "set.1", Array.from({ length: 20 }, (_, i) => `q${i}`))]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.primary?.remaining).toBe(0);
    expect(plan.primary?.per_day).toBe(0);
    expect(examPaceText("en", plan)).toEqual({ head: "On pace.", detail: "Nothing left here. Read something else, or rest." });
  });

  it("plans a whole year from every subject of that year", () => {
    const data = withExamDate(emptyUserData(), { kind: "year", year: 1 }, "2027-01-10", SET_ON);
    const plan = examPlan(data, { kind: "year", year: 1 }, ENTRIES, CURRICULA, "2026-12-11");
    expect(plan.content.chapters).toHaveLength(8);
    expect(plan.status).toBe("no_progress");
  });
});

describe("exam wording and scope choice", () => {
  it("opens on the nearest paper still ahead", () => {
    let data = withExamDate(emptyUserData(), { kind: "year", year: 1 }, "2027-03-01", SET_ON);
    data = withExamDate(data, scope, "2027-01-15", SET_ON);
    expect(defaultExamScope(data, CURRICULA, "2026-12-11")).toEqual(scope);
    expect(defaultExamScope(emptyUserData(), CURRICULA, "2026-12-11")).toEqual({ kind: "year", year: 1 });
  });

  it("names the scope from the curriculum", () => {
    expect(examScopeName("en", scope)).toBe(SUBJECT);
    expect(examScopeName("hi", { kind: "year", year: 2 })).toBe("पूरा वर्ष 2");
  });

  it("keeps the behind line calm and specific", () => {
    const data = withExamDate(dataWith(["t.sutra.01"]), scope, "2027-01-10", SET_ON);
    const plan = examPlan(data, scope, ENTRIES, CURRICULA, "2026-12-21");
    const text = examPaceText("en", plan);
    expect(text?.head).toBe("Behind the line by 3 chapters.");
    expect(text?.detail.startsWith("Today: 1 chapter.")).toBe(true);
    expect(text?.head).not.toMatch(/!/);
  });
});
