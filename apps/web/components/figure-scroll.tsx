"use client";
import { useEffect, useRef, useState } from "react";

/**
 * A figure's own viewport. On a narrow screen the plate keeps its natural width and pans here,
 * while the caption below stays at column width. The right-edge fade is shown only while there is
 * more plate to the right, so it never lies about a plate the reader has already seen the end of.
 */
export function FigureScroll({ src, alt }: { src: string; alt?: string }) {
  const ref = useRef<HTMLDivElement>(null);
  const [more, setMore] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const update = () => setMore(el.scrollLeft + el.clientWidth < el.scrollWidth - 1);
    update();
    el.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    return () => {
      el.removeEventListener("scroll", update);
      window.removeEventListener("resize", update);
    };
  }, []);

  return (
    <div className="note-figure-view">
      <div ref={ref} className="note-figure-scroll">
        <img src={src} alt={alt ?? ""} loading="lazy" decoding="async" />
      </div>
      {more && <span className="note-figure-fade" aria-hidden="true" />}
    </div>
  );
}
