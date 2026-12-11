import type { Metadata } from "next";
import { Suspense } from "react";
import { allDecks, groupBySubject, subjectName } from "@aaptakosha/core";
import { FlashcardsWithQuery, type DeckGroup } from "./with-query";
import { Breadcrumbs } from "@/components/cards";
import { T } from "@/components/providers";
import { content } from "@/lib/content";
import { subjectOrder } from "@/lib/subjects";

export const metadata: Metadata = { title: "Flashcards", description: "Spaced-repetition flashcards for BAMS: samhita shlokas, Kriya Sharir, Padartha Vijnanam and dravya decks, with a daily review queue.", alternates: { canonical: "/flashcards" } };

export default async function FlashcardsPage() {
  const decks = await content.decks();
  const dravya = await content.getMany("dravya_set");
  const summaries = allDecks(decks, dravya);
  const hasStarter = summaries.some((d) => d.starter);
  const subjectOf = (deckId: string) => {
    const e = content.entry(deckId.replace(/^deck\.(dravya\.)/, "$1"));
    if (deckId.startsWith("deck.sarangadhara")) return "samhita";
    return e?.subject_ids?.[0];
  };
  const groups: DeckGroup[] = groupBySubject(summaries, (d) => subjectOf(d.deck_id), await subjectOrder()).map((g) => ({
    subject: g.subject,
    label: g.subject === "samhita" ? { en: "Samhita · Sharangadhara", hi: "संहिता · शार्ङ्गधर" } : g.subject === "other" ? { en: "Other decks", hi: "अन्य डेक" } : { en: subjectName(g.subject, "en"), hi: subjectName(g.subject, "hi") },
    decks: g.items.map((d) => ({ deck_id: d.deck_id, sa: d.title, en: `${d.cards.length} cards${d.starter ? " · starter" : ""}` })),
  }));
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Flashcards", hi: "फ़्लैशकार्ड" } }]} />
      <h1><T k="flashcards_title" /></h1>
      <p className="muted small">SM-2 spaced repetition · <T k="offline_ready" /></p>
      {hasStarter && <p className="muted small"><T k="starter_deck_note" /></p>}
      <Suspense>
        <FlashcardsWithQuery decks={summaries} groups={groups} />
      </Suspense>
    </div>
  );
}
