import { StyleSheet, Text, View } from "react-native";
import { countLabel, samhitaSthanas, TEXT_ORDER, TEXT_TITLES } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { LinkPress, ProgressBar, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors, SAMHITA_SHORT, samhitaAccent } from "../../src/theme";

const chapters = content.list("samhita_chapter");

/** Samhita tab: every text as its own bordered card (colour tag, title, Devanagari name, counts, progress, chevron) → its Sthanas → chapters → verses. */
export default function SamhitaTab() {
  const { t, locale, data } = useApp();
  return (
    <Screen>
      {TEXT_ORDER.map((textId) => {
        const sthanas = samhitaSthanas(textId, chapters);
        const own = sthanas.flatMap((s) => s.chapters);
        const live = sthanas.filter((s) => s.status === "live").length;
        const done = own.filter((c) => data.progress[c.content_id]?.status === "completed").length;
        const accent = samhitaAccent(textId);
        const title = TEXT_TITLES[textId] ?? { hi: textId, en: textId };
        const meta = `${sthanas.length} ${t("sthanas")} · ${countLabel(locale, own.length, "chapters")}${live < sthanas.length ? ` · ${sthanas.length - live} ${t("coming_soon").toLowerCase()}` : ""}`;
        return (
          <LinkPress
            key={textId}
            href={{ pathname: "/library/[text]", params: { text: textId } }}
            accessibilityLabel={`${title.en}, ${title.hi}. ${meta}`}
            style={[st.card, { borderLeftColor: accent.strong }]}
          >
            <View style={st.body}>
              <View style={[st.tag, { backgroundColor: accent.strong }]}>
                <Text style={st.tagText}>{SAMHITA_SHORT[textId]?.[locale] ?? ""}</Text>
              </View>
              <Text style={[st.title, { color: accent.ink }]}>{locale === "hi" ? title.hi : title.en}</Text>
              <Text style={st.sub}>{locale === "hi" ? title.en : title.hi}</Text>
              <Text style={st.meta}>{meta}</Text>
              {own.length ? (
                <View style={st.progress}>
                  <View style={{ flex: 1 }}><ProgressBar percent={(done / own.length) * 100} /></View>
                  <Text style={st.meta}>{done}/{own.length}</Text>
                </View>
              ) : null}
            </View>
            <Text style={st.chev}>›</Text>
          </LinkPress>
        );
      })}
    </Screen>
  );
}

const st = StyleSheet.create({
  card: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: colors.card,
    borderRadius: 16,
    borderWidth: 1,
    borderColor: colors.line,
    borderLeftWidth: 5,
    paddingVertical: 14,
    paddingLeft: 14,
    paddingRight: 8,
    elevation: 2,
    shadowColor: "#000",
    shadowOpacity: 0.08,
    shadowRadius: 6,
    shadowOffset: { width: 0, height: 2 },
  },
  body: { flex: 1, gap: 4 },
  tag: { alignSelf: "flex-start", borderRadius: 6, paddingHorizontal: 8, paddingVertical: 2, marginBottom: 2 },
  tagText: { color: "#fff", fontWeight: "700", fontSize: 13 },
  title: { fontSize: 19, lineHeight: 26, fontWeight: "700" },
  sub: { fontSize: 15, lineHeight: 24, color: colors.muted },
  meta: { fontSize: 13, lineHeight: 19, color: colors.muted },
  progress: { flexDirection: "row", alignItems: "center", gap: 10, marginTop: 4 },
  chev: { fontSize: 26, color: colors.muted, paddingLeft: 8 },
});
