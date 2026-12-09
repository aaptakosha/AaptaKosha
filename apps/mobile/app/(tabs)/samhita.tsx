import { Link } from "expo-router";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { countLabel, samhitaSthanas, TEXT_ORDER, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { ProgressBar, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors, SAMHITA_SHORT, samhitaAccent } from "../../src/theme";

const chapters = content.list("samhita_chapter");

/** Samhita tab: every text as a coloured spine card → its Sthanas → chapters → verses. */
export default function SamhitaTab() {
  const { t, locale, data } = useApp();
  const other = locale === "hi" ? "en" : "hi";
  return (
    <Screen>
      {TEXT_ORDER.map((textId) => {
        const sthanas = samhitaSthanas(textId, chapters);
        const own = sthanas.flatMap((s) => s.chapters);
        const live = sthanas.filter((s) => s.status === "live").length;
        const done = own.filter((c) => data.progress[c.content_id]?.status === "completed").length;
        const accent = samhitaAccent(textId);
        const title = TEXT_TITLES[textId] ?? { hi: textId, en: textId };
        return (
          <Link key={textId} href={{ pathname: "/library/[text]", params: { text: textId } }} asChild>
            <Pressable accessibilityRole="link" style={({ pressed }) => [st.card, { opacity: pressed ? 0.9 : 1 }]}>
              <View style={[st.spine, { backgroundColor: accent.strong }]}>
                <Text style={st.spineText}>{SAMHITA_SHORT[textId]?.[locale] ?? ""}</Text>
              </View>
              <View style={st.body}>
                <Text style={[st.title, { color: accent.ink }]}>{title[locale]}</Text>
                <Text style={st.sub}>{title[other]}</Text>
                <Text style={st.meta}>
                  {`${sthanas.length} ${t("sthanas")} · ${countLabel(locale, own.length, "chapters")}`}
                  {live < sthanas.length ? ` · ${sthanas.length - live} ${t("coming_soon").toLowerCase()}` : ""}
                </Text>
                {own.length ? <ProgressBar percent={(done / own.length) * 100} /> : null}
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
  card: { flexDirection: "row", alignItems: "stretch", backgroundColor: colors.card, borderRadius: 16, borderWidth: 1, borderColor: colors.line, overflow: "hidden" },
  spine: { width: 54, alignItems: "center", justifyContent: "center" },
  spineText: { color: "#fff", fontWeight: "700", fontSize: 15 },
  body: { flex: 1, padding: 14, gap: 4 },
  title: { fontSize: 19, fontWeight: "700" },
  sub: { fontSize: 14, color: colors.muted },
  meta: { fontSize: 13, color: colors.muted },
  chev: { alignSelf: "center", fontSize: 24, color: colors.muted, paddingRight: 12 },
});
