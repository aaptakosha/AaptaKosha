"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { dailyIndex, dayKey } from "@aaptakosha/core";
import { useLocale } from "./providers";

export type DailyItem = { chapter_id: string; verse_id: string; chapter_title: string; label: string; sanskrit: string; anuvad_hi?: string };

/** Picked on the client so the static page still shows today's shloka in the learner's timezone. Rendered as a palm leaf. */
export function DailyShloka({ items }: { items: DailyItem[] }) {
  const { t } = useLocale();
  const [idx, setIdx] = useState<number | null>(null);
  useEffect(() => setIdx(dailyIndex(items.length, dayKey())), [items.length]);
  const item = idx == null ? undefined : items[idx];
  return (
    <section className="leaf daily" aria-label={t("daily_shloka")}>
      <p className="eyebrow">{t("daily_shloka")}</p>
      {item ? (
        <>
          <p className="sanskrit large" lang="sa">{item.sanskrit}</p>
          {item.anuvad_hi && <p className="anuvad" lang="hi">{item.anuvad_hi}</p>}
          <p className="leaf-foot small">
            <span lang="hi">{item.chapter_title} · {item.label}</span>{" "}
            <Link href={`/samhita/${item.chapter_id}#${item.verse_id}`}>{t("read_chapter")} →</Link>
          </p>
        </>
      ) : (
        <p className="sanskrit large leaf-placeholder" aria-hidden>॥ ॥</p>
      )}
    </section>
  );
}
