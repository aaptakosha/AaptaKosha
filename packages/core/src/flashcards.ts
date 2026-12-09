import type { Dravya, DravyaSet, FlashcardDeck } from "./schema";

export type Flashcard = { card_id: string; front: string; back: string; deck_id: string; source_ref?: string };

export function deckCards(deck: FlashcardDeck): Flashcard[] {
  return deck.cards.map((c) => ({ ...c, deck_id: deck.content_id }));
}

/**
 * Turns each dravya into recall cards (rasa / guna / virya-vipaka, karma, paryaya, dose + kalpa).
 * A card is made only when its answer exists; card ids are stable so review history survives edits.
 */
export function dravyaCards(set: DravyaSet): Flashcard[] {
  const deck_id = `deck.${set.content_id}`;
  return set.items.flatMap((d: Dravya) => {
    const base = `${deck_id}.${d.dravya_id}`;
    const name = `${d.name_sa} (${d.name_en})`;
    const list = (v: readonly string[] | undefined, sep = ", ") => (v && v.length ? v.join(sep) : "");
    const vv = [d.virya ? `वीर्य: ${d.virya}` : "", d.vipaka ? `विपाक: ${d.vipaka}` : ""].filter(Boolean).join(" · ");
    const karma = [list(d.karma), d.dosha_karma ?? ""].filter(Boolean).join(" · ");
    const mk = [list(d.matra, "; "), list(d.kalpa)].filter(Boolean).join(" · ");
    const cards: Omit<Flashcard, "deck_id">[] = [
      { card_id: `${base}.rasa`, front: `${name} — रस?`, back: list(d.rasa) },
      { card_id: `${base}.guna`, front: `${name} — गुण?`, back: list(d.guna) },
      { card_id: `${base}.virya-vipaka`, front: `${name} — वीर्य / विपाक?`, back: vv },
      { card_id: `${base}.karma`, front: `${name} — कर्म?`, back: karma },
      { card_id: `${base}.paryaya`, front: `${name} — पर्याय?`, back: list(d.paryaya) },
      { card_id: `${base}.matra-kalpa`, front: `${name} — मात्रा / प्रमुख कल्प?`, back: mk },
    ];
    return cards.filter((c) => c.back).map((c) => ({ ...c, deck_id, source_ref: set.content_id }));
  });
}

/** The dravya a generated card belongs to ("deck.dravya.starter.amalaki.rasa" → "amalaki"), if any. */
export function dravyaIdOfCard(card: Flashcard): string | undefined {
  if (!card.deck_id.startsWith("deck.") || !card.card_id.startsWith(`${card.deck_id}.`)) return undefined;
  return card.card_id.slice(card.deck_id.length + 1).split(".")[0];
}

/** Only the cards of the chosen dravya ("Revise these"); all cards when `ids` is empty. */
export function cardsForDravya(cards: readonly Flashcard[], ids: readonly string[]): Flashcard[] {
  if (!ids.length) return [...cards];
  const want = new Set(ids);
  return cards.filter((c) => {
    const id = dravyaIdOfCard(c);
    return id !== undefined && want.has(id);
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
