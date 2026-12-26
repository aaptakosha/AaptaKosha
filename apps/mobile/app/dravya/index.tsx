import { router } from "expo-router";
import { useMemo, useState } from "react";
import { FlatList, Image, Pressable, ScrollView, StyleSheet, Text, TextInput, View } from "react-native";
import {
  cardChips,
  COMPARE_MAX,
  DRAVYA_FACETS,
  dravyaFacets,
  facetOptions,
  matchesFilter,
  searchText,
  type DravyaFacet,
  type DravyaFilter,
  type DravyaSet,
  type MessageKey,
} from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Loading, Notice, P } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { SITE_URL } from "../../src/site";
import { useColors, themed } from "../../src/theme";
import { useAsync } from "../../src/use-content";

const FACET_LABEL: Record<DravyaFacet, MessageKey> = {
  rasa: "rasa",
  guna: "guna",
  virya: "virya",
  vipaka: "vipaka",
  dosha: "dravya_dosha",
  gana: "gana",
  part: "dravya_part",
  syllabus: "dravya_syllabus",
};

/**
 * Dravya: photo cards (2 per row) → dossier. Search, one-value-per-facet filters, and a selection
 * bar to compare up to three or revise the selected dravya as flashcards. Photos load from the website.
 */
export default function DravyaScreen() {  const colors = useColors();
  const st = useSt();

  const { t, locale } = useApp();
  const sets = useAsync<DravyaSet[]>(() => content.getMany("dravya_set"), []);
  const set = sets?.[0];
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<DravyaFilter>({});
  const [showFilters, setShowFilters] = useState(false);
  const [picked, setPicked] = useState<string[]>([]);

  const prepared = useMemo(() => (set ? set.items.map((d) => ({ d, facets: dravyaFacets(d), text: searchText(d) })) : []), [set]);
  const options = useMemo(() => (set ? facetOptions(set.items) : undefined), [set]);
  const q = query.trim().toLowerCase();
  const shown = useMemo(() => prepared.filter((x) => matchesFilter(x.facets, filter) && (!q || x.text.includes(q))), [prepared, filter, q]);

  if (!sets) return <Loading />;
  if (!set || !options) return <P>—</P>;
  const toggle = (id: string) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : [...p, id]));
  const active = Object.values(filter).filter(Boolean).length;
  const deck = `deck.${set.content_id}`;

  return (
    <View style={st.screen}>
      <FlatList
        data={shown}
        keyExtractor={(x) => x.d.dravya_id}
        numColumns={2}
        columnWrapperStyle={{ gap: 10 }}
        contentContainerStyle={{ padding: 12, gap: 10, paddingBottom: picked.length ? 110 : 24 }}
        keyboardShouldPersistTaps="handled"
        initialNumToRender={8}
        ListHeaderComponent={
          <View style={{ gap: 10, marginBottom: 4 }}>
            <P muted small>{t("dravya_intro")}</P>
            <TextInput value={query} onChangeText={setQuery} placeholder={t("dravya_search")} placeholderTextColor={colors.muted} style={st.search} accessibilityLabel={t("dravya_search")} />
            <Pressable accessibilityRole="button" onPress={() => setShowFilters((v) => !v)} style={st.filterToggle}>
              <Text style={st.filterToggleText}>{t("dravya_filters")}{active ? ` (${active})` : ""} {showFilters ? "▴" : "▾"}</Text>
            </Pressable>
            {showFilters
              ? DRAVYA_FACETS.map((f) =>
                  options[f].length ? (
                    <View key={f} style={{ gap: 4 }}>
                      <Text style={st.facetLabel}>{t(FACET_LABEL[f])}</Text>
                      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 6 }}>
                        {[{ value: "", count: set.items.length }, ...options[f]].map((o) => {
                          const on = (filter[f] ?? "") === o.value;
                          return (
                            <Pressable key={o.value || "any"} accessibilityRole="button" accessibilityState={{ selected: on }} onPress={() => setFilter((cur) => ({ ...cur, [f]: o.value || undefined }))} style={[st.fchip, on && st.fchipOn]}>
                              <Text style={[st.fchipText, on && { color: colors.forest, fontWeight: "700" }]}>{o.value || t("dravya_filter_any")}{o.value ? ` (${o.count})` : ""}</Text>
                            </Pressable>
                          );
                        })}
                      </ScrollView>
                    </View>
                  ) : null,
                )
              : null}
            <P muted small>{shown.length} / {set.items.length} {t("dravya_shown")}</P>
            {set.review_status === "needs_expert_review" ? <Notice><P small>{t("starter_note")}</P></Notice> : null}
          </View>
        }
        ListEmptyComponent={<P muted>{t("dravya_none")}</P>}
        renderItem={({ item: { d } }) => {
          const on = picked.includes(d.dravya_id);
          const thumb = d.images?.[0]?.thumb;
          return (
            <View style={[st.card, on && st.cardOn]}>
              <Pressable accessibilityRole="link" accessibilityLabel={`${d.name_sa}, ${d.name_en}`} onPress={() => router.push({ pathname: "/dravya/[id]", params: { id: d.dravya_id } })}>
                {thumb ? (
                  <Image source={{ uri: `${SITE_URL}${thumb}` }} style={st.photo} resizeMode="cover" accessibilityIgnoresInvertColors />
                ) : (
                  <View style={[st.photo, st.photoSoon]}><Text style={st.soonText}>{t("dravya_no_photo")}</Text></View>
                )}
                {d.ncism_order != null ? <Text style={st.no}>{d.ncism_order}</Text> : null}
                <View style={st.body}>
                  <Text style={st.sa}>{locale === "hi" ? d.name_sa : d.name_iast ?? d.name_en}</Text>
                  <Text style={st.en} numberOfLines={2}>{locale === "hi" ? d.name_en : `${d.name_sa} · ${d.name_en}`} · <Text style={{ fontStyle: "italic" }}>{d.botanical_name}</Text></Text>
                  <View style={st.chips}>
                    {cardChips(d, t("coming_soon")).map((c, i) => (
                      <Text key={i} style={[st.chip, c.soon && st.chipSoon]}>{c.label}</Text>
                    ))}
                  </View>
                </View>
              </Pressable>
              <Pressable accessibilityRole="checkbox" accessibilityState={{ checked: on }} onPress={() => toggle(d.dravya_id)} style={st.pick}>
                <Text style={[st.pickBox, on && st.pickBoxOn]}>{on ? "✓" : ""}</Text>
                <Text style={st.pickText}>{t("dravya_select")}</Text>
              </Pressable>
            </View>
          );
        }}
      />
      {picked.length ? (
        <View style={st.tray}>
          <Text style={st.trayText} numberOfLines={1}>{picked.length} {t("dravya_selected")}</Text>
          <View style={{ flexDirection: "row", gap: 8, alignItems: "center" }}>
            {picked.length >= 2 && picked.length <= COMPARE_MAX ? (
              <Pressable accessibilityRole="button" style={st.ghost} onPress={() => router.push({ pathname: "/dravya/compare", params: { ids: picked.join(",") } })}>
                <Text style={st.ghostText}>{t("dravya_compare")}</Text>
              </Pressable>
            ) : null}
            <Pressable accessibilityRole="button" style={st.primary} onPress={() => router.push({ pathname: "/flashcards", params: { deck, dravya: picked.join(",") } })}>
              <Text style={st.primaryText}>🃏 {t("dravya_revise")}</Text>
            </Pressable>
            <Pressable accessibilityRole="button" onPress={() => setPicked([])}><Text style={st.clear}>✕</Text></Pressable>
          </View>
        </View>
      ) : null}
    </View>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.paper },
  search: { backgroundColor: colors.fieldBg, borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 14, paddingVertical: 10, fontSize: 15, color: colors.ink },
  filterToggle: { alignSelf: "flex-start", paddingVertical: 4 },
  filterToggleText: { color: colors.forest, fontWeight: "700" },
  facetLabel: { fontSize: 12, fontWeight: "700", color: colors.turmericText },
  fchip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 11, paddingVertical: 5, backgroundColor: colors.fieldBg },
  fchipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  fchipText: { color: colors.muted, fontSize: 13 },
  card: { flex: 1, maxWidth: "50%", backgroundColor: colors.card, borderWidth: 1, borderColor: colors.line, borderRadius: 14, overflow: "hidden" },
  cardOn: { borderColor: colors.forest, borderWidth: 2 },
  photo: { width: "100%", aspectRatio: 4 / 3, backgroundColor: colors.paperDeep },
  photoSoon: { alignItems: "center", justifyContent: "center" },
  soonText: { color: colors.muted, fontSize: 12 },
  no: { position: "absolute", top: 6, left: 6, minWidth: 24, textAlign: "center", paddingHorizontal: 5, paddingVertical: 2, borderRadius: 999, overflow: "hidden", backgroundColor: colors.chipOnPhoto, color: colors.forest, fontWeight: "700", fontSize: 12 },
  body: { padding: 10, gap: 3 },
  sa: { fontSize: 20, fontWeight: "700", color: colors.forest },
  en: { fontSize: 12, color: colors.muted },
  chips: { flexDirection: "row", flexWrap: "wrap", gap: 4, marginTop: 4 },
  chip: { fontSize: 11.5, color: colors.turmericText, backgroundColor: colors.turmericSoft, paddingHorizontal: 7, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  chipSoon: { color: colors.muted, backgroundColor: colors.paperDeep },
  pick: { flexDirection: "row", alignItems: "center", gap: 6, paddingHorizontal: 10, paddingBottom: 10, minHeight: 36 },
  pickBox: { width: 20, height: 20, borderRadius: 5, borderWidth: 1.5, borderColor: colors.muted, textAlign: "center", color: colors.onForest, fontWeight: "700", fontSize: 13, overflow: "hidden" },
  pickBoxOn: { backgroundColor: colors.forest, borderColor: colors.forest },
  pickText: { fontSize: 12.5, color: colors.muted },
  tray: { position: "absolute", left: 10, right: 10, bottom: 14, backgroundColor: colors.card, borderWidth: 1, borderColor: colors.forest, borderRadius: 16, padding: 12, gap: 8, elevation: 6 },
  trayText: { color: colors.ink, fontWeight: "600" },
  ghost: { borderWidth: 1, borderColor: colors.forest, borderRadius: 999, paddingHorizontal: 14, paddingVertical: 9 },
  ghostText: { color: colors.forest, fontWeight: "700" },
  primary: { backgroundColor: colors.forest, borderRadius: 999, paddingHorizontal: 14, paddingVertical: 9, flexShrink: 1 },
  primaryText: { color: colors.onForest, fontWeight: "700" },
  clear: { color: colors.muted, fontSize: 18, paddingHorizontal: 6 },
}));
