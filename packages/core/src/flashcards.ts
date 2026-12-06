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
