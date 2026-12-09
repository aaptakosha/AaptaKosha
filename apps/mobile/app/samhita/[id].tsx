import { router, Stack, useLocalSearchParams } from "expo-router";
import { useCallback, useMemo, useRef, useState } from "react";
import { FlatList, Pressable, StyleSheet, Text, View } from "react-native";
import { countLabel, buildReaderGroups, chapterReviewSummary, readingPercent, recordProgress, adjacentChapters, showVerseBadge, verseReview, verseReviewBadgeFor, type VerseReview, type SamhitaChapter, type TikaBlock, type Verse } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, H1, Loading, Notice, P, Pill, Sanskrit, s } from "../../src/components/ui";
import { ReviewBadge } from "../../src/components/review-badge";
import { VerseActions } from "../../src/components/verse-actions";
import { useApp } from "../../src/providers";
import { colors, samhitaAccent } from "../../src/theme";

const allChapters = content.list("samhita_chapter");
import { useContent } from "../../src/use-content";

type Row =
  | { type: "head" }
  | { type: "unit"; key: string; title: string; summary?: string }
  | { type: "verse"; key: string; verse: Verse; index: number }
  | { type: "block"; key: string; block: TikaBlock };

function rowsOf(ch: SamhitaChapter): Row[] {
  const rows: Row[] = [{ type: "head" }];
  for (const g of buildReaderGroups(ch)) {
    if (g.unit) rows.push({ type: "unit", key: g.unit.unit_id, title: g.unit.title_hi, summary: g.unit.summary_hi });
    for (const it of g.items) {
      if (it.type === "verse") rows.push({ type: "verse", key: it.verse.verse_id, verse: it.verse, index: it.index });
      else rows.push({ type: "block", key: `${it.block.block_id}-${rows.length}`, block: it.block });
    }
  }
  return rows;
}

function Collapsible({ title, children }: { title: string; children: React.ReactNode }) {
  const [open, setOpen] = useState(false);
  return (
    <View>
      <Pressable onPress={() => setOpen((o) => !o)} accessibilityRole="button" accessibilityState={{ expanded: open }}>
        <Text style={s.layerLabel}>{open ? "▾" : "▸"} {title}</Text>
      </Pressable>
      {open ? children : null}
    </View>
  );
}

function VerseCard({ v, chapterId, summary }: { v: Verse; chapterId: string; summary: { review: VerseReview; count: number }[] }) {
  const { t } = useApp();
  // The chapter head shows per-state counts; a verse repeats only what differs from the majority (and doubtful readings).
  const r = verseReview(v);
  const review = r && showVerseBadge(r, summary) ? verseReviewBadgeFor(r) : undefined;
  return (
    <Card style={[st.verse, v.kind === "editorial" && { borderStyle: "dashed" }]}>
      <View style={st.verseHead}>
        <Text style={st.label}>{v.label || "•"}</Text>
        {v.section_hi ? <Text style={[s.small, s.muted]}>{v.section_hi}</Text> : null}
        {v.recitation ? <Pill text={t("recitation")} /> : null}
        {v.quality_flags?.some((f) => !f.startsWith("reading_doubtful")) && r !== "doubtful" ? <Pill warn text="⚠ source check" /> : null}
        {v.tier === "important" ? <Pill text="★ महत्त्वपूर्ण" /> : null}
        {review ? <ReviewBadge badge={review} /> : null}
      </View>
      {/* Study order: श्लोक → हिन्दी अनुवाद → व्याख्या → टीका */}
      <Sanskrit>{v.sanskrit}</Sanskrit>
      {v.padaccheda_sa || v.anvaya_sa || v.shabdartha?.length ? (
        <Collapsible title="पदच्छेद · अन्वय · शब्दार्थ">
          {v.padaccheda_sa ? <P>{`पदच्छेद: ${v.padaccheda_sa}`}</P> : null}
          {v.anvaya_sa ? <P>{`अन्वय: ${v.anvaya_sa}`}</P> : null}
          {v.shabdartha?.length ? <P>{v.shabdartha.map((w) => `${w.pada} — ${w.artha_hi}`).join(" · ")}</P> : null}
        </Collapsible>
      ) : null}
      {v.bhavartha_hi ? (<><Text style={s.layerLabel}>भावार्थ</Text><P>{v.bhavartha_hi}</P></>) : null}
      {v.anuvad_hi ? (<><Text style={s.layerLabel}>{t("anuvad")}</Text><P>{v.anuvad_hi}</P></>) : null}
      {v.vyakhya_hi ? (<><Text style={s.layerLabel}>{t("vyakhya")}</Text><P>{v.vyakhya_hi}</P></>) : null}
      {v.vyakhya_en ? (<><Text style={s.layerLabel}>{t("vyakhya")} (English)</Text><P>{v.vyakhya_en}</P></>) : null}
      {v.tika?.map((tk) => (
        <Collapsible key={tk.commentary_id} title={tk.author ? `${tk.label_hi} · ${tk.author}` : tk.label_hi}>
          <P>{tk.text_hi}</P>
        </Collapsible>
      ))}
      <VerseActions contentId={chapterId} verseId={v.verse_id} label={v.label} />
    </Card>
  );
}

