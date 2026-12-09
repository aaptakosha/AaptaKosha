/** MCQ scoring and mock-test assembly. */
import type { Assessment, Question } from "./schema";
import { seededRandom, shuffle } from "./random";

export type Answers = Readonly<Record<string, string | null | undefined>>;

export type QuestionResult = {
  question_id: string;
  selected: string | null;
  correct_option_ids: string[];
  is_correct: boolean;
  points_awarded: number;
  points_possible: number;
};

export type QuizScore = {
  total: number;
  answered: number;
  correct: number;
  incorrect: number;
  unanswered: number;
  score: number;
  max_score: number;
  /** 0–100, rounded to one decimal */
  percent: number;
  results: QuestionResult[];
};

/** Negative marking is off by default; pass e.g. 0.25 to deduct a quarter point per wrong answer. */
export type ScoreOptions = { negativeMarking?: number };

export function isCorrect(question: Question, selected: string | null | undefined): boolean {
  return selected != null && question.correct_option_ids.includes(selected);
}

/** "official" unless the question says its answer was dropped or never published. */
export function answerStatus(question: Pick<Question, "answer_status">): "official" | "dropped" | "not_published" {
  return question.answer_status ?? "official";
}

/** Only questions with an official answer can be marked right or wrong. */
export function hasOfficialAnswer(question: Pick<Question, "answer_status">): boolean {
  return answerStatus(question) === "official";
}

export function scoreQuiz(questions: readonly Question[], answers: Answers, opts: ScoreOptions = {}): QuizScore {
  const neg = opts.negativeMarking ?? 0;
  let score = 0;
  let max = 0;
  let correct = 0;
  let incorrect = 0;
  let unanswered = 0;
  const results: QuestionResult[] = questions.map((q) => {
    const selected = answers[q.question_id] ?? null;
    const ok = isCorrect(q, selected);
    if (!hasOfficialAnswer(q)) {
      // dropped / unpublished answers are not marked in practice; they still show in the review
      if (selected == null) unanswered++;
      return { question_id: q.question_id, selected, correct_option_ids: q.correct_option_ids, is_correct: false, points_awarded: 0, points_possible: 0 };
    }
    max += q.points;
    let awarded = 0;
    if (selected == null) unanswered++;
    else if (ok) {
      correct++;
      awarded = q.points;
    } else {
      incorrect++;
      awarded = -neg * q.points;
    }
    score += awarded;
    return {
      question_id: q.question_id,
      selected,
      correct_option_ids: q.correct_option_ids,
      is_correct: ok,
      points_awarded: awarded,
      points_possible: q.points,
    };
  });
  const rounded = Math.round(score * 100) / 100;
  return {
    total: questions.length,
    answered: questions.length - unanswered,
    correct,
    incorrect,
    unanswered,
    score: rounded,
    max_score: max,
    percent: max === 0 ? 0 : Math.round((Math.max(0, rounded) / max) * 1000) / 10,
    results,
  };
}

export type PoolQuestion = Question & { assessment_id: string; subject_id: string; chapter_ref?: string };

export function questionPool(assessments: readonly Assessment[], subjectIds?: readonly string[]): PoolQuestion[] {
  const wanted = subjectIds && subjectIds.length ? new Set(subjectIds) : null;
  return assessments
    .filter((a) => !wanted || wanted.has(a.subject_id))
    .flatMap((a) =>
      a.questions.map((q) => ({ ...q, assessment_id: a.content_id, subject_id: a.subject_id, chapter_ref: a.chapter_ref })),
    );
}

/**
 * Options in a stable random order for one attempt. The same (seed, question)
 * pair always gives the same order, so a page reload or the answer review
 * shows what the learner saw; a new attempt (new seed) reshuffles.
 * Option ids are untouched, so answers and scoring keep working.
 */
export function shuffledOptions<Q extends Question>(question: Q, seed: string | number): Q {
  const rand = seededRandom(`${seed}:${question.question_id}`);
  return { ...question, options: shuffle(question.options, rand) };
}

export function withShuffledOptions<Q extends Question>(questions: readonly Q[], seed: string | number): Q[] {
  return questions.map((q) => shuffledOptions(q, seed));
}

/** Letter shown next to an option, by its displayed position (never its stored id). */
export function optionLetter(index: number): string {
  return String.fromCharCode(65 + index);
}

/** The timed mock test's shape, shared by every screen that starts or describes it. */
export const MOCK_TEST = { count: 50, secondsPerQuestion: 60 } as const;

/** Questions a mock test will actually have, given the pool it draws from. */
export function mockTestSize(poolSize: number, count: number = MOCK_TEST.count): number {
  return Math.max(0, Math.min(count, poolSize));
}

export type MockTestOptions = {
  count: number;
  /** seconds per question used to size the timer (default 60) */
  secondsPerQuestion?: number;
  seed?: string | number;
  /** default true: options are shuffled per question with the test seed */
  shuffleOptions?: boolean;
};

