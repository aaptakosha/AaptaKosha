"use client";
import { useEffect, useRef } from "react";
import { readingPercent, recordProgress } from "@aaptakosha/core";
import { useUserData } from "./providers";

/** Records how far the learner has read (furthest verse seen) for progress and "continue reading". */
export function ReadingTracker({ contentId, verseIds }: { contentId: string; verseIds: string[] }) {
  const { update } = useUserData();
  const furthest = useRef(-1);
  const pending = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    const els = Array.from(document.querySelectorAll<HTMLElement>("[data-verse-index]"));
    if (!els.length) {
      update((d) => recordProgress(d, contentId, 100));
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          const idx = Number((e.target as HTMLElement).dataset.verseIndex);
          if (idx > furthest.current) furthest.current = idx;
        }
        if (pending.current) clearTimeout(pending.current);
        pending.current = setTimeout(() => {
          const i = furthest.current;
          if (i < 0) return;
          update((d) => recordProgress(d, contentId, readingPercent({ verses: verseIds }, i), verseIds[i]));
        }, 1500);
      },
      { threshold: 0.6 },
    );
    els.forEach((el) => io.observe(el));
    return () => {
      io.disconnect();
      if (pending.current) clearTimeout(pending.current);
    };
  }, [contentId, verseIds, update]);
  return null;
}
