import { Link, Stack, useLocalSearchParams } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { countLabel, samhitaSthanas, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { P, Screen, SoonBadge } from "../../../src/components/ui";
import { useApp } from "../../../src/providers";
import { colors, samhitaAccent } from "../../../src/theme";

const chapters = content.list("samhita_chapter");

/** One Samhita: its Sthanas as numbered cards. Sthanas without chapters yet show "Coming soon". */
export default function SthanaList() {
  const { text } = useLocalSearchParams<{ text: string }>();
  const { t, locale } = useApp();
  const title = TEXT_TITLES[text ?? ""];
  if (!text || !title) return <Screen><P>Not found: {text}</P></Screen>;
  const accent = samhitaAccent(text);
  const sthanas = samhitaSthanas(text, chapters);
  const intro = content.introNote(text);
  const other = locale === "hi" ? "en" : "hi";
  return (
    <Screen>
      <Stack.Screen options={{ title: title[locale], headerTintColor: accent.ink }} />
      <View style={[st.banner, { backgroundColor: accent.soft, borderColor: accent.strong }]}>
        <Text style={[st.bannerTitle, { color: accent.ink }]}>{title.hi}</Text>
        <Text style={st.bannerSub}>{title.en} · {sthanas.length} {t("sthanas")}</Text>
      </View>
      {intro && (
        <Link href={{ pathname: "/study/[id]", params: { id: intro.content_id } }} asChild>
          <Pressable accessibilityRole="link" style={({ pressed }) => [st.card, { opacity: pressed ? 0.88 : 1 }]}>
            <Text style={[st.title, { flex: 1 }]}>📖 {t("samhita_intro")}</Text>
            <Text style={st.chev}>›</Text>
          </Pressable>
        </Link>
      )}
      {sthanas.map((s, i) => {
        const soon = s.status === "soon";
        return (
          <Link key={s.section_id} href={{ pathname: "/library/[text]/[sthana]", params: { text, sthana: s.section_id } }} asChild>
            <Pressable accessibilityRole="link" style={({ pressed }) => [st.card, soon && st.cardSoon, { opacity: pressed ? 0.88 : 1 }]}>
              <View style={[st.num, { backgroundColor: soon ? colors.paperDeep : accent.strong }]}>
                <Text style={[st.numText, soon && { color: colors.muted }]}>{i + 1}</Text>
              </View>
              <View style={{ flex: 1, gap: 2 }}>
                <Text style={st.title}>{s.title[locale]}</Text>
                <Text style={st.sub}>{s.title[other]}</Text>
                {soon ? <SoonBadge label={t("coming_soon")} /> : <Text style={st.sub}>{`${countLabel(locale, s.chapters.length, "chapters")} · ${t("tap_to_open")}`}</Text>}
              </View>
              <Text style={st.chev}>›</Text>
            </Pressable>
          </Link>
        );
      })}
    </Screen>
  );
}

const st = StyleSheet.create({
  banner: { borderRadius: 16, borderWidth: 1, padding: 16, gap: 2 },
  bannerTitle: { fontSize: 24, fontWeight: "700" },
  bannerSub: { color: colors.muted, fontSize: 14 },
  card: { flexDirection: "row", alignItems: "center", gap: 12, backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 12 },
  cardSoon: { backgroundColor: colors.paper, borderStyle: "dashed" },
  num: { width: 40, height: 40, borderRadius: 12, alignItems: "center", justifyContent: "center" },
  numText: { color: "#fff", fontWeight: "700", fontSize: 17 },
  title: { fontSize: 17, fontWeight: "700", color: colors.ink },
  sub: { fontSize: 13, color: colors.muted },
  chev: { fontSize: 24, color: colors.muted },
});
