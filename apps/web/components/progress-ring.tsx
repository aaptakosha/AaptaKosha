"use client";
import Link from "next/link";
import { readProgress, samhitaPaths } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

/**
 * Reading progress over a set of chapters, from the learner's local progress: the outer arc is the mean
 * reading percent, the inner arc the share of chapters finished. Renders an empty ring until the device
 * data is read, so server and first client render agree.
 */
export function ProgressRing({ ids, size = 40, labelled = false }: { ids: string[]; size?: number; labelled?: boolean }) {
  const { data, ready } = useUserData();
  const { locale } = useLocale();
  const p = readProgress(ids, ready ? data.progress : {});
  const done = p.total ? p.completed / p.total : 0;
  const stroke = Math.max(3, Math.round(size / 11));
  const r1 = (size - stroke) / 2;
  const r2 = r1 - stroke - 1.5;
  const c1 = 2 * Math.PI * r1;
  const c2 = 2 * Math.PI * Math.max(r2, 1);
  const label =
    locale === "hi"
      ? `पढ़ा ${p.read}% · ${p.completed}/${p.total} अध्याय पूर्ण`
      : `Read ${p.read}% · ${p.completed}/${p.total} chapter${p.total === 1 ? "" : "s"} finished`;
  return (
    <span className={`kring${labelled ? " kring-labelled" : ""}`} role="img" aria-label={label} title={label}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden="true">
        <circle cx={size / 2} cy={size / 2} r={r1} className="kring-track" strokeWidth={stroke} fill="none" />
        {p.read > 0 && (<circle cx={size / 2} cy={size / 2} r={r1} className="kring-read" strokeWidth={stroke} fill="none" strokeDasharray={`${(p.read / 100) * c1} ${c1}`} transform={`rotate(-90 ${size / 2} ${size / 2})`} strokeLinecap="round" />)}
        {r2 > 2 && (
          <>
            <circle cx={size / 2} cy={size / 2} r={r2} className="kring-track" strokeWidth={stroke - 1} fill="none" />
            {done > 0 && (<circle cx={size / 2} cy={size / 2} r={r2} className="kring-done" strokeWidth={stroke - 1} fill="none" strokeDasharray={`${done * c2} ${c2}`} transform={`rotate(-90 ${size / 2} ${size / 2})`} strokeLinecap="round" />)}
          </>
        )}
        {labelled && (
          <text x="50%" y="50%" dominantBaseline="central" textAnchor="middle" className="kring-text">{p.read}%</text>
        )}
      </svg>
      {labelled && <span className="kring-caption">{label}</span>}
    </span>
  );
}

/**
 * "Continue reading" for a set of chapters: the most recently read unfinished chapter (at its last verse),
 * otherwise "Start reading" at the first chapter given.
 */
export function ContinueLink({ ids, className = "btn" }: { ids: string[]; className?: string }) {
  const { data, ready } = useUserData();
  const { locale } = useLocale();
  if (!ids.length) return null;
  const recent = ready
    ? ids
        .map((id) => data.progress[id])
        .filter((p) => p && p.status !== "completed")
        .sort((a, b) => (b!.updated_at > a!.updated_at ? 1 : -1))[0]
    : undefined;
  const href = recent ? `${samhitaPaths.read(recent.content_id)}${recent.last_verse_id ? `#${recent.last_verse_id}` : ""}` : samhitaPaths.read(ids[0]!);
  const text = recent ? (locale === "hi" ? "पढ़ना जारी रखें" : "Continue reading") : locale === "hi" ? "पढ़ना शुरू करें" : "Start reading";
  return (
    <Link href={href} className={className} prefetch={false}>
      {text} →
    </Link>
  );
}
