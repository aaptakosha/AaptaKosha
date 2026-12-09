"use client";
import { useEffect, useMemo, useState } from "react";
import { answerStatus, formatClock, optionLetter, remainingSeconds, scorePaper, type PaperScore, type PoolQuestion } from "@aaptakosha/core";
import Link from "next/link";
import { Bi } from "./bi";
import { OptionMark } from "./option-mark";
import { Count, T } from "./providers";
import type { RefLink } from "@/lib/quiz-data";

type Props = {
  questions: PoolQuestion[];
  durationMinutes: number;
  marking: { correct: number; wrong: number };
  /** questions in the original paper (some may not be included yet) */
  totalInPaper: number;
  /** ref id → link to the cited verse/chapter, for the answer review */
  refLinks?: Record<string, RefLink>;
};

/**
 * Full previous-year paper in exam conditions: every question in the paper's own order, one
 * timer for the whole paper, free navigation, exam marking (+4 / −1), answers shown only at the end.
 */
export function FullPaper({ questions, durationMinutes, marking, totalInPaper, refLinks = {} }: Props) {
  const [started, setStarted] = useState(false);
  const [startedAt, setStartedAt] = useState(0);
  const [now, setNow] = useState(0);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, string | null>>({});
  const [result, setResult] = useState<PaperScore | null>(null);
  // the official time scaled to the questions that are actually here
  const seconds = Math.round((durationMinutes * 60 * questions.length) / Math.max(1, totalInPaper));
  const left = started ? remainingSeconds(startedAt, seconds, now) : seconds;

  useEffect(() => {
    if (!started || result) return;
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, [started, result]);
  const finish = () => setResult(scorePaper(questions, answers, marking));
  useEffect(() => {
    if (started && !result && left === 0) finish();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [left, started, result]);

  const answered = useMemo(() => Object.values(answers).filter((v) => v != null).length, [answers]);

  if (!started)
    return (
      <div className="card center">
        <p className="lead">
          <Count n={questions.length} noun="questions" /> · {formatClock(seconds)} · +{marking.correct} / {marking.wrong}
        </p>
        {questions.length < totalInPaper && (
          <p className="muted small">
            <Bi
              hi={`मूल प्रश्नपत्र में ${totalInPaper} प्रश्न हैं; समय शामिल प्रश्नों के अनुपात में घटाया गया है।`}
              en={`The original paper has ${totalInPaper} questions; the time is scaled to the questions included here.`}
            />
          </p>
        )}
        <button type="button" className="btn" onClick={() => { const t = Date.now(); setStartedAt(t); setNow(t); setStarted(true); }}>
          <Bi hi="पेपर शुरू करें" en="Start paper" />
        </button>
      </div>
    );

  if (result)
    return (
      <div className="quiz-result">
        <div className="card center">
          <p className="eyebrow"><Bi hi="आपका स्कोर" en="Your score" /></p>
          <p className="score">{result.score} / {result.max_score}</p>
          <p className="muted">
            <Bi hi="सही" en="Correct" />: {result.correct} · <Bi hi="गलत" en="Wrong" />: {result.incorrect} · <Bi hi="छोड़े" en="Skipped" />: {result.unanswered}
            {result.dropped > 0 && <> · <Bi hi="ड्रॉप (पूरे अंक)" en="Dropped (full marks)" />: {result.dropped}</>}
            {result.unkeyed > 0 && <> · <Bi hi="उत्तर अप्रकाशित (अंक नहीं)" en="No official answer (not scored)" />: {result.unkeyed}</>}
          </p>
          <button type="button" className="btn" onClick={() => { setAnswers({}); setResult(null); setIndex(0); setStarted(false); }}>
            <Bi hi="फिर से करें" en="Try again" />
          </button>
        </div>
        <h2 className="section-title"><Bi hi="उत्तरों की समीक्षा" en="Review answers" /></h2>
        {questions.map((q) => <PaperQuestion key={q.question_id} q={q} selected={answers[q.question_id] ?? null} review refLinks={refLinks} />)}
      </div>
    );

  const q = questions[index];
  if (!q) return null;
  return (
    <div className="quiz">
      <div className="quiz-bar">
        <span>Q{q.source_number ?? index + 1} · {index + 1} / {questions.length} · <Bi hi="उत्तर दिए" en="answered" /> {answered}</span>
        <span className={left < 300 ? "timer urgent" : "timer"} aria-live="polite">{formatClock(left)}</span>
      </div>
      <PaperQuestion q={q} selected={answers[q.question_id] ?? null} onSelect={(o) => setAnswers((a) => ({ ...a, [q.question_id]: a[q.question_id] === o ? null : o }))} />
      <div className="quiz-nav">
        <button type="button" className="btn btn-ghost" disabled={index === 0} onClick={() => setIndex((i) => i - 1)}><Bi hi="पिछला" en="Previous" /></button>
        {index < questions.length - 1 && <button type="button" className="btn" onClick={() => setIndex((i) => i + 1)}><Bi hi="अगला" en="Next" /></button>}
        <button type="button" className="btn btn-ghost" onClick={() => { if (window.confirm(`Submit the paper? ${answered} of ${questions.length} answered.`)) finish(); }}>
          <Bi hi="जमा करें" en="Submit" />
        </button>
      </div>
      <nav className="paper-grid" aria-label="Questions" aria-describedby="paper-legend">
        {questions.map((x, i) => (
          <button
            type="button"
            key={x.question_id}
            className={["paper-cell", i === index ? "current" : "", answers[x.question_id] ? "done" : ""].join(" ")}
            aria-current={i === index ? "true" : undefined}
            onClick={() => setIndex(i)}
          >
            {x.source_number ?? i + 1}
          </button>
        ))}
      </nav>
      {questions.length < totalInPaper && <p id="paper-legend" className="muted small paper-legend"><T k="pyq_numbers_legend" /></p>}
    </div>
  );
}

function PaperQuestion({ q, selected, onSelect, review, refLinks = {} }: { q: PoolQuestion; selected: string | null; onSelect?: (id: string) => void; review?: boolean; refLinks?: Record<string, RefLink> }) {
  const status = answerStatus(q);
  return (
    <div className="card question">
      <p className="question-prompt"><span className="q-num">{q.source_number}.</span> {q.prompt_hi}</p>
      {q.figure && <img src={q.figure.src} alt={q.figure.alt} className="question-figure" />}
      <div className="options" role="radiogroup">
        {q.options.map((o, i) => {
          const correct = q.correct_option_ids.includes(o.option_id);
          const cls = ["option", selected === o.option_id ? "selected" : "", review && correct ? "correct" : "", review && status === "official" && selected === o.option_id && !correct ? "wrong" : ""].join(" ");
          return (
            <button type="button" key={o.option_id} role="radio" aria-checked={selected === o.option_id} className={cls} disabled={!onSelect} onClick={() => onSelect?.(o.option_id)}>
              <span className="option-key">{optionLetter(i)}</span> {o.text_hi}
              {review && status !== "not_published" && <OptionMark correct={correct} chosen={selected === o.option_id} />}
            </button>
          );
        })}
      </div>
      {review && (
        <p className="muted small">
          {status === "dropped" && <Bi hi="NTA ने यह प्रश्न ड्रॉप किया — सभी को पूरे अंक" en="Dropped by NTA — full marks to every candidate" />}
          {status === "not_published" && <Bi hi="उत्तर आधिकारिक रूप से प्रकाशित नहीं" en="Answer not officially published" />}
          {status === "official" && (selected == null ? <Bi hi="छोड़ा" en="Skipped" /> : q.correct_option_ids.includes(selected) ? <Bi hi="✓ सही" en="✓ Correct" /> : <Bi hi="✗ गलत" en="✗ Wrong" />)}
          {q.correct_option_ids.length > 1 && <> · <Bi hi="NTA ने एक से अधिक विकल्प सही माने" en="NTA accepted more than one option" /></>}
        </p>
      )}
      {review && (q.explanation_hi || (q.refs ?? []).some((r) => refLinks[r])) && (
        <div className="paper-review-meta">
          {q.explanation_hi && <p><b><T k="pyq_explanation" />:</b> {q.explanation_hi}</p>}
          {(q.refs ?? []).some((r) => refLinks[r]) && (
            <>
              <p className="small"><b><T k="pyq_source" />:</b></p>
              <ul className="refs small">
                {(q.refs ?? []).flatMap((r) => {
                  const l = refLinks[r];
                  return l ? [<li key={r}><Link href={l.href} lang="hi">{l.label}</Link></li>] : [];
                })}
              </ul>
            </>
          )}
        </div>
      )}
    </div>
  );
}
