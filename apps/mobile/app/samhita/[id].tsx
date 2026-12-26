import { router, Stack, useLocalSearchParams } from "expo-router";
import { useCallback, useMemo, useRef, useState } from "react";
import { FlatList, Pressable, StyleSheet, Text, View, type TextStyle } from "react-native";
import { countLabel, buildReaderGroups, chapterReviewSummary, readingPercent, recordProgress, adjacentChapters, availableLayers, showVerseBadge, showsLayer, sthanaTitle, verseReview, verseReviewBadgeFor, withGroupLayers, type Layer, type ReaderSettings, type RegistryEntry, type VerseReview, type SamhitaChapter, type TikaBlock, type Verse } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Button, Card, Loading, Notice, P, Pill } from "../../src/components/ui";
import { ReaderToolbar } from "../../src/components/reader-toolbar";
import { ReviewBadge } from "../../src/components/review-badge";
import { VerseActions } from "../../src/components/verse-actions";
import { VerseMenuButton, VerseNotes } from "../../src/components/verse-menu";
import { useApp } from "../../src/providers";
import { tintColors, useReaderSettings, type TintColors } from "../../src/reader-settings";
import { samhitaAccent, useColors, themed } from "../../src/theme";
import { useContent } from "../../src/use-content";

const allChapters = content.list("samhita_chapter");

type Row =
  | { type: "head" }
  | { type: "toolbar" }
  | { type: "unit"; key: string; title: string; summary?: string }
  | { type: "verse"; key: string; verse: Verse; index: number }
  | { type: "block"; key: string; block: TikaBlock };

function rowsOf(ch: SamhitaChapter): Row[] {
  const rows: Row[] = [{ type: "head" }, { type: "toolbar" }];
  for (const g of buildReaderGroups(ch)) {
    if (g.unit) rows.push({ type: "unit", key: g.unit.unit_id, title: g.unit.title_hi, summary: g.unit.summary_hi });
    for (const it of g.items) {
      if (it.type === "verse") rows.push({ type: "verse", key: it.verse.verse_id, verse: it.verse, index: it.index });
      else rows.push({ type: "block", key: `${it.block.block_id}-${rows.length}`, block: it.block });
    }
  }
  return rows;
}

function Collapsible({ title, children, color }: { title: string; children: React.ReactNode; color?: string }) {
  const st = useSt();
  const colors = useColors();
  const ink = color ?? colors.forest;

  const [open, setOpen] = useState(false);
  return (
    <View>
      <Pressable onPress={() => setOpen((o) => !o)} accessibilityRole="button" accessibilityState={{ expanded: open }} hitSlop={4}>
        <Text style={[st.layerLabel, { color: ink }]}>{open ? "▾" : "▸"} {title}</Text>
      </Pressable>
      {open ? children : null}
    </View>
  );
}

/** Text styles that follow the reading settings and paper tint. */
function textStyles(rs: ReaderSettings, tint: TintColors, layerLabel: TextStyle) {

  return {
    sanskrit: { fontSize: rs.shloka, lineHeight: Math.round(rs.shloka * rs.lh), color: tint.sanskrit },
    hindi: { fontSize: rs.hindi, lineHeight: Math.round(rs.hindi * rs.lh), color: tint.ink },
    label: [layerLabel, { color: tint.label }],
  };
}

type Editing = { verseId: string; noteId: string } | null;

