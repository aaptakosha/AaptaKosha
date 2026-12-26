/**
 * Search, same index and ranking as the website's /search (@aaptakosha/core search).
 * The index parts are small JSON files the website builds (/search-index/<part>); they are fetched
 * only when this screen opens, and the query never leaves the phone. Offline, chapters and study
 * notes are still searchable from the index bundled with the app.
 */
import { Stack, router, useLocalSearchParams } from "expo-router";
import { useEffect, useMemo, useState } from "react";
import { FlatList, Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { rankSearch, SEARCH_MAX_RESULTS, searchDocs, type MessageKey, type SearchDoc, type SearchResultType, type SiteSearchItem } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { EntityCard } from "../src/components/entity-card";
import { P } from "../src/components/ui";
import { titleOf } from "../src/links";
import { useApp } from "../src/providers";
import { SITE_URL } from "../src/site";
import { subjectColour, subjectMonogram } from "../src/subject-visuals";
import { colors } from "../src/theme";
import { useTheme } from "../src/theme-mode";
import { appHref } from "../src/web-routes";

const TYPE_KEYS: Record<SearchResultType, MessageKey> = {
  chapter: "search_type_chapter",
  verse: "search_type_verse",
  subject: "search_type_subject",
  topic: "search_type_topic",
  dravya: "search_type_dravya",
  note: "search_type_note",
  assessment: "search_type_assessment",
};
const NOTE_KINDS = new Set(["study_note", "study_module", "curriculum_chapter"]);

/** Chapters and notes from the bundled registry: what search can still find offline. */
function localDocs(): SearchDoc[] {
  const items: SiteSearchItem[] = [];
  for (const g of content.samhitaLibrary())
    for (const e of g.chapters) items.push(["chapter", e.title_hi ?? titleOf(e), [g.title.hi, e.chapter_no, e.title_en].filter(Boolean).join(" · "), `/samhita/${e.content_id}`]);
  for (const e of content.registry.entries) {
    if (!NOTE_KINDS.has(e.kind)) continue;
    const title = titleOf(e);
    items.push(["note", title, [e.title_en, e.title].filter((x) => x && x !== title).join(" · "), `/study/${e.content_id}`]);
  }
  return searchDocs({ items });
}

export default function SearchScreen() {
  const params = useLocalSearchParams<{ q?: string }>();
  const { t, locale } = useApp();
  const { mode } = useTheme();
  const [query, setQuery] = useState(params.q ?? "");
  const [remote, setRemote] = useState<SearchDoc[]>([]);
  const [siteLoaded, setSiteLoaded] = useState(false);
  const [pending, setPending] = useState(0);
  const [offline, setOffline] = useState(false);
  const local = useMemo(localDocs, []);

  useEffect(() => {
    let alive = true;
    const parts = ["site", ...content.samhitaLibrary().map((g) => `verses-${g.text_id}`)];
    setPending(parts.length);
    for (const p of parts) {
      fetch(`${SITE_URL}/search-index/${p}`)
        .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
        .then((data: Parameters<typeof searchDocs>[0]) => {
          if (!alive) return;
          setRemote((d) => [...d, ...searchDocs(data)]);
          if (p === "site") setSiteLoaded(true);
        })
        .catch(() => alive && setOffline(true))
        .finally(() => alive && setPending((n) => n - 1));
    }
    return () => {
      alive = false;
    };
  }, []);

  // The website's "site" part already has every chapter and note (plus subjects, topics, dravya); use the bundled list only until it arrives.
  const docs = useMemo(() => (siteLoaded ? remote : [...local, ...remote]), [siteLoaded, local, remote]);
  const results = useMemo(() => rankSearch(docs, query), [docs, query]);

  return (
    <View style={st.screen}>
      <Stack.Screen options={{ title: t("search_title") }} />
      <TextInput
        value={query}
        onChangeText={setQuery}
        placeholder={t("search_placeholder")}
        placeholderTextColor={colors.muted}
        accessibilityLabel={t("search")}
        autoFocus
        returnKeyType="search"
        style={st.input}
        clearButtonMode="while-editing"
      />
      {pending > 0 ? <P small muted>{t("search_loading")}</P> : null}
      {offline && pending === 0 ? <P small muted>{t("search_offline")}</P> : null}
      {!query.trim() ? (
        <P muted>{t("search_hint")}</P>
      ) : (
        <FlatList
          data={results.slice(0, SEARCH_MAX_RESULTS)}
          keyExtractor={(d, i) => `${i}:${d.type}:${d.href}`}
          keyboardShouldPersistTaps="handled"
          contentContainerStyle={{ gap: 8, paddingBottom: 40 }}
          ListHeaderComponent={<P small muted>{`${results.length} ${t("search_results")}${results.length > SEARCH_MAX_RESULTS ? ` (${SEARCH_MAX_RESULTS})` : ""}`}</P>}
          ListEmptyComponent={pending === 0 ? <P muted>{t("search_no_results")}</P> : undefined}
          renderItem={({ item: d }) => {
            const href = appHref(d.href);
            if (d.type === "subject") {
              const subjectId = d.href.split("/").filter(Boolean).pop() ?? "";
              const look = subjectColour(subjectId, mode);
              return (
                <EntityCard
                  href={href ?? undefined}
                  monogram={subjectMonogram(subjectId, locale)}
                  accent={look.tile}
                  accentInk={look.ink}
                  title={d.title}
                  subtitle={d.sub}
                  soon={false}
                  soonLabel={t("coming_soon")}
                />
              );
            }
            return (
              <Pressable disabled={!href} onPress={() => href && router.push(href)} accessibilityRole="link" style={({ pressed }) => [st.result, pressed && { opacity: 0.8 }]}>
                <Text style={st.pill}>{t(TYPE_KEYS[d.type])}</Text>
                <Text style={st.title}>{d.title}</Text>
                {d.sub ? <Text style={d.type === "verse" ? st.sanskrit : st.sub} numberOfLines={3}>{d.sub}</Text> : null}
                {d.text ? <Text style={st.sub} numberOfLines={3}>{d.text}</Text> : null}
              </Pressable>
            );
          }}
        />
      )}
    </View>
  );
}

const st = StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.paper, padding: 16, gap: 10 },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 12, paddingHorizontal: 14, paddingVertical: 11, fontSize: 16, backgroundColor: "#fff", color: colors.ink },
  result: { backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 12, gap: 4 },
  pill: { alignSelf: "flex-start", fontSize: 11, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, backgroundColor: colors.forestSoft, color: colors.forest, overflow: "hidden" },
  title: { fontSize: 16, fontWeight: "700", color: colors.ink },
  sub: { fontSize: 13, lineHeight: 19, color: colors.muted },
  sanskrit: { fontSize: 15, lineHeight: 24, color: colors.sanskrit },
});
