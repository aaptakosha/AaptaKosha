import { Stack, useLocalSearchParams, useRouter } from "expo-router";
import { useState } from "react";
import { Pressable, Text, View } from "react-native";
import { chapterState, findDivision, findText } from "@aaptakosha/core";
import { chapterLinks, content, samhitaStructures } from "@aaptakosha/content";
import { Button, LinkRow, P, Screen } from "../../../../src/components/ui";
import { useApp } from "../../../../src/providers";
import { samhitaAccent, useColors } from "../../../../src/theme";
import { useLibraryStyles as useSt } from "../../../../src/components/library-styles";
import { titleLines } from "../../../../src/title-pair";

const has = (id: string) => content.has(id);
type Tab = "read" | "notes" | "practice";

/** Chapter hub: Read (opens the reader) · Notes (linked study notes) · Practice (MCQ sets and flashcard decks). */
export default function ChapterHubScreen() {
  const st = useSt();
  const colors = useColors();

  const { text, sthana, chapter } = useLocalSearchParams<{ text: string; sthana: string; chapter: string }>();
  const { locale, data } = useApp();
  const [tab, setTab] = useState<Tab>("read");
  const router = useRouter();
  const t = text ? findText(samhitaStructures, text) : undefined;
  const d = sthana ? findDivision(t, sthana) : undefined;
  const c = d?.chapters.find((x) => x.slug === chapter);
  if (!t || !d || !c) return <Screen><P>Not found</P></Screen>;
  const cs = chapterState(c, has, chapterLinks);
  const accent = samhitaAccent(colors, t.text_id);
  const hi = locale === "hi";
  const p = data.progress[c.id];
  const label = { read: hi ? "पढ़ें" : "Read", notes: hi ? "नोट्स" : "Notes", practice: hi ? "अभ्यास" : "Practice" } as const;
  return (
    <Screen>
      <Stack.Screen options={{ title: `${c.label}. ${hi ? c.sa : c.iast}`, headerTintColor: accent.ink }} />
      <View style={[st.cover, { borderLeftColor: accent.strong }]}>
        <Text style={[st.label, { marginTop: 0, color: accent.ink }]}>{hi ? `${t.title.sa} · ${d.title.sa}` : `${t.title.en} · ${d.title.en}`} · {c.label}</Text>
        <Text style={st.coverSa}>{titleLines(locale, c.sa, c.iast).main}</Text>
        <Text style={st.sub}>{titleLines(locale, c.sa, c.iast).sub}{cs.links.verses ? ` · ${cs.links.verses} ${hi ? "श्लोक" : "verses"}` : ""}{p ? ` · ${p.status === "completed" ? 100 : p.percent}%` : ""}</Text>
      </View>
      <View style={{ flexDirection: "row", gap: 6, borderBottomWidth: 2, borderBottomColor: colors.line }} accessibilityRole="tablist">
        {(["read", "notes", "practice"] as const).map((k) => (
          <Pressable
            key={k}
            accessibilityRole="tab"
            accessibilityState={{ selected: tab === k }}
            onPress={() => setTab(k)}
            style={{ paddingVertical: 10, paddingHorizontal: 14, marginBottom: -2, borderBottomWidth: 3, borderBottomColor: tab === k ? colors.forest : "transparent" }}
          >
            <Text style={{ fontWeight: "700", color: tab === k ? colors.forest : colors.muted }}>{label[k]}</Text>
          </Pressable>
        ))}
      </View>
      {tab === "read" &&
        (cs.written ? (
          <Button
            title={p && p.status !== "completed" ? (hi ? "पढ़ना जारी रखें" : "Continue reading") : hi ? "पढ़ना शुरू करें" : "Start reading"}
            onPress={() => router.push({ pathname: "/samhita/[id]", params: { id: c.id } })}
          />
        ) : (
          <P muted>{hi ? "इस अध्याय का मूल संस्कृत पाठ जल्द ही पुस्तकालय में आएगा।" : "The Sanskrit text of this chapter is coming soon to the library."}</P>
        ))}
      {tab === "notes" &&
        (cs.notes.length ? (
          <View style={{ gap: 8 }}>
            {cs.notes.map((id) => (
              <LinkRow key={id} href={{ pathname: "/study/[id]", params: { id } }} title={content.entry(id)?.title_hi ?? content.entry(id)?.title ?? id} />
            ))}
          </View>
        ) : (
          <P muted>{hi ? "इस अध्याय के नोट्स जल्द आ रहे हैं।" : "Notes for this chapter are coming soon."}</P>
        ))}
      {tab === "practice" &&
        (cs.links.sets?.length || cs.links.decks?.length ? (
          <View style={{ gap: 8 }}>
            {cs.links.mcq ? <P muted small>{hi ? `इस अध्याय से ${cs.links.mcq} MCQ` : `${cs.links.mcq} MCQs from this chapter`}</P> : null}
            {(cs.links.sets ?? []).map((id) => (
              <LinkRow key={id} href={{ pathname: "/practice/[id]", params: { id } }} title={content.entry(id)?.title_hi ?? id} right={content.entry(id)?.question_count ? `${content.entry(id)!.question_count} Q` : undefined} />
            ))}
            {(cs.links.decks ?? []).map((id) => (
              <LinkRow key={id} href={{ pathname: "/flashcards", params: { deck: id } }} title={`🃏 ${content.entry(id)?.title_hi ?? content.entry(id)?.title ?? id}`} />
            ))}
          </View>
        ) : (
          <P muted>{hi ? "इस अध्याय के MCQ और फ़्लैशकार्ड जल्द आ रहे हैं।" : "MCQs and flashcards for this chapter are coming soon."}</P>
        ))}
    </Screen>
  );
}
