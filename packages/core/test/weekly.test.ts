import { describe, expect, it } from "vitest";
import {
  computeWeeklySummary,
  inWeek,
  previousWeekWindow,
  weekWindow,
  weeklyLine,
  weeklyRange,
  MOVE_POINTS,
  MIN_SUBJECT_QUESTIONS,
} from "../src/weekly";
import { emptyUserData, type QuizAttempt, type ProgressRecord, type UserData } from "../src/userdata";
import { addDays, dayKey } from "../src/dates";

/** Friday 26 December 2026, 6 pm local. */
const NOW = new Date(2026, 11, 26, 18, 0, 0);

function at(dayOffset: number, hour = 12): Date {
  const d = new Date(NOW);
  d.setDate(d.getDate() + dayOffset);
  d.setHours(hour, 0, 0, 0);
  return d;
}

function attempt(dayOffset: number, subjects: string[], opts: { total?: number; correct?: number; blank?: number } = {}): QuizAttempt {
  const total = opts.total ?? 10;
  const blank = opts.blank ?? 0;
  const answers: Record<string, string | null> = {};
  for (let i = 0; i < total; i++) answers[`q${i}`] = i < blank ? null : "A";
  const when = at(dayOffset);
  return {
    id: `a-${dayOffset}-${subjects.join("-")}-${total}-${opts.correct ?? 0}-${blank}`,
    mode: subjects.length > 1 ? "mock" : "practice",
    subject_ids: subjects,
    total,
    correct: opts.correct ?? 0,
    score: opts.correct ?? 0,
    max_score: total,
    duration_seconds: 300,
    answers,
    started_at: new Date(when.getTime() - 300_000).toISOString(),
    completed_at: when.toISOString(),
  };
}

function chapter(dayOffset: number, id: string, percent = 100): ProgressRecord {
  return {
    content_id: id,
    status: percent >= 100 ? "completed" : "started",
    percent,
    updated_at: at(dayOffset).toISOString(),
  };
}

function data(parts: { attempts?: QuizAttempt[]; progress?: ProgressRecord[]; days?: string[] }): UserData {
  const d = emptyUserData();
  for (const a of parts.attempts ?? []) d.attempts[a.id] = a;
  for (const p of parts.progress ?? []) d.progress[p.content_id] = p;
  for (const day of parts.days ?? []) d.study_days[day] = { day, minutes: 0, activities: 1, updated_at: `${day}T12:00:00.000Z` };
  return d;
}

describe("week windows", () => {
  it("covers today and the six days before it", () => {
    const w = weekWindow("2026-12-26");
    expect(w).toEqual({ start: "2026-12-20", end: "2026-12-26" });
  });

  it("puts the previous week right before this one", () => {
    expect(previousWeekWindow({ start: "2026-12-20", end: "2026-12-26" })).toEqual({ start: "2026-12-13", end: "2026-12-19" });
  });

  it("counts a timestamp by the learner's local day", () => {
    const w = { start: "2026-12-20", end: "2026-12-26" };
    expect(inWeek(new Date(2026, 11, 20, 0, 30).toISOString(), w)).toBe(true);
    expect(inWeek(new Date(2026, 11, 26, 23, 30).toISOString(), w)).toBe(true);
    expect(inWeek(new Date(2026, 11, 19, 23, 30).toISOString(), w)).toBe(false);
    expect(inWeek("", w)).toBe(false);
  });
});