export type MockTest = {
  seed: string | number;
  duration_seconds: number;
  questions: PoolQuestion[];
};

/**
 * Pick `count` questions spread across chapters (round-robin over chapters,
 * shuffled with a seed so a test can be reproduced or reviewed later).
 */
export function buildMockTest(allPool: readonly PoolQuestion[], opts: MockTestOptions): MockTest {
  const pool = allPool.filter(hasOfficialAnswer);
  const seed = opts.seed ?? Date.now();
  const rand = seededRandom(String(seed));
  const byChapter = new Map<string, PoolQuestion[]>();
  for (const q of shuffle(pool, rand)) {
    const key = q.chapter_ref ?? q.assessment_id;
    const list = byChapter.get(key) ?? [];
    list.push(q);
    byChapter.set(key, list);
  }
  const buckets = shuffle([...byChapter.values()], rand);
  const picked: PoolQuestion[] = [];
  const target = Math.min(opts.count, pool.length);
  while (picked.length < target) {
    for (const b of buckets) {
      const q = b.shift();
      if (q) picked.push(q);
      if (picked.length >= target) break;
    }
  }
  const questions = opts.shuffleOptions === false ? picked : withShuffledOptions(picked, seed);
  return { seed, duration_seconds: target * (opts.secondsPerQuestion ?? 60), questions };
}

export function remainingSeconds(startedAtMs: number, durationSeconds: number, nowMs: number = Date.now()): number {
  return Math.max(0, Math.ceil(durationSeconds - (nowMs - startedAtMs) / 1000));
}

export function formatClock(totalSeconds: number): string {
  const s = Math.max(0, Math.floor(totalSeconds));
  const m = Math.floor(s / 60);
  return `${String(m).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
}

// ------------------------------------------------------------ full exam papers

export type PaperMarking = { correct: number; wrong: number };

export type PaperScore = {
  total: number;
  /** questions with an official answer (scored +correct / wrong) */
  keyed: number;
  correct: number;
  incorrect: number;
  /** keyed questions left blank */
  unanswered: number;
  /** dropped by the examiner: full marks to everyone */
  dropped: number;
  /** answer never officially published: not scored */
  unkeyed: number;
  attempted: number;
  score: number;
  max_score: number;
};

/**
 * Exam-style marking for a full previous-year paper (AIAPGET: +4 / −1, blank 0).
 * Dropped questions earn full marks whatever was chosen (the examiner awarded them to every
 * candidate); questions whose answer was never published are left out of the score.
 */
export function scorePaper(questions: readonly Question[], answers: Answers, marking: PaperMarking): PaperScore {
  const s: PaperScore = { total: questions.length, keyed: 0, correct: 0, incorrect: 0, unanswered: 0, dropped: 0, unkeyed: 0, attempted: 0, score: 0, max_score: 0 };
  for (const q of questions) {
    const selected = answers[q.question_id] ?? null;
    if (selected != null) s.attempted++;
    const status = answerStatus(q);
    if (status === "not_published") {
      s.unkeyed++;
      continue;
    }
    s.max_score += marking.correct;
    if (status === "dropped") {
      s.dropped++;
      s.score += marking.correct;
      continue;
    }
    s.keyed++;
    if (selected == null) s.unanswered++;
    else if (isCorrect(q, selected)) {
      s.correct++;
      s.score += marking.correct;
    } else {
      s.incorrect++;
      s.score += marking.wrong;
    }
  }
  return s;
}

type PaperInfo = NonNullable<Assessment["paper"]>;

/** Stable key for one exam paper, shared by all its parts, e.g. "aiapget-2024-ayurveda". */
export function paperKey(p: Pick<PaperInfo, "exam" | "year" | "stream">): string {
  return `${p.exam}-${p.year}-${p.stream}`.toLowerCase().replace(/[^a-z0-9]+/g, "-");
}

export type FullPaper = { key: string; paper: PaperInfo; parts: string[]; questions: PoolQuestion[] };

/**
 * Join the parts of each exam paper (assessments with the same paper key) into one paper,
 * questions in the original order. Assessments without `paper` are ignored.
 */
export function assemblePapers(assessments: readonly Assessment[]): FullPaper[] {
  const byKey = new Map<string, Assessment[]>();
  for (const a of assessments) {
    if (!a.paper) continue;
    const k = paperKey(a.paper);
    byKey.set(k, [...(byKey.get(k) ?? []), a]);
  }
  const out: FullPaper[] = [];
  for (const [key, parts] of byKey) {
    parts.sort((x, y) => x.paper!.part - y.paper!.part);
    const questions = questionPool(parts).sort((x, y) => (x.source_number ?? 0) - (y.source_number ?? 0));
    const first = parts[0]!.paper!;
    out.push({ key, paper: { ...first, part: 1, parts: parts.length }, parts: parts.map((p) => p.content_id), questions });
  }
  return out.sort((x, y) => y.paper.year - x.paper.year);
}
