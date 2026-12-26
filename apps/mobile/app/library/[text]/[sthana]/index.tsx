import { Stack, useLocalSearchParams } from "expo-router";
import { Text, View } from "react-native";
import { chapterState, divisionGroups, divisionSummary, findDivision, findText } from "@aaptakosha/core";
import { chapterLinks, content, samhitaStructures } from "@aaptakosha/content";
import { LinkPress, P, Screen, SoonBadge } from "../../../../src/components/ui";
import { useApp } from "../../../../src/providers";
import { samhitaAccent, useColors } from "../../../../src/theme";
import { useLibraryStyles as useSt } from "../../../../src/components/library-styles";
import { titleLines } from "../../../../src/title-pair";

const has = (id: string) => content.has(id);

/** One Sthana/Khanda: its intro and every chapter (unwritten ones greyed "Coming soon"); a chapter opens its hub. */
export default function SthanaScreen() {
  const st = useSt();
  const colors = useColors();

  const { text, sthana } = useLocalSearchParams<{ text: string; sthana: string }>();
  const { locale, data } = useApp();
  const t = text ? findText(samhitaStructures, text) : undefined;
  const d = sthana ? findDivision(t, sthana) : undefined;
  if (!t || !d) return <Screen><P>Not found</P></Screen>;
  const s = divisionSummary(d, has, chapterLinks);
  const accent = samhitaAccent(colors, t.text_id);
  const L = (b: { en: string; hi: string }) => b[locale];
  return (
    <Screen>
      <Stack.Screen options={{ title: locale === "hi" ? d.title.sa : d.title.en, headerTintColor: accent.ink }} />
      <View style={[st.cover, { borderLeftColor: accent.strong }]}>
        <Text style={[st.label, { marginTop: 0, color: accent.ink }]}>{locale === "hi" ? t.title.sa : t.title.en}</Text>
        <Text style={st.coverSa}>{titleLines(locale, d.title.sa, d.title.en).main}</Text>
        <Text style={st.sub}>{titleLines(locale, d.title.sa, d.title.en, d.gloss && L(d.gloss)).sub} · {locale === "hi" ? `${s.written}/${s.total} अध्याय` : `${s.written}/${s.total} chapters`}</Text>
        {d.intro && <Text style={[st.body, { marginTop: 8 }]}>{L(d.intro)}</Text>}
        {d.intro && t.review_status === "ai_drafted" && <Text style={st.draft}>{locale === "hi" ? "AI-ड्राफ़्ट · समीक्षा शेष" : "AI-drafted · review pending"}</Text>}
      </View>
      {divisionGroups(d).map((g, gi) => (
        <View key={gi} style={{ gap: 8 }}>
          {g.title && <Text style={[st.label, { fontSize: 13 }]}>{g.title.title.sa} · {L(g.title.gloss)} ({g.title.from === g.title.to ? g.title.from : `${g.title.from}–${g.title.to}`})</Text>}
          {g.chapters.map((c) => {
            const cs = chapterState(c, has, chapterLinks);
            const p = data.progress[c.id];
            const extras = [
              !cs.written && cs.live ? (locale === "hi" ? "मूल पाठ जल्द" : "Text soon") : "",
              cs.notes.length ? (locale === "hi" ? "नोट्स" : "Notes") : "",
              cs.links.mcq ? `MCQ ${cs.links.mcq}` : "",
              p ? `${p.status === "completed" ? 100 : p.percent}%` : "",
            ].filter(Boolean).join(" · ");
            const row = (
              <View style={[st.card, !cs.live && st.cardSoon]}>
                <View style={[st.num, { backgroundColor: cs.live ? accent.strong : colors.paperDeep }]}>
                  <Text style={[st.numText, !cs.live && { color: colors.muted }]}>{c.label}</Text>
                </View>
                <View style={{ flex: 1, gap: 2 }}>
                  <Text style={st.title}>{titleLines(locale, c.sa, c.iast).main}</Text>
                  <Text style={st.sub}>{titleLines(locale, c.sa, c.iast).sub}</Text>
                  {cs.live ? (extras ? <Text style={st.sub}>{extras}</Text> : null) : <SoonBadge label={locale === "hi" ? "जल्द आ रहा है" : "Coming soon"} />}
                </View>
                {cs.live && <Text style={st.chev}>›</Text>}
              </View>
            );
            return cs.live ? (
              <LinkPress key={c.slug} href={{ pathname: "/library/[text]/[sthana]/[chapter]", params: { text: t.text_id, sthana: d.id, chapter: c.slug } }}>{row}</LinkPress>
            ) : (
              <View key={c.slug}>{row}</View>
            );
          })}
        </View>
      ))}
    </Screen>
  );
}
