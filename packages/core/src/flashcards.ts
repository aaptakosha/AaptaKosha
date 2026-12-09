import type { Dravya, DravyaSet, FlashcardDeck } from "./schema";

export type Flashcard = { card_id: string; front: string; back: string; deck_id: string; source_ref?: string };

export function deckCards(deck: FlashcardDeck): Flashcard[] {
  return deck.cards.map((c) => ({ ...c, deck_id: deck.content_id }));
}

/** Turns each dravya into recall cards (paryaya, rasa / guna / virya / vipaka, karma, dose, kalpa). */
export function dravyaCards(set: DravyaSet): Flashcard[] {
  const deck_id = `deck.${set.content_id}`;
  return set.items.flatMap((d: Dravya) => {
    const base = `${deck_id}.${d.dravya_id}`;
    const name = `${d.name_sa} (${d.name_en})`;
    return [
      { card_id: `${base}.rasa`, front: `${name} — रस?`, back: d.rasa.join(", ") },
      { card_id: `${base}.guna`, front: `${name} — गुण?`, back: d.guna.join(", ") },
      { card_id: `${base}.virya-vipaka`, front: `${name} — वीर्य / विपाक?`, back: `वीर्य: ${d.virya} · विपाक: ${d.vipaka}` },
      { card_id: `${base}.karma`, front: `${name} — कर्म?`, back: `${d.karma.join(", ")} · ${d.dosha_karma}` },
      { card_id: `${base}.paryaya`, front: `${name} — पर्याय?`, back: d.paryaya.join(", ") },
      { card_id: `${base}.matra-kalpa`, front: `${name} — मात्रा / प्रमुख कल्प?`, back: `${d.matra.join("; ")} · ${d.kalpa.join(", ")}` },
    ].map((c) => ({ ...c, deck_id, source_ref: set.content_id }));
  });
}

export type DeckSummary = { deck_id: string; title: string; cards: Flashcard[]; starter?: boolean };

/**
 * Every flashcard deck the app offers: authored decks plus the cards generated from each dravya set.
 * The single source for the flashcards screen and for any count shown elsewhere (home page, stats).
 */
export function allDecks(decks: readonly FlashcardDeck[], dravyaSets: readonly DravyaSet[]): DeckSummary[] {
  return [
    ...decks.map((d) => ({ deck_id: d.content_id, title: d.title_hi, cards: deckCards(d) })),
    ...dravyaSets.map((s) => ({ deck_id: `deck.${s.content_id}`, title: s.title_hi, cards: dravyaCards(s), starter: s.review_status === "needs_expert_review" })),
  ];
}

/** Total number of flashcards across {@link allDecks}. */
export function flashcardTotal(decks: readonly FlashcardDeck[], dravyaSets: readonly DravyaSet[]): number {
  return allDecks(decks, dravyaSets).reduce((a, d) => a + d.cards.length, 0);
}
