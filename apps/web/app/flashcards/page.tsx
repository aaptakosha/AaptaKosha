import type { Metadata } from "next";
import { Suspense } from "react";
import { allDecks } from "@aaptakosha/core";
import { FlashcardsWithQuery } from "./with-query";
import { T } from "@/components/providers";
import { content } from "@/lib/content";

export const metadata: Metadata = { title: "Flashcards" };

export default async function FlashcardsPage() {
  const decks = await content.decks();
  const dravya = await content.getMany("dravya_set");
  const summaries = allDecks(decks, dravya);
  const hasStarter = summaries.some((d) => d.starter);
  return (
    <div className="stack">
      <h1><T k="flashcards_title" /></h1>
      <p className="muted small">SM-2 spaced repetition · <T k="offline_ready" /></p>
      {hasStarter && <p className="muted small"><T k="starter_deck_note" /></p>}
      <Suspense>
        <FlashcardsWithQuery decks={summaries} />
      </Suspense>
    </div>
  );
}
