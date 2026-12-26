import { useLocalSearchParams } from "expo-router";
import { useEffect, useMemo, useState } from "react";
import { FlatList, Pressable, ScrollView, StyleSheet, Text, View, useWindowDimensions } from "react-native";
import { allDecks, deckProgress, groupBySubject, subjectName, cardsForDravya, DAILY_NEW_CARDS, nextDueAt, studyQueue, gradeForButton, recordReview, REVIEW_BUTTONS, type Flashcard, type ReviewButton } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, Loading, P, Screen } from "../src/components/ui";
import { GroupTitle, LevelCard } from "../src/components/level-card";
import { useApp } from "../src/providers";
import { useColors, themed } from "../src/theme";
import { useAsync } from "../src/use-content";

type Deck = { deck_id: string; title: string; cards: Flashcard[] };

/** SM-2 spaced-repetition review across the flashcard decks and the Dravya cards. */
export default function FlashcardsScreen() {
  const { deck, dravya } = useLocalSearchParams<{ deck?: string; dravya?: string }>();
  const decks = useAsync<Deck[]>(async () => {
    const ds = await content.decks();
    const dravya = await content.getMany("dravya_set");
    return allDecks(ds, dravya);
  }, []);
  if (!decks) return <Loading />;
  const dravyaIds = (dravya ?? "").split(",").map((x) => x.trim()).filter((x) => /^[a-z0-9-]+$/.test(x));
  return <Review key={dravyaIds.join(",")} decks={decks} initialDeck={deck} dravyaIds={dravyaIds} />;
}

function Review({ decks, initialDeck, dravyaIds }: { decks: Deck[]; initialDeck?: string; dravyaIds: string[] }) {
  const colors = useColors();
  const GRADE_COLORS: Record<ReviewButton, string> = { again: colors.badFill, hard: colors.turmericFill, good: colors.forestFill, easy: colors.okFill };
  const st = useSt();

  const { t, data, update, locale } = useApp();
  const hi = locale === "hi";
  const [mode, setMode] = useState<"review" | "browse">("review");
  const [deckId, setDeckId] = useState<string>(initialDeck && decks.some((d) => d.deck_id === initialDeck) ? initialDeck : "all");
  const [flipped, setFlipped] = useState(false);
  // "now" moves on each grade (and when a relearning card comes due), never while a card is open.
  const [now, setNow] = useState(() => new Date());

  // "Revise these" from Dravya narrows to the chosen dravya and lifts the daily new-card cap for them.
  const idsKey = dravyaIds.join(",");
  const cards = useMemo(() => {
    const all = deckId === "all" ? decks.flatMap((d) => d.cards) : (decks.find((d) => d.deck_id === deckId)?.cards ?? []);
    return idsKey ? cardsForDravya(all, idsKey.split(",")) : all;
  }, [decks, deckId, idsKey]);
  const byId = useMemo(() => new Map(cards.map((c) => [c.card_id, c])), [cards]);
  // New cards are a daily cap (20 per local day, all decks); "now" is re-read on every grade.
  const { queue, due: dueCount, fresh: newCount } = useMemo(
    () => studyQueue(cards.map((c) => c.card_id), data.cards, { now, newLimit: idsKey ? DAILY_NEW_CARDS + cards.length : DAILY_NEW_CARDS }),
    [cards, data.cards, now, idsKey],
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
      <View style={st.modes}>
        {(["review", "browse"] as const).map((m) => (
          <Pressable key={m} accessibilityRole="button" accessibilityState={{ selected: mode === m }} onPress={() => setMode(m)} style={[st.mode, mode === m && st.modeOn]}>
            <Text style={[st.chipText, mode === m && { color: colors.onForest, fontWeight: "700" }]}>
              {m === "review" ? (hi ? "दोहराएँ (SM-2)" : "Review (SM-2)") : hi ? `सभी कार्ड देखें (${cards.length})` : `Browse all (${cards.length})`}
            </Text>
          </Pressable>
        ))}
      </View>
      {mode === "browse" ? <Browse key={deckId + idsKey} cards={cards} /> : <>
      <P muted small>{dueCount} {t("due_today")} · {newCount} {t("new_cards")} · SM-2</P>
      {idsKey ? <P small>{t("dravya_revising")} ({dravyaIds.length})</P> : null}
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
        <Card style={{ alignItems: "center", gap: 10 }}>
          <P>🌿 {t("all_done")}</P>
          {cards.length ? (
            <Pressable accessibilityRole="button" onPress={() => setMode("browse")} style={[st.mode, st.modeOn]}>
              <Text style={{ color: colors.onForest, fontWeight: "700" }}>{hi ? "सभी कार्ड फिर से देखें →" : "Browse all cards again →"}</Text>
            </Pressable>
          ) : null}
        </Card>
      )}
      </>}
      {!initialDeck && !idsKey ? <DeckGroups decks={decks} /> : null}
    </Screen>
  );
}

