import type { Metadata } from "next";
import { Suspense } from "react";
import { deckCards, dravyaCards } from "@aaptakosha/core";
import { FlashcardsWithQuery } from "./with-query";
import { T } from "@/components/providers";
import { content } from "@/lib/content";

export const metadata: Metadata = { title: "Flashcards" };

export default async function FlashcardsPage() {
  const decks = await content.decks();
  const dravya = await content.getMany("dravya_set");
  const summaries = [
    ...decks.map((d) => ({ deck_id: d.content_id, title: d.title_hi, cards: deckCards(d) })),
    ...dravya.map((s) => ({ deck_id: `deck.${s.content_id}`, title: `${s.title_hi} ⚠`, cards: dravyaCards(s) })),
  ];
  return (
    <div className="stack">
      <h1><T k="flashcards_title" /></h1>
      <p className="muted small">SM-2 spaced repetition · <T k="offline_ready" /></p>
      <Suspense>
        <FlashcardsWithQuery decks={summaries} />
      </Suspense>
    </div>
  );
}
