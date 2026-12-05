import { useLocalSearchParams } from "expo-router";
import { useMemo, useState } from "react";
import { Pressable, ScrollView, StyleSheet, Text, View } from "react-native";
import { buildQueue, deckCards, dravyaCards, gradeForButton, recordReview, REVIEW_BUTTONS, type Flashcard, type ReviewButton } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, Loading, P, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { colors } from "../src/theme";
import { useAsync } from "../src/use-content";

type Deck = { deck_id: string; title: string; cards: Flashcard[] };

const GRADE_COLORS: Record<ReviewButton, string> = { again: colors.bad, hard: colors.turmeric, good: colors.forest, easy: colors.ok };

/** SM-2 spaced-repetition review across the flashcard decks and the Dravya cards. */
export default function FlashcardsScreen() {
  const { deck } = useLocalSearchParams<{ deck?: string }>();
  const decks = useAsync<Deck[]>(async () => {
    const ds = await content.decks();
    const dravya = await content.getMany("dravya_set");
    return [
      ...ds.map((d) => ({ deck_id: d.content_id, title: d.title_hi, cards: deckCards(d) })),
      ...dravya.map((s) => ({ deck_id: `deck.${s.content_id}`, title: `${s.title_hi} ⚠`, cards: dravyaCards(s) })),
    ];
  }, []);
  if (!decks) return <Loading />;
  return <Review decks={decks} initialDeck={deck} />;
}

function Review({ decks, initialDeck }: { decks: Deck[]; initialDeck?: string }) {
  const { t, data, update } = useApp();
  const [deckId, setDeckId] = useState<string>(initialDeck && decks.some((d) => d.deck_id === initialDeck) ? initialDeck : "all");
  const [flipped, setFlipped] = useState(false);
  // Freeze "now" per step so the queue does not reshuffle while a card is open.
  const [now, setNow] = useState(() => new Date());

  const cards = useMemo(() => (deckId === "all" ? decks.flatMap((d) => d.cards) : (decks.find((d) => d.deck_id === deckId)?.cards ?? [])), [decks, deckId]);
  const byId = useMemo(() => new Map(cards.map((c) => [c.card_id, c])), [cards]);
  const queue = useMemo(() => buildQueue(cards.map((c) => c.card_id), data.cards, { now, newLimit: 20 }), [cards, data.cards, now]);
  const dueCount = queue.filter((id) => data.cards[id]).length;
  const current = queue[0] ? byId.get(queue[0]) : undefined;

  const grade = (key: ReviewButton) => {
    if (!current) return;
    const reviewedAt = new Date();
    update((d) => recordReview(d, current.card_id, gradeForButton(key), reviewedAt));
    setFlipped(false);
    setNow(reviewedAt);
  };

  const pick = (id: string) => {
    setDeckId(id);
    setFlipped(false);
    setNow(new Date());
  };

  return (
    <Screen>
      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={st.decks} accessibilityLabel={t("deck")}>
        {[{ deck_id: "all", title: t("all_decks"), n: decks.reduce((a, d) => a + d.cards.length, 0) }, ...decks.map((d) => ({ deck_id: d.deck_id, title: d.title, n: d.cards.length }))].map((d) => (
          <Pressable key={d.deck_id} accessibilityRole="button" accessibilityState={{ selected: deckId === d.deck_id }} onPress={() => pick(d.deck_id)} style={[st.chip, deckId === d.deck_id && st.chipOn]}>
            <Text style={[st.chipText, deckId === d.deck_id && { color: colors.forest, fontWeight: "700" }]}>{d.title} ({d.n})</Text>
          </Pressable>
        ))}
      </ScrollView>
      <P muted small>{dueCount} {t("due_today")} · {queue.length - dueCount} {t("new_cards")} · SM-2</P>
      {current ? (
        <>
          <Pressable accessibilityRole="button" accessibilityLiveRegion="polite" onPress={() => setFlipped((f) => !f)} style={[st.card, flipped && { backgroundColor: colors.forestSoft }]}>
            {flipped ? <Text style={st.front}>{current.front}</Text> : null}
            <Text style={st.face} selectable>{flipped ? current.back : current.front}</Text>
            {!flipped ? <Text style={st.hint}>{t("show_answer")}</Text> : null}
          </Pressable>
          {flipped ? (
            <View style={st.grades}>
              {REVIEW_BUTTONS.map((b) => (
                <Pressable key={b.key} accessibilityRole="button" onPress={() => grade(b.key)} style={[st.grade, { backgroundColor: GRADE_COLORS[b.key] }]}>
                  <Text style={st.gradeText}>{t(b.key)}</Text>
                </Pressable>
              ))}
            </View>
          ) : null}
        </>
      ) : (
        <Card style={{ alignItems: "center" }}><P>🌿 {t("all_done")}</P></Card>
      )}
    </Screen>
  );
}

const st = StyleSheet.create({
  decks: { gap: 8, paddingVertical: 2 },
  chip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 6, backgroundColor: "#fff" },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { color: colors.muted, fontSize: 13 },
  card: { minHeight: 260, backgroundColor: "#fff", borderRadius: 18, borderWidth: 1, borderColor: colors.line, padding: 20, justifyContent: "center", alignItems: "center", gap: 12 },
  front: { fontSize: 14, color: colors.muted, textAlign: "center" },
  face: { fontSize: 20, lineHeight: 32, color: colors.ink, textAlign: "center" },
  hint: { fontSize: 13, color: colors.forest, fontWeight: "700" },
  grades: { flexDirection: "row", gap: 8 },
  grade: { flex: 1, borderRadius: 12, paddingVertical: 12, alignItems: "center" },
  gradeText: { color: "#fff", fontWeight: "700" },
});
