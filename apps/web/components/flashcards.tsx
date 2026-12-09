"use client";
import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { cardsForDravya, gradeForButton, DAILY_NEW_CARDS, nextDueAt, recordReview, REVIEW_BUTTONS, studyQueue, type Flashcard } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

export type DeckSummary = { deck_id: string; title: string; cards: Flashcard[] };

export function Flashcards({ decks, initialDeck, dravyaIds = [] }: { decks: DeckSummary[]; initialDeck?: string; dravyaIds?: string[] }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const [deckId, setDeckId] = useState<string>(initialDeck && decks.some((d) => d.deck_id === initialDeck) ? initialDeck : "all");
  const [flipped, setFlipped] = useState(false);
  // "now" moves on each grade (and when a relearning card comes due), never while a card is open.
  const [now, setNow] = useState(() => new Date());

  // "Revise these" on /dravya narrows the deck to the chosen dravya and lifts the daily new-card cap for them.
  const revising = dravyaIds.length > 0;
  const idsKey = dravyaIds.join(",");
  const cards = useMemo(() => {
    const all = deckId === "all" ? decks.flatMap((d) => d.cards) : decks.find((d) => d.deck_id === deckId)?.cards ?? [];
    return idsKey ? cardsForDravya(all, idsKey.split(",")) : all;
  }, [decks, deckId, idsKey]);
  const byId = useMemo(() => new Map(cards.map((c) => [c.card_id, c])), [cards]);
  // New cards are a daily cap (20 per local day, all decks); "now" is re-read on every grade.
  const { queue, due: dueCount, fresh: newCount } = useMemo(
    () => studyQueue(cards.map((c) => c.card_id), data.cards, { now, newLimit: revising ? DAILY_NEW_CARDS + cards.length : DAILY_NEW_CARDS }),
    [cards, data.cards, now, revising],
  );
  const current = queue[0] ? byId.get(queue[0]) : undefined;
  // With nothing to show, wake up when the next relearning card ("Again", a few minutes) comes due.
  const wakeAt = useMemo(() => (current ? undefined : nextDueAt(cards.map((c) => c.card_id), data.cards, now)), [current, cards, data.cards, now]);
  useEffect(() => {
    if (!wakeAt) return;
    const ms = wakeAt.getTime() - Date.now();
    if (ms > 30 * 60 * 1000) return;
    const id = setTimeout(() => setNow(new Date()), Math.max(0, ms) + 500);
    return () => clearTimeout(id);
  }, [wakeAt]);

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
        <span className="muted">{dueCount} {t("due_today")} · {newCount} {t("new_cards")}</span>
      </div>
      {revising && (
        <p className="notice small">
          {t("dravya_revising")} ({dravyaIds.length}) · <Link href="/flashcards">{t("dravya_clear")}</Link>
        </p>
      )}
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