function VerseCard({ v, index, chapterId, summary, rs, tint, editing, setEditing }: { v: Verse; index: number; chapterId: string; summary: { review: VerseReview; count: number }[]; rs: ReaderSettings; tint: TintColors; editing: Editing; setEditing: (e: Editing) => void }) {  const st = useSt();

  const { t } = useApp();
  // The chapter head shows per-state counts; a verse repeats only what differs from the majority (and doubtful readings).
  const r = verseReview(v);
  const review = r && showVerseBadge(r, summary) ? verseReviewBadgeFor(r) : undefined;
  const ts = textStyles(rs, tint, st.layerLabel);
  const show = (l: Layer) => showsLayer(rs.layer, l);
  const P2 = ({ children, lang }: { children: React.ReactNode; lang?: "en" }) => <Text style={[ts.hindi, lang === "en" && { fontSize: Math.max(14, rs.hindi - 2) }]} selectable>{children}</Text>;
  return (
    <View style={[st.verse, { backgroundColor: tint.card, borderColor: tint.line }, v.kind === "editorial" && { borderStyle: "dashed" }]}>
      <View style={st.verseHead}>
        <Text style={[st.label, rs.tint === "night" && { color: tint.label }]}>{v.label || "•"}</Text>
        {v.section_hi ? <Text style={[st.small, { color: tint.muted }]}>{v.section_hi}</Text> : null}
        {v.recitation ? <Pill text={t("recitation")} /> : null}
        {v.quality_flags?.some((f) => !f.startsWith("reading_doubtful")) && r !== "doubtful" ? <Pill warn text="⚠ source text needs editorial check" /> : null}
        {v.tier === "important" ? <Pill text="★ महत्त्वपूर्ण श्लोक" /> : null}
        {review ? <ReviewBadge badge={review} /> : null}
        <VerseMenuButton contentId={chapterId} verseId={v.verse_id} label={v.label || String(index + 1)} tint={tint} onAddNote={() => setEditing({ verseId: v.verse_id, noteId: "new" })} />
      </View>
      {/* Fixed study order: श्लोक → (पदच्छेद · अन्वय · शब्दार्थ) → भावार्थ → हिन्दी अनुवाद → व्याख्या → टीका */}
      <Text style={ts.sanskrit} selectable>{v.sanskrit}</Text>
      {show("anuvad") && (v.padaccheda_sa || v.anvaya_sa || v.shabdartha?.length) ? (
        <Collapsible title="पदच्छेद · अन्वय · शब्दार्थ" color={tint.label}>
          {v.padaccheda_sa ? <P2>{`पदच्छेद: ${v.padaccheda_sa}`}</P2> : null}
          {v.anvaya_sa ? <P2>{`अन्वय: ${v.anvaya_sa}`}</P2> : null}
          {v.shabdartha?.length ? v.shabdartha.map((w, i) => (<P2 key={i}>{`${w.pada} — ${w.artha_hi}`}</P2>)) : null}
        </Collapsible>
      ) : null}
      {show("anuvad") && v.bhavartha_hi ? (<><Text style={ts.label}>भावार्थ</Text><Text style={[ts.hindi, { fontWeight: "700" }]} selectable>{v.bhavartha_hi}</Text></>) : null}
      {show("anuvad") && v.anuvad_hi ? (<><Text style={ts.label}>{t("anuvad")}</Text><P2>{v.anuvad_hi}</P2></>) : null}
      {show("vyakhya") && v.vyakhya_hi ? (<><Text style={ts.label}>{t("vyakhya")}</Text><P2>{v.vyakhya_hi}</P2></>) : null}
      {show("vyakhya") && v.vyakhya_en ? (<><Text style={ts.label}>{t("vyakhya")} (English)</Text><P2 lang="en">{v.vyakhya_en}</P2></>) : null}
      {show("tika")
        ? v.tika?.map((tk) => (
            <Collapsible key={tk.commentary_id} title={tk.author ? `${tk.label_hi} · ${tk.author}` : tk.label_hi} color={tint.label}>
              <P2>{tk.text_hi}</P2>
            </Collapsible>
          ))
        : null}
      <VerseNotes
        contentId={chapterId}
        verseId={v.verse_id}
        tint={tint}
        editing={editing?.verseId === v.verse_id ? editing.noteId : null}
        setEditing={(id) => setEditing(id ? { verseId: v.verse_id, noteId: id } : null)}
      />
    </View>
  );
}

function ChapterNav({ prev, next, accent, onOpen, withTitles }: { prev?: RegistryEntry; next?: RegistryEntry; accent: string; onOpen: (id: string) => void; withTitles?: boolean }) {  const st = useSt();

  const { t } = useApp();
  if (!prev && !next) return null;
  return (
    <View style={st.prevNext} accessibilityRole="toolbar" accessibilityLabel={t("chapter_nav")}>
      {prev ? <Button small variant="ghost" style={{ flex: 1 }} title={`‹ ${t("previous_chapter")}${withTitles ? `\n${prev.chapter_no}. ${prev.title_hi ?? ""}` : ""}`} onPress={() => onOpen(prev.content_id)} /> : <View style={{ flex: 1 }} />}
      {next ? <Button small style={{ flex: 1, backgroundColor: accent }} title={`${t("next_chapter")} ›${withTitles ? `\n${next.chapter_no}. ${next.title_hi ?? ""}` : ""}`} onPress={() => onOpen(next.content_id)} /> : <View style={{ flex: 1 }} />}
    </View>
  );
}