/** Every card in the deck, swipe left/right; tap a card to flip it. Does not change the SM-2 schedule. */
function Browse({ cards }: { cards: Flashcard[] }) {  const colors = useColors();
  const st = useSt();

  const { locale } = useApp();
  const { width } = useWindowDimensions();
  const w = width - 32;
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState<Record<string, boolean>>({});
  if (!cards.length) return <Card><P>{locale === "hi" ? "इस डेक में कोई कार्ड नहीं।" : "No cards in this deck."}</P></Card>;
  return (
    <View style={{ gap: 8 }}>
      <P muted small>{index + 1} / {cards.length} · {locale === "hi" ? "बाएँ-दाएँ स्वाइप करें, पलटने के लिए टैप करें" : "Swipe left or right · tap to flip"}</P>
      <FlatList
        data={cards}
        horizontal
        pagingEnabled
        nestedScrollEnabled
        showsHorizontalScrollIndicator={false}
        keyExtractor={(c) => c.card_id}
        getItemLayout={(_, i) => ({ length: w, offset: w * i, index: i })}
        initialNumToRender={3}
        windowSize={5}
        style={{ width: w }}
        onMomentumScrollEnd={(e) => setIndex(Math.round(e.nativeEvent.contentOffset.x / w))}
        renderItem={({ item }) => {
          const f = !!flipped[item.card_id];
          return (
            <View style={{ width: w }}>
              <Pressable accessibilityRole="button" onPress={() => setFlipped((m) => ({ ...m, [item.card_id]: !f }))} style={[st.card, f && { backgroundColor: colors.forestSoft }]}>
                {f ? <Text style={st.front}>{item.front}</Text> : null}
                <Text style={st.face}>{f ? item.back : item.front}</Text>
                {!f ? <Text style={st.hint}>{locale === "hi" ? "उत्तर देखें" : "Show answer"}</Text> : null}
              </Pressable>
            </View>
          );
        }}
      />
    </View>
  );
}

/** Deck cards grouped by subject (curriculum order); each opens a review of that deck. */
function DeckGroups({ decks }: { decks: Deck[] }) {  const colors = useColors();

  const { t, locale, data } = useApp();
  const subjectOf = (id: string) => (id.startsWith("deck.sarangadhara") ? "samhita" : content.entry(id.replace(/^deck\.(dravya\.)/, "$1"))?.subject_ids?.[0]);
  const groups = groupBySubject(decks, (d) => subjectOf(d.deck_id), SUBJECT_ORDER);
  return (
    <View style={{ gap: 8, marginTop: 8 }}>
      {groups.map((g) => (
        <View key={g.subject} style={{ gap: 8 }}>
          <GroupTitle>{g.subject === "samhita" ? (locale === "hi" ? "संहिता · शार्ङ्गधर" : "Samhita · Sharangadhara") : g.subject === "other" ? (locale === "hi" ? "अन्य डेक" : "Other decks") : subjectName(g.subject, locale)}</GroupTitle>
          {g.items.map((d) => {
            const p = deckProgress(d.cards.map((c) => c.card_id), data.cards);
            return (
              <LevelCard
                key={d.deck_id}
                href={{ pathname: "/flashcards", params: { deck: d.deck_id } }}
                sa={d.title}
                en={locale === "hi" ? `${d.cards.length} कार्ड` : `${d.cards.length} cards`}
                extra={locale === "hi" ? `${p.due} बकाया · ${p.fresh} नए · ${p.masteredPercent}% पक्के` : `${p.due} due · ${p.fresh} new · ${p.masteredPercent}% mastered`}
                accent={colors.plum}
                soonLabel={t("coming_soon")}
              />
            );
          })}
        </View>
      ))}
    </View>
  );
}

const SUBJECT_ORDER = ["AyUG-SN-AI", "AyUG-PV", "AyUG-SA1", "AyUG-RS", "AyUG-KS", "AyUG-RB", "AyUG-AT", "AyUG-SA2", "AyUG-DG", "AyUG-RN", "AyUG-SW"];

const useSt = themed((colors) => StyleSheet.create({
  decks: { gap: 8, paddingVertical: 2 },
  modes: { flexDirection: "row", gap: 8 },
  mode: { borderWidth: 1, borderColor: colors.forest, borderRadius: 999, paddingHorizontal: 14, paddingVertical: 7 },
  modeOn: { backgroundColor: colors.forest },
  chip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 6, backgroundColor: colors.fieldBg },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { color: colors.muted, fontSize: 13 },
  card: { minHeight: 260, backgroundColor: colors.fieldBg, borderRadius: 18, borderWidth: 1, borderColor: colors.line, padding: 20, justifyContent: "center", alignItems: "center", gap: 12 },
  front: { fontSize: 14, color: colors.muted, textAlign: "center" },
  face: { fontSize: 20, lineHeight: 32, color: colors.ink, textAlign: "center" },
  hint: { fontSize: 13, color: colors.forest, fontWeight: "700" },
  grades: { flexDirection: "row", gap: 8 },
  grade: { flex: 1, borderRadius: 12, paddingVertical: 12, alignItems: "center" },
  gradeText: { color: colors.onForest, fontWeight: "700" },
}));