export default function Reader() {
  const { id, verse } = useLocalSearchParams<{ id: string; verse?: string }>();
  const { t, locale, update } = useApp();
  const { doc: ch, error } = useContent(id, "samhita_chapter");
  const rows = useMemo(() => (ch ? rowsOf(ch) : []), [ch]);
  const review = useMemo(() => (ch ? chapterReviewSummary(ch.verses) : []), [ch]);
  const listRef = useRef<FlatList<Row>>(null);
  const furthest = useRef(-1);
  const scrolled = useRef(false);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const onViewable = useCallback(
    ({ viewableItems }: { viewableItems: ReadonlyArray<{ item: unknown }> }) => {
      if (!ch) return;
      for (const vi of viewableItems) {
        const row = vi.item as Row;
        if (row.type === "verse" && row.index > furthest.current) furthest.current = row.index;
      }
      if (timer.current) clearTimeout(timer.current);
      timer.current = setTimeout(() => {
        const i = furthest.current;
        if (i >= 0) update((d) => recordProgress(d, ch.content_id, readingPercent(ch, i), ch.verses[i]?.verse_id));
        else if (!ch.verses.length) update((d) => recordProgress(d, ch.content_id, 100));
      }, 1500);
    },
    [ch, update],
  );
  const viewConfig = useRef({ itemVisiblePercentThreshold: 60 });

  if (error) return <P>{error}</P>;
  if (!ch) return <Loading />;

  const target = verse ? rows.findIndex((r) => r.type === "verse" && (r.verse.verse_id === verse || r.verse.legacy_id === verse)) : -1;

  const accent = samhitaAccent(ch.text_id);
  const { prev, next } = adjacentChapters(ch.content_id, allChapters);
  const open = (id: string) => router.replace({ pathname: "/samhita/[id]", params: { id } });

  return (
    <>
      <Stack.Screen options={{ title: ch.title_hi, headerTintColor: accent.ink }} />
      <FlatList
        ref={listRef}
        style={{ backgroundColor: colors.paper }}
        contentContainerStyle={{ padding: 16, paddingBottom: 60, gap: 10 }}
        data={rows}
        keyExtractor={(r, i) => (r.type === "head" ? "head" : r.key ?? String(i))}
        initialNumToRender={12}
        windowSize={11}
        onViewableItemsChanged={onViewable}
        viewabilityConfig={viewConfig.current}
        onLayout={() => {
          if (target > 0 && !scrolled.current) {
            scrolled.current = true;
            setTimeout(() => listRef.current?.scrollToIndex({ index: target, animated: false }), 50);
          }
        }}
        onScrollToIndexFailed={(info) => {
          listRef.current?.scrollToOffset({ offset: info.averageItemLength * info.index, animated: false });
          setTimeout(() => listRef.current?.scrollToIndex({ index: info.index, animated: false }), 200);
        }}
        renderItem={({ item }) => {
          switch (item.type) {
            case "head":
              return (
                <View style={{ gap: 6, marginBottom: 6, borderLeftWidth: 4, borderLeftColor: accent.strong, paddingLeft: 12 }}>
                  <Text style={[st.eyebrow, { color: accent.ink }]}>{ch.text_title_hi} · {ch.section_title_hi} · {ch.chapter_no}</Text>
                  <H1>{ch.title_hi}</H1>
                  {ch.title_en ? <P muted>{ch.title_en}</P> : null}
                  <P muted small>{`${countLabel(locale, ch.verses.length, "verses")} · ${t(`completeness_${ch.completeness}`)}`}</P>
                  {review.length ? <View style={st.reviewRow}>{review.map((r) => <ReviewBadge key={r.review} badge={verseReviewBadgeFor(r.review)} count={r.count} />)}</View> : null}
                  {ch.academic_only ? <Notice>{t("academic_disclaimer")}</Notice> : null}
                  {ch.units.length ? (
                    <Collapsible title={`${t("units")} (${ch.units.length})`}>
                      {ch.units.map((u) => (
                        <Text
                          key={u.unit_id}
                          style={st.toc}
                          accessibilityRole="link"
                          onPress={() => {
                            const i = rows.findIndex((r) => r.type === "unit" && r.key === u.unit_id);
                            if (i > 0) listRef.current?.scrollToIndex({ index: i, animated: true });
                          }}
                        >
                          {u.title_hi}{u.range ? ` (${u.range})` : ""}
                        </Text>
                      ))}
                    </Collapsible>
                  ) : null}
                  {ch.range_notes?.length ? (
                    <Collapsible title={t("range_notes")}>
                      {ch.range_notes.map((r, i) => <P key={i}><Text style={{ fontWeight: "700" }}>{r.range} — </Text>{r.text_hi}</P>)}
                    </Collapsible>
                  ) : null}
                  <VerseActions contentId={ch.content_id} label={ch.title_hi} />
                </View>
              );
            case "unit":
              return (
                <View style={st.unit}>
                  <Text style={st.unitTitle}>{item.title}</Text>
                  {item.summary ? <P muted small>{item.summary}</P> : null}
                </View>
              );
            case "verse":
              return <VerseCard v={item.verse} chapterId={ch.content_id} summary={review} />;
            case "block":
              return (
                <View style={st.block}>
                  <Collapsible title={`${t("tika")}${item.block.range ? ` (${item.block.range})` : ""}${item.block.title_hi ? ` — ${item.block.title_hi}` : ""}`}>
                    {item.block.entries.map((e) => <P key={e.commentary_id}><Text style={{ fontWeight: "700" }}>{e.label_hi}: </Text>{e.text_hi}</P>)}
                  </Collapsible>
                </View>
              );
          }
        }}
        ListFooterComponent={
          <View style={{ gap: 10, marginTop: 10 }}>
            {prev || next ? (
              <View style={st.prevNext}>
                {prev ? <Button small variant="ghost" style={{ flex: 1 }} title={`‹ ${t("previous_chapter")}`} onPress={() => open(prev.content_id)} /> : <View style={{ flex: 1 }} />}
                {next ? <Button small style={{ flex: 1, backgroundColor: accent.strong }} title={`${t("next_chapter")} ›`} onPress={() => open(next.content_id)} /> : <View style={{ flex: 1 }} />}
              </View>
            ) : null}
            {ch.colophon ? <Sanskrit>{ch.colophon}</Sanskrit> : null}
            {ch.study_aids?.map((a) => (
              <Card key={a.aid_id}>
                <Text style={s.h2}>{a.title_hi}</Text>
                {a.columns && a.rows ? (
                  <View style={st.table}>
                    {[a.columns, ...a.rows].map((r, i) => (
                      <View key={i} style={[st.tr, i === 0 && { backgroundColor: colors.forestSoft }]}>
                        {r.map((c, j) => <Text key={j} style={[st.td, i === 0 && { fontWeight: "700" }]}>{c}</Text>)}
                      </View>
                    ))}
                  </View>
                ) : null}
                {a.steps?.map((stp, i) => <P key={i}>{i + 1}. {typeof stp === "string" ? stp : JSON.stringify(stp)}</P>)}
                {a.note_hi ? <P muted>{a.note_hi}</P> : null}
              </Card>
            ))}
            {ch.study_prompts?.length ? (
              <Card><Text style={s.h2}>{t("study_prompts")}</Text>{ch.study_prompts.map((p, i) => <P key={i}>{i + 1}. {p.prompt_hi}</P>)}</Card>
            ) : null}
            {ch.editorial_notes?.length ? <Card>{ch.editorial_notes.map((n, i) => <P key={i} small muted>{n}</P>)}</Card> : null}
            {ch.sources.length ? (
              <Card><Text style={s.h2}>{t("sources")}</Text>{ch.sources.map((src, i) => <P key={i} small muted>{src.name}{src.role ? ` — ${src.role}` : ""}</P>)}</Card>
            ) : null}
          </View>
        }
      />
    </>
  );
}

const st = StyleSheet.create({
  reviewRow: { flexDirection: "row", flexWrap: "wrap", gap: 6 },
  verse: { gap: 4 },
  verseHead: { flexDirection: "row", gap: 8, alignItems: "center", flexWrap: "wrap" },
  label: { fontWeight: "700", color: colors.turmeric },
  unit: { marginTop: 14, borderBottomWidth: 2, borderBottomColor: colors.turmericSoft, paddingBottom: 4 },
  unitTitle: { fontSize: 18, fontWeight: "700", color: colors.forest },
  toc: { color: colors.forest, paddingVertical: 4, fontSize: 15 },
  table: { borderWidth: 1, borderColor: colors.line, borderRadius: 8, overflow: "hidden" },
  tr: { flexDirection: "row", borderBottomWidth: 1, borderBottomColor: colors.line },
  td: { flex: 1, padding: 6, fontSize: 14, color: colors.ink },
  block: { backgroundColor: colors.forestSoft, borderRadius: 10, padding: 12 },
  eyebrow: { fontSize: 12, fontWeight: "700", letterSpacing: 0.6, textTransform: "uppercase" },
  prevNext: { flexDirection: "row", gap: 10 },
});