export default function Reader() {  const colors = useColors();
  const st = useSt();

  const { id, verse } = useLocalSearchParams<{ id: string; verse?: string }>();
  const { t, locale, update } = useApp();
  const { doc: rawChapter, error } = useContent(id, "samhita_chapter");
  const ch = useMemo(() => (rawChapter ? withGroupLayers(rawChapter) : rawChapter), [rawChapter]);
  const { settings: rs, update: setRs } = useReaderSettings();
  const tint = tintColors(colors)[rs.tint];
  const [editing, setEditing] = useState<Editing>(null);
  const rows = useMemo(() => (ch ? rowsOf(ch) : []), [ch]);
  const review = useMemo(() => (ch ? chapterReviewSummary(ch.verses) : []), [ch]);
  const available = useMemo(() => (ch ? availableLayers(ch) : { shloka: true, anuvad: false, vyakhya: false, tika: false }), [ch]);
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

  const accent = samhitaAccent(colors, ch.text_id);
  const sthana = sthanaTitle(ch.text_id, ch.section_id);
  const { prev, next } = adjacentChapters(ch.content_id, allChapters);
  const open = (id: string) => router.replace({ pathname: "/samhita/[id]", params: { id } });
  const ts = textStyles(rs, tint, st.layerLabel);
  const hasSources = Boolean(ch.editorial_notes?.length || ch.sources.length);

  return (
    <>
      <Stack.Screen options={{ title: ch.title_hi, headerTintColor: accent.ink }} />
      <FlatList
        ref={listRef}
        style={{ backgroundColor: tint.bg }}
        contentContainerStyle={{ padding: 16, paddingTop: 8, paddingBottom: 60, gap: 10 }}
        data={rows}
        extraData={{ rs, editing }}
        stickyHeaderIndices={[1]}
        keyExtractor={(r, i) => (r.type === "head" ? "head" : r.type === "toolbar" ? "toolbar" : r.key ?? String(i))}
        initialNumToRender={12}
        windowSize={11}
        keyboardShouldPersistTaps="handled"
        onViewableItemsChanged={onViewable}
        viewabilityConfig={viewConfig.current}
        onLayout={() => {
          if (target > 0 && !scrolled.current) {
            scrolled.current = true;
            setTimeout(() => listRef.current?.scrollToIndex({ index: target, animated: false, viewOffset: 56 }), 50);
          }
        }}
        onScrollToIndexFailed={(info) => {
          listRef.current?.scrollToOffset({ offset: info.averageItemLength * info.index, animated: false });
          setTimeout(() => listRef.current?.scrollToIndex({ index: info.index, animated: false, viewOffset: 56 }), 200);
        }}
        renderItem={({ item }) => {
          switch (item.type) {
            case "head":
              return (
                <View style={{ gap: 6, marginBottom: 2 }}>
                  <View style={{ gap: 6, borderLeftWidth: 4, borderLeftColor: accent.strong, paddingLeft: 12 }}>
                    <Text style={[st.eyebrow, { color: rs.tint === "night" ? tint.label : accent.ink }]}>{ch.text_title_hi} · {sthana?.hi ?? ch.section_title_hi} · {ch.chapter_no}</Text>
                    <Text style={[st.h1, { color: tint.ink }]} accessibilityRole="header">{ch.title_hi}</Text>
                    {ch.title_en ? <Text style={[st.p, { color: tint.muted }]}>{ch.title_en}</Text> : null}
                    <Text style={[st.small, { color: tint.muted }]}>{`${countLabel(locale, ch.verses.length, "verses")} · ${t(`completeness_${ch.completeness}`)}`}</Text>
                    {review.length ? <View style={st.reviewRow}>{review.map((r) => <ReviewBadge key={r.review} badge={verseReviewBadgeFor(r.review)} count={r.count} />)}</View> : null}
                    {ch.academic_only ? <Notice>{t("academic_disclaimer")}</Notice> : null}
                    {ch.units.length ? (
                      <Collapsible title={`${t("units")} (${ch.units.length})`} color={tint.label}>
                        {ch.units.map((u) => (
                          <Text
                            key={u.unit_id}
                            style={[st.toc, { color: tint.link }]}
                            accessibilityRole="link"
                            onPress={() => {
                              const i = rows.findIndex((r) => r.type === "unit" && r.key === u.unit_id);
                              if (i > 0) listRef.current?.scrollToIndex({ index: i, animated: true, viewOffset: 56 });
                            }}
                          >
                            {u.title_hi}{u.range ? ` (${u.range})` : ""}
                          </Text>
                        ))}
                      </Collapsible>
                    ) : null}
                    {ch.range_notes?.length ? (
                      <Collapsible title={t("range_notes")} color={tint.label}>
                        {ch.range_notes.map((r, i) => <Text key={i} style={ts.hindi}><Text style={{ fontWeight: "700" }}>{r.range} — </Text>{r.text_hi}</Text>)}
                      </Collapsible>
                    ) : null}
                    <VerseActions contentId={ch.content_id} label={ch.title_hi} />
                  </View>
                  <ChapterNav prev={prev} next={next} accent={accent.strong} onOpen={open} />
                </View>
              );
            case "toolbar":
              return <ReaderToolbar settings={rs} update={setRs} available={available} tint={tint} />;
            case "unit":
              return (
                <View style={[st.unit, { borderBottomColor: rs.tint === "night" ? tint.line : colors.turmericSoft }]}>
                  <Text style={[st.unitTitle, rs.tint === "night" && { color: tint.link }]} accessibilityRole="header">{item.title}</Text>
                  {item.summary ? <Text style={[st.small, { color: tint.muted }]}>{item.summary}</Text> : null}
                </View>
              );
            case "verse":
              return <VerseCard v={item.verse} index={item.index} chapterId={ch.content_id} summary={review} rs={rs} tint={tint} editing={editing} setEditing={setEditing} />;
            case "block":
              return showsLayer(rs.layer, "tika") ? (
                <View style={[st.block, { backgroundColor: tint.soft }]}>
                  <Collapsible title={`${t("tika")}${item.block.range ? ` (${item.block.range})` : ""}${item.block.title_hi ? ` — ${item.block.title_hi}` : ""}`} color={tint.label}>
                    {item.block.entries.map((e) => <Text key={e.commentary_id} style={ts.hindi} selectable><Text style={{ fontWeight: "700" }}>{e.label_hi}: </Text>{e.text_hi}</Text>)}
                  </Collapsible>
                </View>
              ) : null;
          }
        }}
        ListFooterComponent={
          <View style={{ gap: 10, marginTop: 10 }}>
            {ch.colophon ? <Text style={ts.sanskrit} selectable>{ch.colophon}</Text> : null}
            {ch.study_aids?.map((a) => (
              <Card key={a.aid_id}>
                <Text style={st.h2}>{a.title_hi}</Text>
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
              <Card><Text style={st.h2}>{t("study_prompts")}</Text>{ch.study_prompts.map((p, i) => <P key={i}>{i + 1}. {p.prompt_hi}</P>)}</Card>
            ) : null}
            <ChapterNav prev={prev} next={next} accent={accent.strong} onOpen={open} withTitles />
            {/* Editorial / provenance notes and sources: collapsed by default, students rarely need them. */}
            {hasSources ? (
              <Card>
                <Collapsible title={t("sources_notes")}>
                  {ch.sources.map((src, i) => <P key={i} small muted>{src.name}{src.role ? ` — ${src.role}` : ""}</P>)}
                  {ch.editorial_notes?.map((n, i) => <P key={`n${i}`} small muted>{n}</P>)}
                </Collapsible>
              </Card>
            ) : null}
          </View>
        }
      />
    </>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  reviewRow: { flexDirection: "row", flexWrap: "wrap", gap: 6 },
  verse: { gap: 4, borderRadius: 14, borderWidth: 1, padding: 14 },
  h1: { fontSize: 26, fontWeight: "700" },
  h2: { fontSize: 18, fontWeight: "700", color: colors.forest },
  p: { fontSize: 16, lineHeight: 24 },
  small: { fontSize: 13, lineHeight: 20 },
  layerLabel: { fontSize: 12, fontWeight: "700", letterSpacing: 0.4, marginTop: 8 },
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
}));
