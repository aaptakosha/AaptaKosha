"use client";
/**
 * The week just gone, on /progress: one quiet line, and the detail under it for
 * whoever opens it. Reads the same local records the dashboard reads (see
 * core weekly.ts); nothing here tracks or sends anything.
 */
import { useMemo } from "react";
import {
  computeWeeklySummary,
  fill,
  subjectName,
  weeklyLine,
  weeklyRange,
  MIN_SUBJECT_QUESTIONS,
  type WeeklySubject,
} from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

export function WeeklySummaryCard({ chapterIds }: { chapterIds: string[] }) {
  const { data, ready } = useUserData();
  const { t, locale } = useLocale();
  const ids = useMemo(() => new Set(chapterIds), [chapterIds]);
  if (!ready) return null;
  const week = computeWeeklySummary(data, new Date(), { chapterIds: ids });
  const line = weeklyLine(locale, week);
  return (
    <section className="card weekly" aria-labelledby="weekly-title">
      <div className="weekly-head">
        <h2 className="section-title" id="weekly-title">{t("weekly_title")}</h2>
        <span className="muted small">{weeklyRange(locale, week)}</span>
      </div>
      {line === null ? (
        <p className="muted weekly-nothing">{t("weekly_nothing")}</p>
      ) : (
        <>
          <p className="weekly-line">{line}</p>
          <details className="weekly-detail">
            <summary>{t("weekly_see")}</summary>
            <div className="weekly-figures">
              <Figure
                value={String(week.chapters.read)}
                label={t("weekly_chapters")}
                sub={fill(t("weekly_chapters_split"), { finished: week.chapters.finished, progress: week.chapters.in_progress })}
              />
              <Figure
                value={String(week.questions.answered)}
                label={t("weekly_questions")}
                sub={`${week.questions.accuracy}% ${t("weekly_accuracy").toLowerCase()} · ${
                  week.previous.accuracy === undefined ? t("weekly_accuracy_first") : fill(t("weekly_accuracy_last"), { accuracy: week.previous.accuracy })
                }`}
              />
              <Figure value={String(week.days_studied)} label={t("weekly_days")} />
              {week.minutes > 0 && <Figure value={String(week.minutes)} label={t("weekly_minutes")} />}
            </div>
            {week.subjects.length > 0 ? (
              <div className="weekly-subjects">
                <h3>{t("weekly_by_subject")}</h3>
                <ul>
                  {week.subjects.map((s) => <SubjectRow key={s.subject_id} subject={s} />)}
                </ul>
                <p className="muted small weekly-note">{fill(t("weekly_by_subject_note"), { min: MIN_SUBJECT_QUESTIONS })}</p>
              </div>
            ) : (
              <p className="muted small weekly-note">{t("weekly_no_subject_note")}</p>
            )}
          </details>
        </>
      )}
    </section>
  );
}

function Figure({ value, label, sub }: { value: string; label: string; sub?: string }) {
  return (
    <div className="weekly-figure">
      <p className="weekly-figure-value">{value}</p>
      <p className="weekly-figure-label">{label}</p>
      {sub && <p className="weekly-figure-sub muted small">{sub}</p>}
    </div>
  );
}

function SubjectRow({ subject }: { subject: WeeklySubject }) {
  const { t, locale } = useLocale();
  const moved = subject.change !== undefined && subject.change !== 0;
  return (
    <li className="weekly-subject">
      <span className="weekly-subject-name">{subjectName(subject.subject_id, locale)}</span>
      <span className="weekly-track" aria-hidden="true"><span style={{ width: `${subject.accuracy}%` }} /></span>
      <span className="muted small weekly-subject-figures">{subject.questions} · {subject.accuracy}%</span>
      {moved ? (
        <span className={`weekly-change ${subject.change! > 0 ? "up" : "down"}`}>
          <span aria-hidden="true">{subject.change! > 0 ? "↑" : "↓"} {Math.abs(subject.change!)}</span>
          <span className="sr-only">
            {fill(t(subject.change! > 0 ? "weekly_change_up" : "weekly_change_down"), { points: Math.abs(subject.change!) })}
          </span>
        </span>
      ) : (
        <span className="weekly-change" aria-hidden="true" />
      )}
    </li>
  );
}
