"use client";
import { useSearchParams } from "next/navigation";
import { Flashcards, type DeckSummary } from "@/components/flashcards";

export function FlashcardsWithQuery({ decks }: { decks: DeckSummary[] }) {
  const params = useSearchParams();
  const deck = params.get("deck") ?? undefined;
  // ?dravya=a,b,c from "Revise these" on /dravya (ids are checked against the cards themselves).
  const dravyaIds = (params.get("dravya") ?? "").split(",").map((s) => s.trim()).filter((s) => /^[a-z0-9-]+$/.test(s));
  return <Flashcards key={`${deck ?? "all"}|${dravyaIds.join(",")}`} decks={decks} initialDeck={deck} dravyaIds={dravyaIds} />;
}
