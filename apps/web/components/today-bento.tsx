"use client";
/**
 * Signed-in Home: a bento of today's study — continue reading, due flashcards, one MCQ of the day,
 * streak and quick links. Everything personal is read from the learner's local data.
 */
import Link from "next/link";
import { useState } from "react";
import { computeStreak, dayKey, recentDays } from "@aaptakosha/core";
import { Bi } from "./bi";
import { useLocale, useUserData } from "./providers";

export type DailyMcq = { id: string; set: string; prompt: string; options: { id: string; text: string }[]; correct: string };

function dayIndex(n: number): number {
  const d = new Date(`${dayKey()}T00:00:00Z`);
  return Math.floor(d.getTime() / 86_400_000) % Math.max(1, n);
}

function McqTile({ pool }: { pool: DailyMcq[] }) {
  const [picked, setPicked] = useState<string | null>(null);
  const q = pool.length ? pool[dayIndex(pool.length)] : undefined;
  if (!q) return null;
  return (
    <div className="bento-tile bento-wide tone-nila">
      <p className="bento-eyebrow"><Bi en="Today's MCQ" hi="आज का MCQ" /></p>
      <p className="bento-title" lang="hi">{q.prompt}</p>
      <ul className="bento-options">
        {q.options.map((o) => {
          const state = picked ? (o.id === q.correct ? "right" : o.id === picked ? "wrong" : "") : "";
          return (
            <li key={o.id}>
              <button type="button" className={`bento-option ${state}`} disabled={!!picked} onClick={() => setPicked(o.id)} lang="hi">
                {o.text}
              </button>
            </li>
          );
        })}
      </ul>
      {picked ? (
        <p className="bento-sub">
          {picked === q.correct ? <Bi en="Correct." hi="सही।" /> : <Bi en="Not quite — the right answer is marked." hi="सही उत्तर चिह्नित है।" />}{" "}
          <Link href={`/practice/${q.set}`} prefetch={false}><Bi en="More from this set →" hi="इस सेट से और →" /></Link>
        </p>
      ) : null}
    </div>
  );
}

export function TodayBento({ titles, mcqs }: { titles: Record<string, string>; mcqs: DailyMcq[] }) {
  const { data, ready } = useUserData();
  const { locale } = useLocale();
  const days = Object.keys(data.study_days);
  const streak = computeStreak(days);
  const week = recentDays(days, 7);
  const latest = Object.values(data.progress)
    .filter((p) => p.status !== "completed" && titles[p.content_id])
    .sort((a, b) => b.updated_at.localeCompare(a.updated_at))[0];
  const now = Date.now();
  const due = Object.values(data.cards).filter((c) => c && Date.parse(c.due_at) <= now).length;
  const quick = [
    { href: "/samhita", en: "Samhitas", hi: "संहिताएँ" },
    { href: "/curriculum", en: "Curriculum", hi: "पाठ्यक्रम" },
    { href: "/practice", en: "Practice", hi: "अभ्यास" },
    { href: "/mock", en: "Mock test", hi: "मॉक टेस्ट" },
    { href: "/notes", en: "Notes", hi: "नोट्स" },
    { href: "/dravya", en: "Dravya", hi: "द्रव्य" },
  ];
  return (
    <section className="bento" aria-label={locale === "hi" ? "आज" : "Today"}>
      <div className="bento-tile bento-wide tone-neem">
        <p className="bento-eyebrow"><Bi en="Continue reading" hi="पढ़ना जारी रखें" /></p>
        {ready && latest ? (
          <>
            <p className="bento-title" lang="hi">{titles[latest.content_id]}</p>
            <div className="progress-track"><div className="progress-fill" style={{ width: `${latest.percent}%` }} /></div>
            <Link className="btn btn-small" href={`/samhita/${latest.content_id}${latest.last_verse_id ? `#${latest.last_verse_id}` : ""}`} prefetch={false}><Bi en="Open" hi="खोलें" /> →</Link>
          </>
        ) : (
          <>
            <p className="bento-title"><Bi en="Start with a Samhita" hi="किसी संहिता से शुरू करें" /></p>
            <Link className="btn btn-small" href="/samhita" prefetch={false}><Bi en="Samhitas" hi="संहिताएँ" /> →</Link>
          </>
        )}
      </div>
      <Link href="/flashcards" prefetch={false} className="bento-tile tone-haridra">
        <p className="bento-eyebrow"><Bi en="Due flashcards" hi="बकाया फ़्लैशकार्ड" /></p>
        <p className="bento-big">{ready ? due : "–"}</p>
        <p className="bento-sub">{due ? <Bi en="Review them now" hi="अभी दोहराएँ" /> : <Bi en="All caught up · learn new cards" hi="सब पूरा · नए कार्ड सीखें" />}</p>
      </Link>
      <Link href="/progress" prefetch={false} className="bento-tile tone-sindoor">
        <p className="bento-eyebrow"><Bi en="Streak" hi="लगातार दिन" /></p>
        <p className="bento-big">🔥 {ready ? streak.current : "–"}</p>
        <span className="week-dots" aria-hidden>{week.map((d) => <span key={d.day} className={d.studied ? "dot on" : "dot"} />)}</span>
        <p className="bento-sub">{streak.studied_today ? <Bi en="Studied today" hi="आज पढ़ाई हो गई" /> : <Bi en="Not studied yet today" hi="आज अभी पढ़ाई नहीं" />}</p>
      </Link>
      <McqTile pool={mcqs} />
      <div className="bento-tile tone-plum">
        <p className="bento-eyebrow"><Bi en="Quick links" hi="त्वरित लिंक" /></p>
        <ul className="bento-links">
          {quick.map((q) => (
            <li key={q.href}><Link href={q.href} prefetch={false}><Bi en={q.en} hi={q.hi} /></Link></li>
          ))}
        </ul>
      </div>
    </section>
  );
}
