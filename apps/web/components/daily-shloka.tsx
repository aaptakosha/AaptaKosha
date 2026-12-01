"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { dailyIndex, dayKey } from "@aaptakosha/core";
import { useLocale } from "./providers";

export type DailyItem = { chapter_id: string; verse_id: string; chapter_title: string; label: string; sanskrit: string; anuvad_hi?: string };

/** Picked on the client so the static page still shows today's shloka in the learner's timezone. */
export function DailyShloka({ items }: { items: DailyItem[] }) {
  const { t } = useLocale();
  const [idx, setIdx] = useState<number | null>(null);
  useEffect(() => setIdx(dailyIndex(items.length, dayKey())), [items.length]);
  const item = idx == null ? undefined : items[idx];
  return (
    <section className="card daily">
      <p className="eyebrow">{t("daily_shloka")}</p>
      {item ? (
        <>
          <p className="sanskrit large">{item.sanskrit}</p>
          {item.anuvad_hi && <p className="anuvad">{item.anuvad_hi}</p>}
          <p className="muted small">
            {item.chapter_title} · {item.label}{" "}
            <Link href={`/samhita/${item.chapter_id}#${item.verse_id}`}>{t("read_chapter")} →</Link>
          </p>
        </>
      ) : (
        <p className="muted">…</p>
      )}
    </section>
  );
}
