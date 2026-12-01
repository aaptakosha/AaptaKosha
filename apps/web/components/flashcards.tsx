"use client";
import { useMemo, useState } from "react";
import { buildQueue, gradeForButton, recordReview, REVIEW_BUTTONS, type Flashcard } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

export type DeckSummary = { deck_id: string; title: string; cards: Flashcard[] };

export function Flashcards({ decks, initialDeck }: { decks: DeckSummary[]; initialDeck?: string }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const [deckId, setDeckId] = useState<string>(initialDeck && decks.some((d) => d.deck_id === initialDeck) ? initialDeck : "all");
  const [flipped, setFlipped] = useState(false);
  // Freeze "now" per session step so the queue does not reshuffle while a card is open.
  const [now, setNow] = useState(() => new Date());

  const cards = useMemo(() => (deckId === "all" ? decks.flatMap((d) => d.cards) : decks.find((d) => d.deck_id === deckId)?.cards ?? []), [decks, deckId]);
  const byId = useMemo(() => new Map(cards.map((c) => [c.card_id, c])), [cards]);
  const queue = useMemo(() => buildQueue(cards.map((c) => c.card_id), data.cards, { now, newLimit: 20 }), [cards, data.cards, now]);
  const dueCount = queue.filter((id) => data.cards[id]).length;
  const current = queue[0] ? byId.get(queue[0]) : undefined;

  const grade = (key: (typeof REVIEW_BUTTONS)[number]["key"]) => {
    if (!current) return;
    const reviewedAt = new Date();
    update((d) => recordReview(d, current.card_id, gradeForButton(key), reviewedAt));
    setFlipped(false);
    setNow(reviewedAt);
  };

  return (
    <div className="flashcards">
      <div className="deck-picker">
        <select value={deckId} onChange={(e) => { setDeckId(e.target.value); setFlipped(false); }} aria-label="Deck">
          <option value="all">All decks ({decks.reduce((a, d) => a + d.cards.length, 0)})</option>
          {decks.map((d) => (
            <option key={d.deck_id} value={d.deck_id}>{d.title} ({d.cards.length})</option>
          ))}
        </select>
        <span className="muted">{dueCount} {t("due_today")} · {queue.length - dueCount} {t("new_cards")}</span>
      </div>
      {current ? (
        <div className="flashcard-wrap">
          <button type="button" className={flipped ? "flashcard flipped" : "flashcard"} onClick={() => setFlipped((f) => !f)} aria-live="polite">
            {flipped && <span className="flashcard-front">{current.front}</span>}
            <span className="flashcard-face">{flipped ? current.back : current.front}</span>
            {!flipped && <span className="flashcard-hint">{t("show_answer")}</span>}
          </button>
          {flipped && (
            <div className="grade-row">
              {REVIEW_BUTTONS.map((b) => (
                <button key={b.key} type="button" className={`btn grade grade-${b.key}`} onClick={() => grade(b.key)}>
                  {t(b.key)}
                </button>
              ))}
            </div>
          )}
        </div>
      ) : (
        <div className="card center"><p className="lead">🌿 {t("all_done")}</p></div>
      )}
    </div>
  );
}
