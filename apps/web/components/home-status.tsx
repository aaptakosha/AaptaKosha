"use client";
import Link from "next/link";
import { computeStreak, recentDays } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

export function HomeStatus({ titles }: { titles: Record<string, string> }) {
  const { t } = useLocale();
  const { data } = useUserData();
  const days = Object.keys(data.study_days);
  const streak = computeStreak(days);
  const week = recentDays(days, 7);
  const latest = Object.values(data.progress)
    .filter((p) => p.status !== "completed" && titles[p.content_id])
    .sort((a, b) => b.updated_at.localeCompare(a.updated_at))[0];
  return (
    <section className="grid-2">
      <div className="card streak-card">
        <p className="streak-number">🔥 {streak.current}</p>
        <p>{t("streak_days")}</p>
        <div className="week-dots" aria-hidden>
          {week.map((d) => <span key={d.day} className={d.studied ? "dot on" : "dot"} title={d.day} />)}
        </div>
        <p className="muted small">{streak.studied_today ? t("studied_today") : t("not_studied_today")}</p>
      </div>
      <div className="card">
        <p className="eyebrow">{t("continue_reading")}</p>
        {latest ? (
          <>
            <p className="lead">{titles[latest.content_id]}</p>
            <div className="progress-track"><div className="progress-fill" style={{ width: `${latest.percent}%` }} /></div>
            <Link className="btn btn-small" href={`/samhita/${latest.content_id}${latest.last_verse_id ? `#${latest.last_verse_id}` : ""}`}>{t("open")}</Link>
          </>
        ) : (
          <Link className="btn btn-small" href="/samhita">{t("samhita_library")} →</Link>
        )}
      </div>
    </section>
  );
}
