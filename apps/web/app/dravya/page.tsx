import type { Metadata } from "next";
import { facetOptions } from "@aaptakosha/core";
import { DravyaBrowser } from "@/components/dravya-browser";
import { T } from "@/components/providers";
import { dravyaSets, summarize } from "@/lib/dravya";
import "./dravya.css";

export const metadata: Metadata = {
  title: "Dravya cards",
  description: "Rasa panchaka, gana, karma, useful part and identification for the NCISM Dravyaguna drugs, with photos, filters and side-by-side comparison.",
  alternates: { canonical: "/dravya" },
};

export default async function DravyaPage() {
  const sets = await dravyaSets();
  return (
    <div className="stack">
      <header className="dravya-head">
        <h1><T k="dravya_title" /></h1>
        <p className="muted"><T k="dravya_intro" /></p>
      </header>
      {sets.map((set) => (
        <section key={set.content_id} className="stack" aria-label={set.title_en}>
          {/* One page-level review note instead of a badge on every card. */}
          {(set.review_status === "needs_expert_review" || set.items.some((d) => d.review_status === "needs_expert_review")) && (
            <details className="notice small">
              <summary><T k="starter_note" /></summary>
              <p lang="hi">{set.disclaimer_hi}</p>
              <p lang="en">{set.disclaimer_en}</p>
            </details>
          )}
          <DravyaBrowser items={set.items.map((d) => summarize(set, d))} options={facetOptions(set.items)} deckId={`deck.${set.content_id}`} />
        </section>
      ))}
      <p className="muted small"><T k="dravya_study_only" /></p>
    </div>
  );
}
