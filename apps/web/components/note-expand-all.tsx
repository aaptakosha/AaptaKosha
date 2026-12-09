"use client";

import { useRef, useState } from "react";

/** "Expand all / Collapse all" for the collapsible `## ` sections of a study note (see components/markdown.tsx). */
export function NoteExpandAll() {
  const ref = useRef<HTMLDivElement>(null);
  const [allOpen, setAllOpen] = useState(false);
  const toggle = () => {
    const next = !allOpen;
    ref.current?.closest(".prose")?.querySelectorAll<HTMLDetailsElement>("details.note-section").forEach((d) => {
      d.open = next;
    });
    setAllOpen(next);
  };
  return (
    <div ref={ref} className="note-toolbar">
      <button type="button" className="btn btn-ghost note-expand" onClick={toggle} aria-pressed={allOpen}>
        {allOpen ? "Collapse all sections" : "Expand all sections"}
      </button>
    </div>
  );
}
