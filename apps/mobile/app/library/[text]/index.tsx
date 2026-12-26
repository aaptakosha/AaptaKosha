import { Stack, useLocalSearchParams } from "expo-router";
import { Text, View } from "react-native";
import { findText, readProgress, textSummary } from "@aaptakosha/core";
import { chapterLinks, content, samhitaStructures } from "@aaptakosha/content";
import { LinkPress, P, Screen, SoonBadge } from "../../../src/components/ui";
import { useApp } from "../../../src/providers";
import { useLibraryStyles as useSt } from "../../../src/components/library-styles";
import { samhitaAccent, useColors } from "../../../src/theme";
import { titleLines } from "../../../src/title-pair";

const has = (id: string) => content.has(id);

/** One Samhita: intro card (lineage, period, structure, importance, commentaries, exam points) + Sthana/Khanda cards. */
export default function TextScreen() {
  const st = useSt();
  const colors = useColors();

  const { text } = useLocalSearchParams<{ text: string }>();
  const { locale, data } = useApp();
  const t = text ? findText(samhitaStructures, text) : undefined;
  if (!t) return <Screen><P>Not found: {text}</P></Screen>;
  const s = textSummary(t, has, chapterLinks);
  const accent = samhitaAccent(colors, t.text_id);
  const L = (b: { en: string; hi: string }) => b[locale];
  const p = readProgress(s.writtenIds, data.progress);
  const intro = content.introNote(t.text_id);
  return (
    <Screen>
      <Stack.Screen options={{ title: locale === "hi" ? t.title.sa : t.title.en, headerTintColor: accent.ink }} />
      <View style={[st.cover, { borderLeftColor: accent.strong }]}>
        <Text style={st.coverSa}>{titleLines(locale, t.title.sa, t.title.en).main}</Text>
        <Text style={st.sub}>{titleLines(locale, t.title.sa, t.title.en, L(t.tagline)).sub}</Text>
        <Text style={st.sub}>
          {locale === "hi" ? `${s.written}/${s.total} अध्याय · पढ़ा ${p.read}%` : `${s.written}/${s.total} chapters · read ${p.read}%`}
        </Text>
        <Text style={st.label}>{locale === "hi" ? "ग्रन्थकार परम्परा" : "Author lineage"}</Text>
        <Text style={st.body}>{t.intro.lineage.map((x) => `${locale === "hi" ? x.sa : x.en} (${L(x.role)})`).join("  →  ")}</Text>
        <Text style={st.label}>{locale === "hi" ? "काल" : "Period"}</Text>
        <Text style={st.body}>{L(t.intro.period)}</Text>
        <Text style={st.label}>{locale === "hi" ? "संरचना" : "Structure"}</Text>
        <Text style={st.body}>{L(t.intro.structure)}</Text>
        <Text style={st.label}>{locale === "hi" ? "महत्त्व" : "Importance"}</Text>
        <Text style={st.body}>{L(t.intro.importance)}</Text>
        {t.intro.commentaries.length > 0 && <Text style={st.label}>{locale === "hi" ? "प्रमुख टीकाएँ" : "Main commentaries"}</Text>}
        {t.intro.commentaries.map((c) => (
          <Text key={c.name.en} style={st.body}>• {locale === "hi" ? c.name.sa : c.name.en} — {L(c.author)}{c.period ? ` (${L(c.period)})` : ""}</Text>
        ))}
        {t.intro.exam_points.length > 0 && <Text style={st.label}>{locale === "hi" ? "परीक्षा-उपयोगी बिन्दु" : "Exam points"}</Text>}
        {t.intro.exam_points.map((e) => <Text key={e.en} style={st.body}>• {L(e)}</Text>)}
        {t.review_status === "ai_drafted" && <Text style={st.draft}>{locale === "hi" ? "AI-ड्राफ़्ट · समीक्षा शेष" : "AI-drafted · review pending"}</Text>}
      </View>
      {intro && (
        <LinkPress href={{ pathname: "/study/[id]", params: { id: intro.content_id } }} style={st.card}>
          <Text style={[st.title, { flex: 1 }]}>📖 {locale === "hi" ? "विस्तृत परिचय" : "Full introduction"}</Text>
          <Text style={st.chev}>›</Text>
        </LinkPress>
      )}
      {s.divisions.map((ds, i) => {
        const soon = !ds.live;
        const row = (
          <View style={[st.card, soon && st.cardSoon]}>
            <View style={[st.num, { backgroundColor: soon ? colors.paperDeep : accent.strong }]}>
              <Text style={[st.numText, soon && { color: colors.muted }]}>{i + 1}</Text>
            </View>
            <View style={{ flex: 1, gap: 2 }}>
              <Text style={st.title}>{titleLines(locale, ds.division.title.sa, ds.division.title.en).main}</Text>
              <Text style={st.sub}>{titleLines(locale, ds.division.title.sa, ds.division.title.en, ds.division.gloss && L(ds.division.gloss)).sub}</Text>
              {soon ? (
                <SoonBadge label={locale === "hi" ? "जल्द आ रहा है" : "Coming soon"} />
              ) : (
                <Text style={st.sub}>
                  {locale === "hi" ? `${ds.written}/${ds.total} अध्याय` : `${ds.written}/${ds.total} ch`}
                  {ds.notes ? (locale === "hi" ? ` · नोट्स ${ds.notes}` : ` · Notes ${ds.notes}`) : ""}
                  {ds.mcq ? ` · MCQ ${ds.mcq}` : ""}
                </Text>
              )}
            </View>
            {!soon && <Text style={st.chev}>›</Text>}
          </View>
        );
        return soon ? (
          <View key={ds.division.id}>{row}</View>
        ) : (
          <LinkPress key={ds.division.id} href={{ pathname: "/library/[text]/[sthana]", params: { text: t.text_id, sthana: ds.division.id } }}>{row}</LinkPress>
        );
      })}
    </Screen>
  );
}
