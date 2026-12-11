"use client";
/** Loads the mock test pool (/mock/questions, static JSON) after the page shell paints, then runs the Quiz. */
import { useEffect, useState } from "react";
import type { PoolQuestion } from "@aaptakosha/core";
import { useLocale } from "./providers";
import { Quiz, type VerseHint } from "./quiz";

type Pool = { questions: PoolQuestion[]; hints: Record<string, VerseHint> };

export function MockLoader({ subjectIds, mock }: { subjectIds: string[]; mock: { count: number; secondsPerQuestion: number } }) {
  const { t } = useLocale();
  const [pool, setPool] = useState<Pool | null>(null);
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    let live = true;
    fetch("/mock/questions")
      .then((r) => (r.ok ? (r.json() as Promise<Pool>) : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((p) => {
        if (live) setPool(p);
      })
      .catch(() => {
        if (live) setFailed(true);
      });
    return () => {
      live = false;
    };
  }, []);
  if (failed) return <p className="notice">{t("error_generic")}</p>;
  if (!pool) return <p className="muted" aria-busy="true">{t("mock_loading")}</p>;
  return <Quiz questions={pool.questions} hints={pool.hints} mode="mock" subjectIds={subjectIds} mock={mock} />;
}
