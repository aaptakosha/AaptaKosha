import { SectionList, StyleSheet, Text, View } from "react-native";
import { content } from "@aaptakosha/content";
import { LinkRow } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors } from "../../src/theme";

const MARK = { full: "●", partial: "◐", outline: "○" } as const;

export default function SamhitaLibrary() {
  const { t, locale } = useApp();
  const sections = content.samhitaLibrary().map((g) => ({ title: g.title[locale], key: g.text_id, data: g.chapters }));
  return (
    <SectionList
      style={{ backgroundColor: colors.paper }}
      contentContainerStyle={{ padding: 16, paddingBottom: 40 }}
      sections={sections}
      keyExtractor={(e) => e.content_id}
      stickySectionHeadersEnabled={false}
      ListHeaderComponent={<Text style={st.legend}>● {t("completeness_full")}  ◐ {t("completeness_partial")}</Text>}
      renderSectionHeader={({ section }) => <Text style={st.section}>{section.title}</Text>}
      renderItem={({ item }) => (
        <View style={st.item}>
          <LinkRow
            href={{ pathname: "/samhita/[id]", params: { id: item.content_id } }}
            title={`${item.chapter_no}. ${item.title_hi ?? item.content_id}`}
            subtitle={item.title_en}
            right={item.completeness ? MARK[item.completeness] : undefined}
          />
        </View>
      )}
    />
  );
}

const st = StyleSheet.create({
  legend: { color: colors.muted, fontSize: 12, marginBottom: 8 },
  section: { fontSize: 18, fontWeight: "700", color: colors.forest, marginTop: 18, marginBottom: 6 },
  item: { backgroundColor: "#fff" },
});
