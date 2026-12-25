"use client";
import { useEffect, useMemo, useRef, useState } from "react";
import {
  buildMockTest,
  countLabel,
  formatClock,
  newId,
  optionLetter,
  recordAttempt,
  remainingSeconds,
  scoreQuiz,
  withShuffledOptions,
  type PoolQuestion,
  type QuizScore,
} from "@aaptakosha/core";
import { OptionMark } from "./option-mark";
import { useLocale, useUserData } from "./providers";

export type VerseHint = { chapter_id: string; label: string; sanskrit: string; anuvad_hi?: string };

type Props = {
  questions: PoolQuestion[];
  /** verse/unit ref → short source text for explanations */
  hints: Record<string, VerseHint>;
  mode: "practice" | "mock";
  assessmentId?: string;
  subjectIds: string[];
  /** mock tests only */
  mock?: { count: number; secondsPerQuestion: number };
};

/**
 * Practice mode: answer one question at a time with instant feedback.
 * Mock mode: timed, answers revealed only after submitting.
 */
export function Quiz({ questions: all, hints, mode, assessmentId, subjectIds, mock }: Props) {
  const { t, locale } = useLocale();
  const { update } = useUserData();
  const [seed, setSeed] = useState<string | null>(null);
  const [started, setStarted] = useState(mode === "practice");
  const [startedAt, setStartedAt] = useState(() => Date.now());
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string | null>>({});
  const [revealed, setRevealed] = useState<Record<string, boolean>>({});
  const [result, setResult] = useState<QuizScore | null>(null);
  const [now, setNow] = useState(() => Date.now());
  const saved = useRef(false);

  // Each attempt gets its own seed (set after mount, so server and client HTML agree):
  // options are shuffled once per attempt and stay put on re-render and in the review.
  useEffect(() => {
    if (mode === "practice") setSeed(newId());
  }, [mode]);
  const test = useMemo(() => {
    if (mode !== "mock" || !mock || !seed) return null;
    return buildMockTest(all, { count: mock.count, secondsPerQuestion: mock.secondsPerQuestion, seed });
  }, [mode, mock, all, seed]);
  const practice = useMemo(() => (mode === "practice" && seed ? withShuffledOptions(all, seed) : null), [mode, all, seed]);
  const questions = test ? test.questions : (practice ?? []);
  const q = questions[index];
  const left = test ? remainingSeconds(startedAt, test.duration_seconds, now) : 0;

  useEffect(() => {
    if (!test || result) return;
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, [test, result]);

  const finish = () => {
    const score = scoreQuiz(questions, answers);
    setResult(score);
    if (!saved.current) {
      saved.current = true;
      const completed = new Date();
      update((d) =>
        recordAttempt(d, {
          id: newId(),
          mode,
          assessment_id: assessmentId,
          subject_ids: subjectIds,
          total: score.total,
          correct: score.correct,
          score: score.score,
          max_score: score.max_score,
          duration_seconds: Math.round((completed.getTime() - startedAt) / 1000),
          answers,
          started_at: new Date(startedAt).toISOString(),
          completed_at: completed.toISOString(),
        }),
      );
    }
  };

  useEffect(() => {
    if (test && started && !result && left === 0) finish();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [left, test, started, result]);

  const restart = () => {
    saved.current = false;
    setAnswers({});
    setRevealed({});
    setResult(null);
    setIndex(0);
    setStartedAt(Date.now());
    setNow(Date.now());
    setSeed(newId());
  };

  if (mode === "mock" && !started) {
    return (
      <div className="card center">
        <p className="lead">
          {countLabel(locale, Math.min(mock?.count ?? 0, all.length), "questions")} · {formatClock(Math.min(mock?.count ?? 0, all.length) * (mock?.secondsPerQuestion ?? 60))}
        </p>
        <button type="button" className="btn" onClick={() => { setSeed(newId()); setStarted(true); setStartedAt(Date.now()); setNow(Date.now()); }}>
          {t("start")}
        </button>
      </div>
    );
  }

  if (result) {
    return (
      <div className="quiz-result">
        <div className="card center">
          <p className="eyebrow">{t("your_score")}</p>
          <p className="score">{result.correct} / {result.total}</p>
          <p className="muted">{result.percent}% · {t("unanswered")}: {result.unanswered}</p>
          <button type="button" className="btn" onClick={restart}>{t("try_again")}</button>
        </div>
        <h2 className="section-title">{t("review_answers")}</h2>
        {questions.map((qq, i) => (
          <QuestionView key={qq.question_id} q={qq} n={i + 1} selected={answers[qq.question_id] ?? null} revealed hints={hints} />
        ))}
      </div>
    );
  }

  if (!q) return null;
  const selected = answers[q.question_id] ?? null;
  const isRevealed = mode === "practice" && revealed[q.question_id];
  return (
    <div className="quiz">
      <div className="quiz-bar">
        <span>{index + 1} / {questions.length}</span>
        {test && <span className={left < 60 ? "timer urgent" : "timer"} aria-live="polite">{t("time_left")}: {formatClock(left)}</span>}
      </div>
      <div className="progress-track"><div className="progress-fill" style={{ width: `${((index + 1) / questions.length) * 100}%` }} /></div>
      <QuestionView
        q={q}
        n={index + 1}
        selected={selected}
        revealed={!!isRevealed}
        hints={hints}
        onSelect={(opt) => !isRevealed && setAnswers((a) => ({ ...a, [q.question_id]: opt }))}
      />
      <div className="quiz-nav">
        <button type="button" className="btn btn-ghost" disabled={index === 0} onClick={() => setIndex((i) => i - 1)}>{t("previous")}</button>
        {mode === "practice" && !isRevealed && (
          <button type="button" className="btn" disabled={!selected} onClick={() => setRevealed((r) => ({ ...r, [q.question_id]: true }))}>{t("check_answer")}</button>
        )}
        {index < questions.length - 1 ? (
          (mode === "mock" || isRevealed) && <button type="button" className="btn" onClick={() => setIndex((i) => i + 1)}>{t("next")}</button>
        ) : (
          (mode === "mock" || isRevealed) && <button type="button" className="btn" onClick={finish}>{t("submit")}</button>
        )}
      </div>
    </div>
  );
}

function QuestionView({
  q,
  n,
  selected,
  revealed,
  hints,
  onSelect,
}: {
  q: PoolQuestion;
  n: number;
  selected: string | null;
  revealed: boolean;
  hints: Record<string, VerseHint>;
  onSelect?: (id: string) => void;
}) {
  const { t } = useLocale();
  const hint = (q.refs ?? []).map((r) => hints[r]).find(Boolean);
  return (
    <div className="card question">
      <p className="question-prompt"><span className="q-num">{n}.</span> {q.prompt_hi}</p>
      {q.prompt_en && <p className="question-prompt-en">{q.prompt_en}</p>}
      {q.figure && <img src={q.figure.src} alt={q.figure.alt} className="question-figure" />}
      {q.tags && q.tags.length > 0 && <p className="muted small">{q.tags.join(" · ")}</p>}
      <div className="options" role="radiogroup">
        {q.options.map((o, i) => {
          const correct = q.correct_option_ids.includes(o.option_id);
          const cls = ["option", selected === o.option_id ? "selected" : "", revealed && correct ? "correct" : "", revealed && selected === o.option_id && !correct ? "wrong" : ""].join(" ");
          return (
            <button
              type="button"
              key={o.option_id}
              role="radio"
              aria-checked={selected === o.option_id}
              className={cls}
              disabled={!onSelect}
              onClick={() => onSelect?.(o.option_id)}
            >
              <span className="option-key">{optionLetter(i)}</span>{" "}
              {o.text_en ? (
                <span className="option-body">
                  <span className="option-text">{o.text_hi}</span>
                  <span className="option-text-en">{o.text_en}</span>
                </span>
              ) : (
                o.text_hi
              )}
              {revealed && <OptionMark correct={correct} chosen={selected === o.option_id} />}
            </button>
          );
        })}
      </div>
      {revealed && (
        <div className={q.answer_status && q.answer_status !== "official" ? "feedback" : q.correct_option_ids.includes(selected ?? "") ? "feedback ok" : "feedback bad"}>
          <strong>
            {q.answer_status === "dropped"
              ? "Dropped by NTA — full marks to every candidate"
              : q.answer_status === "not_published"
                ? "Answer not officially published"
                : selected == null ? t("unanswered") : q.correct_option_ids.includes(selected) ? `✓ ${t("correct")}` : `✗ ${t("incorrect")}`}
          </strong>
          {q.explanation_hi && <p><b>{t("explanation")}:</b> {q.explanation_hi}</p>}
          {hint && (
            <div className="hint">
              <p className="eyebrow">{t("source_verse")} {hint.label}</p>
              <p className="sanskrit small">{hint.sanskrit}</p>
              {hint.anuvad_hi && <p>{hint.anuvad_hi}</p>}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