describe("computeWeeklySummary", () => {
  it("says nothing for a week with no data", () => {
    const s = computeWeeklySummary(emptyUserData(), NOW);
    expect(s.has_data).toBe(false);
    expect(s.chapters.read).toBe(0);
    expect(s.questions.answered).toBe(0);
    expect(weeklyLine("en", s)).toBeNull();
    expect(weeklyLine("hi", s)).toBeNull();
  });

  it("counts chapters read this week, not before it", () => {
    const s = computeWeeklySummary(
      data({ progress: [chapter(-1, "ch.one"), chapter(-6, "ch.two", 40), chapter(-9, "ch.old")] }),
      NOW,
    );
    expect(s.chapters).toEqual({ read: 2, finished: 1, in_progress: 1 });
    expect(s.has_data).toBe(true);
  });

  it("only counts a chapter when the chapter ids are given", () => {
    const s = computeWeeklySummary(data({ progress: [chapter(-1, "ch.one"), chapter(-1, "note.some-note")] }), NOW, {
      chapterIds: new Set(["ch.one"]),
    });
    expect(s.chapters.read).toBe(1);
  });

  it("totals questions and accuracy over this week's attempts only", () => {
    const s = computeWeeklySummary(
      data({
        attempts: [
          attempt(-1, ["AyUG-KS"], { total: 10, correct: 8 }),
          attempt(-3, ["AyUG-KS"], { total: 10, correct: 6 }),
          attempt(-10, ["AyUG-KS"], { total: 10, correct: 1 }),
        ],
      }),
      NOW,
    );
    expect(s.questions).toEqual({ answered: 20, correct: 14, accuracy: 70 });
    expect(s.previous).toEqual({ answered: 10, accuracy: 10 });
  });

  it("counts only the questions actually answered in a timed test", () => {
    const s = computeWeeklySummary(data({ attempts: [attempt(-2, ["AyUG-KS", "AyUG-RS"], { total: 10, correct: 4, blank: 4 })] }), NOW);
    expect(s.questions.answered).toBe(6);
    expect(s.questions.accuracy).toBe(67);
  });

  it("attributes single-subject sets to a subject and leaves mixed tests in the total", () => {
    const s = computeWeeklySummary(
      data({
        attempts: [
          attempt(-1, ["AyUG-KS"], { total: 10, correct: 5 }),
          attempt(-2, ["AyUG-KS"], { total: 10, correct: 7 }),
          attempt(-3, ["AyUG-RS"], { total: 20, correct: 15 }),
          attempt(-4, ["AyUG-KS", "AyUG-RS"], { total: 10, correct: 5 }),
        ],
      }),
      NOW,
    );
    expect(s.questions.answered).toBe(50);
    expect(s.subjects.map((x) => x.subject_id)).toEqual(["AyUG-KS", "AyUG-RS"]);
    const ks = s.subjects.find((x) => x.subject_id === "AyUG-KS")!;
    expect(ks).toMatchObject({ questions: 20, correct: 12, accuracy: 60 });
  });

  it("reports week-on-week movement only when both weeks have enough questions", () => {
    const s = computeWeeklySummary(
      data({
        attempts: [
          attempt(-1, ["AyUG-KS"], { total: 10, correct: 8 }),
          attempt(-8, ["AyUG-KS"], { total: 10, correct: 5 }),
          attempt(-2, ["AyUG-RS"], { total: 4, correct: 4 }),
          attempt(-9, ["AyUG-RS"], { total: 4, correct: 1 }),
        ],
      }),
      NOW,
    );
    const ks = s.subjects.find((x) => x.subject_id === "AyUG-KS")!;
    expect(ks.previous_accuracy).toBe(50);
    expect(ks.change).toBe(30);
    const rs = s.subjects.find((x) => x.subject_id === "AyUG-RS")!;
    expect(rs.change).toBeUndefined();
    expect(rs.questions).toBeLessThan(MIN_SUBJECT_QUESTIONS);
  });

  it("keeps small wobbles out of the moves list and orders the rest by size", () => {
    const s = computeWeeklySummary(
      data({
        attempts: [
          attempt(-1, ["AyUG-KS"], { total: 10, correct: 8 }),
          attempt(-8, ["AyUG-KS"], { total: 10, correct: 6 }),
          attempt(-2, ["AyUG-RS"], { total: 10, correct: 5 }),
          attempt(-9, ["AyUG-RS"], { total: 10, correct: 9 }),
          attempt(-3, ["AyUG-DG"], { total: 10, correct: 7 }),
          attempt(-10, ["AyUG-DG"], { total: 10, correct: 7 }),
        ],
      }),
      NOW,
    );
    expect(s.moves.map((m) => [m.subject_id, m.change])).toEqual([
      ["AyUG-RS", -40],
      ["AyUG-KS", 20],
    ]);
    expect(Math.abs(s.moves[0]!.change!)).toBeGreaterThanOrEqual(MOVE_POINTS);
  });

  it("counts study days and practice minutes inside the week", () => {
    const d = data({ days: [dayKey(at(-1)), dayKey(at(-4)), dayKey(at(-8))] });
    d.study_days[dayKey(at(-1))] = { day: dayKey(at(-1)), minutes: 12, activities: 1, updated_at: "" };
    const s = computeWeeklySummary(d, NOW);
    expect(s.days_studied).toBe(2);
    expect(s.minutes).toBe(12);
    expect(s.has_data).toBe(true);
  });
});

describe("weeklyLine", () => {
  const withChaptersAndQuestions = data({
    progress: [chapter(-1, "ch.one"), chapter(-2, "ch.two")],
    attempts: [attempt(-1, ["AyUG-KS"], { total: 10, correct: 8 }), attempt(-2, ["AyUG-KS"], { total: 10, correct: 6 })],
  });

  it("reads as one sentence in English", () => {
    const s = computeWeeklySummary(withChaptersAndQuestions, NOW);
    expect(weeklyLine("en", s)).toBe("2 chapters, 20 questions at 70% accuracy.");
  });

  it("reads as one sentence in Hindi", () => {
    const s = computeWeeklySummary(withChaptersAndQuestions, NOW);
    expect(weeklyLine("hi", s)).toBe("2 अध्याय, 20 प्रश्न, 70% सटीकता।");
  });

  it("mentions the biggest move", () => {
    const s = computeWeeklySummary(
      data({
        attempts: [
          attempt(-1, ["AyUG-DG"], { total: 10, correct: 9 }),
          attempt(-8, ["AyUG-DG"], { total: 10, correct: 5 }),
        ],
      }),
      NOW,
    );
    expect(weeklyLine("en", s)).toBe("10 questions at 90% accuracy. Dravyaguna Vijnana up 40 points.");
    expect(weeklyLine("hi", s)).toBe("10 प्रश्न, 90% सटीकता। द्रव्यगुण विज्ञान में 40% सुधार।");
  });

  it("speaks about reading alone, and about study days alone", () => {
    const reading = computeWeeklySummary(data({ progress: [chapter(-2, "ch.one", 30)] }), NOW);
    expect(weeklyLine("en", reading)).toBe("1 chapter read.");
    const days = computeWeeklySummary(data({ days: [dayKey(at(-1)), dayKey(at(-2))] }), NOW);
    expect(weeklyLine("en", days)).toBe("2 days of study.");
  });
});

describe("the week's label", () => {
  it("names the range once, and both months when the week crosses one", () => {
    const s = computeWeeklySummary(data({ days: [dayKey(at(-1))] }), NOW);
    expect(weeklyRange("en", s)).toBe("20 – 26 Dec");
    const across = { ...s, window: { start: "2026-11-28", end: "2026-12-04" } };
    expect(weeklyRange("en", across)).toBe("28 Nov – 4 Dec");
    expect(weeklyRange("hi", across)).toBe("28 नव॰ – 4 दिस॰");
  });
});

describe("day arithmetic used by the window", () => {
  it("walks back across a month boundary", () => {
    expect(addDays("2027-01-03", -6)).toBe("2026-12-28");
  });
});
