"use client";
import { useSearchParams } from "next/navigation";
import { Flashcards, type DeckSummary } from "@/components/flashcards";

export function FlashcardsWithQuery({ decks }: { decks: DeckSummary[] }) {
  const deck = useSearchParams().get("deck") ?? undefined;
  return <Flashcards key={deck ?? "all"} decks={decks} initialDeck={deck} />;
}
