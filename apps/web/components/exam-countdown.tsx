"use client";
/**
 * Exam countdown and pacing, on the website: set a date for the year or for one subject, and read
 * what that means today. Every number is computed in @aaptakosha/core from the content registry and
 * the learner's own progress; the "where this comes from" panel shows the arithmetic, and a scope
 * with no progress yet says so instead of guessing a pace.
 */
import Link from "next/link";
import { useState } from "react";
import {
  defaultExamScope,
  examDayLabel,
  examPaceText,
  examPlan,
  examPlans,
  examScopeKey,
  examScopeName,
  examScopes,
  isDayKey,
  parseExamScopeKey,
  subjectName,
  withExamDate,
  withoutExamDate,
  type Curriculum,
  type ExamMeasure,
  type ExamPlan,
  type MessageKey,
  type RegistryEntry,
} from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

const MEASURE_LABEL: Record<ExamMeasure["kind"], MessageKey> = {
  chapters: "exam_measure_chapters",
  notes: "exam_measure_notes",
  questions: "exam_measure_questions",
};

/** The countdown card for one scope: the number, the quiet line, and the arithmetic behind it. */
export function ExamPlanCard({ plan }: { plan: ExamPlan }) {
  const { t, locale } = useLocale();
  const { update } = useUserData();
  const [editing, setEditing] = useState(false);
  const [date, setDate] = useState(plan.exam_date ?? "");
  const line = examPaceText(locale, plan);
  const name = examScopeName(locale, plan.scope);

  return (
    <section className="card exam-plan" aria-label={name}>
      <div className="exam-plan-head">
        <p className="eyebrow">{name}</p>
        {plan.exam_date && <p className="muted small">{examDayLabel(locale, plan.exam_date)}</p>}
      </div>

      {plan.days_left !== undefined && plan.status !== "date_passed" && (
        <p className="exam-count">
          <b>{plan.days_left}</b>
          <span className="muted">{t(plan.days_left === 1 ? "exam_day_left" : "exam_days_left")}</span>
        </p>
      )}

      {plan.status === "date_passed" ? (
        <p className="exam-line">{t("exam_date_passed")}</p>
      ) : plan.status === "exam_today" ? (
        <p className="exam-line">{t("exam_exam_today")}</p>
      ) : plan.status === "no_progress" ? (
        <>
          <p className="exam-line">{t("exam_no_progress")}</p>
          <p className="muted small">{t("exam_no_progress_hint")}</p>
        </>
      ) : plan.status === "no_content" ? (
        <p className="exam-line">{t("exam_no_content")}</p>
      ) : (
        <>
          {line && (
            <p className="exam-line">
              {line.head} <span className="exam-target">{line.detail}</span>
            </p>
          )}
          <details className="exam-derivation">
            <summary>{t("exam_where_from")}</summary>
            <table className="exam-table">
              <thead>
                <tr>
                  <th scope="col">{t("exam_measure")}</th>
                  <th scope="col">{t("exam_done")}</th>
                  <th scope="col">{t("exam_left")}</th>
                  <th scope="col">{t("exam_per_day")}</th>
                  <th scope="col">{t("exam_line_today")}</th>
                </tr>
              </thead>
              <tbody>
                {plan.measures.map((m) => (
                  <tr key={m.kind}>
                    <th scope="row">{t(MEASURE_LABEL[m.kind])}</th>
                    <td>{m.done}/{m.total}</td>
                    <td>{m.remaining}</td>
                    <td>{m.per_day}</td>
                    <td>{m.expected_done}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            <p className="muted small exam-notes">
              {t("exam_units")}: {plan.content.units.with_material} / {plan.content.units.total}
            </p>
            <p className="muted small exam-notes">
              {t("exam_set_on")} {plan.set_on ? examDayLabel(locale, plan.set_on) : ""} · {plan.span_days} {t("exam_span")}
            </p>
            <p className="muted small exam-notes">{t("exam_rule")}</p>
          </details>
        </>
      )}

      {editing ? (
        <form
          className="exam-form"
          onSubmit={(e) => {
            e.preventDefault();
            if (!isDayKey(date)) return;
            update((d) => withExamDate(d, plan.scope, date));
            setEditing(false);
          }}
        >
          <div className="exam-field">
            <label htmlFor={`exam-date-${plan.scope_key}`}>{t("exam_date_label")}</label>
            <input id={`exam-date-${plan.scope_key}`} type="date" value={date} onChange={(e) => setDate(e.target.value)} required />
          </div>
          <div className="exam-actions">
            <button type="submit" className="btn btn-small">{t("save")}</button>
            <button type="button" className="btn btn-ghost btn-small" onClick={() => setEditing(false)}>{t("cancel")}</button>
          </div>
        </form>
      ) : (
        <div className="exam-actions">
          <button type="button" className="btn btn-ghost btn-small" onClick={() => { setDate(plan.exam_date ?? ""); setEditing(true); }}>
            {t("exam_edit")}
          </button>
          <button type="button" className="btn btn-ghost btn-small" onClick={() => update((d) => withoutExamDate(d, plan.scope))}>
            {t("exam_remove")}
          </button>
        </div>
      )}
    </section>
  );
}

/** The whole exam screen: the date form, then one card per scope that has a date. */
export function ExamCountdown({ entries, curricula }: { entries: RegistryEntry[]; curricula: Curriculum[] }) {
  const { t, locale } = useLocale();
  const { data, ready, update } = useUserData();
  const [chosen, setChosen] = useState<string | null>(null);
  const [date, setDate] = useState("");
  const [error, setError] = useState(false);

  const saved = examScopes(data).map((s) => examPlan(data, s, entries, curricula));
  const fallback = defaultExamScope(data, curricula);
  const selectedKey = chosen && parseExamScopeKey(chosen) ? chosen : examScopeKey(fallback);
  const selected = parseExamScopeKey(selectedKey) ?? fallback;

  if (!ready) return <p className="muted">…</p>;

  return (
    <div className="stack">
      <p className="lead muted">{t("exam_intro")}</p>

      <section className="card">
        <h2 className="section-title">{t("exam_scope_label")}</h2>
        <form
          className="exam-form"
          onSubmit={(e) => {
            e.preventDefault();
            if (!isDayKey(date)) {
              setError(true);
              return;
            }
            setError(false);
            update((d) => withExamDate(d, selected, date));
            setChosen(examScopeKey(selected));
            setDate("");
          }}
        >
          <div className="exam-field">
            <label htmlFor="exam-scope">{t("exam_scope_label")}</label>
            <select id="exam-scope" value={selectedKey} onChange={(e) => { setChosen(e.target.value); setError(false); }}>
              {curricula
                .slice()
                .sort((a, b) => a.year - b.year)
                .flatMap((c) => [
                  <option key={`y${c.year}`} value={examScopeKey({ kind: "year", year: c.year })}>
                    {`${t("exam_scope_year")} ${c.year}`}
                  </option>,
                  ...c.subjects
                    .slice()
                    .sort((a, b) => a.name_en.localeCompare(b.name_en))
                    .map((s) => (
                      <option key={`s${s.subject_id}`} value={examScopeKey({ kind: "subject", subjectId: s.subject_id })}>
                        {`${t("exam_scope_year")} ${c.year} · ${subjectName(s.subject_id, locale)}`}
                      </option>
                    )),
                ])}
            </select>
          </div>
          <div className="exam-field">
            <label htmlFor="exam-date">{t("exam_date_label")}</label>
            <input id="exam-date" type="date" value={date} onChange={(e) => { setDate(e.target.value); setError(false); }} required />
          </div>
          <div className="exam-actions">
            <button type="submit" className="btn">{t("save")}</button>
          </div>
        </form>
        {error && <p className="muted small">YYYY-MM-DD</p>}
      </section>

      {saved.length === 0 ? (
        <section className="card exam-empty">
          <h2 className="section-title">{t("exam_no_date")}</h2>
          <p className="muted">{t("exam_no_date_hint")}</p>
        </section>
      ) : (
        saved.map((plan) => <ExamPlanCard key={plan.scope_key} plan={plan} />)
      )}
    </div>
  );
}

/**
 * A one-card summary for Home and Progress: the next paper and its quiet line, linking to the full
 * screen. With no date set it says so in one line, so the reader always knows the feature exists.
 */
export function ExamSummaryCard({ entries, curricula }: { entries: RegistryEntry[]; curricula: Curriculum[] }) {
  const { t, locale } = useLocale();
  const { data, ready } = useUserData();
  if (!ready) return null;
  const next = examPlans(data, entries, curricula)
    .filter((p) => p.status !== "date_passed")
    .sort((a, b) => (a.exam_date ?? "").localeCompare(b.exam_date ?? ""))[0];
  const line = next ? examPaceText(locale, next) : undefined;
  return (
    <section className="card exam-summary">
      <div className="exam-plan-head">
        <p className="eyebrow">{t("exam_title")}</p>
        {next?.exam_date && <p className="muted small">{examDayLabel(locale, next.exam_date)}</p>}
      </div>
      {next ? (
        <>
          <p className="exam-count">
            <b>{next.days_left}</b>
            <span className="muted">{t(next.days_left === 1 ? "exam_day_left" : "exam_days_left")}</span>
            <span className="muted"> · {examScopeName(locale, next.scope)}</span>
          </p>
          <p className="exam-line">
            {next.status === "no_progress" ? (
              t("exam_no_progress")
            ) : (
              <>{line?.head} <span className="exam-target">{line?.detail}</span></>
            )}
          </p>
        </>
      ) : (
        <p className="muted">{t("exam_no_date_hint")}</p>
      )}
      <p className="exam-actions">
        <Link className="btn btn-small btn-ghost" href="/exam">{next ? t("exam_edit") : t("exam_date_label")} →</Link>
      </p>
    </section>
  );
}
