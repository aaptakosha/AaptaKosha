"use client";
import { useEffect, useRef } from "react";

/**
 * Drives the landing-page scrollytelling. Renders an empty marker inside `.story`; on mount it
 * switches the story to "live" (hidden-until-reached states apply only then) and, with one
 * IntersectionObserver, writes the step crossing the reading line into data-scene / data-sub.
 * With prefers-reduced-motion, or without JS, the story is never made live: everything is
 * shown statically in normal flow.
 */
export function StoryObserver() {
  const ref = useRef<HTMLSpanElement>(null);
  useEffect(() => {
    const story = ref.current?.closest<HTMLElement>(".story");
    if (!story || typeof IntersectionObserver === "undefined") return;
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
    let io: IntersectionObserver | null = null;

    const start = () => {
      story.dataset.live = "";
      io = new IntersectionObserver(
        (entries) => {
          for (const e of entries) {
            if (!e.isIntersecting) continue;
            const el = e.target as HTMLElement;
            story.dataset.scene = el.dataset.scene ?? "0";
            story.dataset.sub = el.dataset.sub ?? "1";
          }
        },
        // A thin reading line a little below the middle of the screen.
        { rootMargin: "-58% 0px -40% 0px" },
      );
      story.querySelectorAll<HTMLElement>(".story-step").forEach((s) => io!.observe(s));
    };
    const stop = () => {
      io?.disconnect();
      io = null;
      delete story.dataset.live;
    };
    const apply = () => {
      stop();
      if (!reduce.matches) start();
    };
    apply();
    reduce.addEventListener("change", apply);
    return () => {
      reduce.removeEventListener("change", apply);
      stop();
    };
  }, []);
  return <span ref={ref} hidden />;
}
