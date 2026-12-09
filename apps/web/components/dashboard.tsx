"use client";
import Link from "next/link";
import { computeDashboard, TEXT_TITLES, type RegistryEntry } from "@aaptakosha/core";
import { DeleteAccount } from "./delete-account";
import { useLocale, useUserData } from "./providers";

export function DashboardView({ chapters, cardIds, titles }: { chapters: RegistryEntry[]; cardIds: string[]; titles: Record<string, string> }) {
  const { t, locale } = useLocale();
  const { data, session, sync, syncNow, signOut, configured } = useUserData();
  const d = computeDashboard(data, chapters, cardIds);
  return (
    <div className="stack">
      <section className="card account">
        {session ? (
          <>
            <p>{t("signed_in_as")} <b>{session.user.email}</b></p>
            <p className="muted small">{sync === "syncing" ? t("syncing") : sync === "synced" ? t("synced") : sync === "error" ? t("error_generic") : ""}</p>
            <div className="verse-actions-row">
              <button type="button" className="btn btn-small" onClick={() => void syncNow()}>⟳ Sync</button>
              <button type="button" className="btn btn-ghost btn-small" onClick={() => void signOut()}>{t("sign_out")}</button>
            </div>
          </>
        ) : (
          <>
            <p>{configured ? t("sync_hint") : t("not_configured")}</p>
            {configured && <Link className="btn btn-small" href="/sign-in">{t("sign_in")}</Link>}
          </>
        )}
      </section>
      <section className="stat-grid">
        <Stat value={`🔥 ${d.streak.current}`} label={t("streak_days")} sub={`${t("longest_streak")}: ${d.streak.longest}`} />
        <Stat value={`${d.chapters.completed}/${d.chapters.total}`} label={t("chapters_completed")} />
        <Stat
          value={d.quizzes.attempts ? `${d.quizzes.average_percent}%` : "—"}
          label={t("quiz_average")}
          sub={d.quizzes.attempts ? `${d.quizzes.attempts} × · ${t("quiz_best")} ${d.quizzes.best_percent}%` : t("no_attempts")}
        />
        <Stat value={`${d.cards.mature}`} label={t("cards_learned")} sub={`${d.cards.due_now} ${t("due_today")}`} />
        <Stat value={`${d.minutes_this_week}`} label={t("minutes_week")} />
        <Stat value={`${d.bookmarks} · ${d.notes}`} label={`${t("nav_bookmarks")} · ${t("nav_notes")}`} />
      </section>
      <section className="card">
        <div className="heatmap" aria-label="Last 14 days">
          {d.last14.map((x) => <span key={x.day} className={x.studied ? "cell on" : "cell"} title={x.day} />)}
        </div>
      </section>
      <section className="card">
        <h2 className="section-title">{t("samhita_library")}</h2>
        {d.byText.map((row) => (
          <div key={row.text_id} className="bar-row">
            <span>{TEXT_TITLES[row.text_id]?.[locale] ?? row.text_id}</span>
            <div className="progress-track"><div className="progress-fill" style={{ width: `${row.total ? (row.completed / row.total) * 100 : 0}%` }} /></div>
            <span className="muted small">{row.completed}/{row.total}</span>
          </div>
        ))}
        {d.continue_reading && titles[d.continue_reading.content_id] && (
          <p><Link href={`/samhita/${d.continue_reading.content_id}`}>{t("continue_reading")}: {titles[d.continue_reading.content_id]} ({d.continue_reading.percent}%)</Link></p>
        )}
      </section>
      <section className="verse-actions-row">
        <Link className="btn btn-ghost" href="/bookmarks">★ {t("nav_bookmarks")}</Link>
        <Link className="btn btn-ghost" href="/notes">✎ {t("nav_notes")}</Link>
      </section>
      {session && (
        <section>
          <DeleteAccount />
        </section>
      )}
    </div>
  );
}

function Stat({ value, label, sub }: { value: string; label: string; sub?: string }) {
  return (
    <div className="card stat">
      <p className="stat-value">{value}</p>
      <p>{label}</p>
      {sub && <p className="muted small">{sub}</p>}
    </div>
  );
}
