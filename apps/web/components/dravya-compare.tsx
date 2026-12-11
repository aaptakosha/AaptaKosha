"use client";
/** Side-by-side comparison of 2–3 dravya chosen on /dravya (ids in ?ids=a,b,c). */
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useMemo } from "react";
import { COMPARE_MAX, parseDravyaIds, type MessageKey } from "@aaptakosha/core";
import type { CompareItem } from "@/lib/dravya";
import { useLocale } from "./providers";

const ROWS: MessageKey[] = ["botanical_name", "rasa", "guna", "virya", "vipaka", "prabhava", "karma", "dosha_karma", "useful_part", "gana", "paryaya", "matra", "kalpa"];

export function DravyaCompare({ items, deckId }: { items: CompareItem[]; deckId: string }) {
  const { t, locale } = useLocale();
  const raw = useSearchParams().get("ids");
  const byId = useMemo(() => new Map(items.map((d) => [d.id, d])), [items]);
  const ids = parseDravyaIds(raw, new Set(byId.keys()), COMPARE_MAX);
  const picked = ids.flatMap((id) => byId.get(id) ?? []);
  if (picked.length < 2) return <p className="card muted">{t("dravya_compare_hint")} <Link href="/dravya">{t("dravya_back")} →</Link></p>;
  return (
    <div className="stack">
      <div className="dravya-compare-wrap card">
        <table className="dravya-compare">
          <thead>
            <tr>
              <th scope="col"><span className="sr-only">{t("dravya_compare")}</span></th>
              {picked.map((d) => (
                <th key={d.id} scope="col">
                  <Link href={`/dravya/${d.id}`} className="dravya-compare-name">
                    {d.thumb && <img src={d.thumb} alt="" width={120} height={90} loading="lazy" />}
                    {locale === "hi" ? (
                      <>
                        <span lang="sa" className="dravya-card-sa">{d.sa}</span>
                        <span className="small muted">{d.en}</span>
                      </>
                    ) : (
                      <>
                        <span lang="sa-Latn" className="dravya-card-sa">{d.iast ?? d.en}</span>
                        <span className="small muted"><span lang="sa">{d.sa}</span> · {d.en}</span>
                      </>
                    )}
                  </Link>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {ROWS.map((k) => {
              const vals = picked.map((d) => d.rows[k]);
              const differs = new Set(vals.map((v) => v ?? "")).size > 1;
              return (
                <tr key={k} className={differs ? "differs" : undefined}>
                  <th scope="row">{t(k)}</th>
                  {vals.map((v, i) => (
                    <td key={i}>{v ?? <span className="chip chip-soon">{t("coming_soon")}</span>}</td>
                  ))}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      <p>
        <Link className="btn" href={`/flashcards?deck=${deckId}&dravya=${ids.join(",")}`}>🃏 {t("dravya_revise")}</Link>
      </p>
    </div>
  );
}
