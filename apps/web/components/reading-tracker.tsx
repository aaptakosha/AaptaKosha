"use client";
import { useEffect, useRef } from "react";
import { readingPercent, recordProgress } from "@aaptakosha/core";
import { useUserData } from "./providers";

/**
 * Records how far the learner has read (furthest verse seen) for progress and "continue reading".
 * Without a verseIds list, ids come from the server-rendered [data-verse-index] elements (their id
 * attribute) and `total` gives the chapter's verse count, so the samhita reader, which may show only
 * one part of a long chapter, does not repeat the chapter's id list in its page payload.
 */
export function ReadingTracker({ contentId, verseIds: given, total }: { contentId: string; verseIds?: string[]; total?: number }) {
  const { update } = useUserData();
  const furthest = useRef(-1);
  const pending = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    const els = Array.from(document.querySelectorAll<HTMLElement>("[data-verse-index]"));
    if (!els.length) {
      update((d) => recordProgress(d, contentId, 100));
      return;
    }
    const idAt = new Map(els.map((el) => [Number(el.dataset.verseIndex), el.id]));
    const count = given?.length ?? total ?? els.length;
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
          update((d) => recordProgress(d, contentId, readingPercent({ verses: { length: count } }, i), given?.[i] ?? idAt.get(i)));
        }, 1500);
      },
      { threshold: 0.6 },
    );
    els.forEach((el) => io.observe(el));
    return () => {
      io.disconnect();
      if (pending.current) clearTimeout(pending.current);
    };
  }, [contentId, given, total, update]);
  return null;
}
