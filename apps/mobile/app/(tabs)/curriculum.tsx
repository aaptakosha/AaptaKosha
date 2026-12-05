import { useState } from "react";
import { Pressable, SectionList, StyleSheet, Text, View } from "react-native";
import { subjectStats, type Curriculum, type RegistryEntry } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { LinkRow, Loading } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { colors } from "../../src/theme";
import { useAsync } from "../../src/use-content";

const MARK = { full: "●", partial: "◐", outline: "○" } as const;
type Tab = "samhita" | "ncism";

/** Curriculum tab: the Samhita library (bundled, offline) and the NCISM syllabus tree. */
export default function CurriculumTab() {
  const { t } = useApp();
  const [tab, setTab] = useState<Tab>("samhita");
  return (
    <View style={{ flex: 1, backgroundColor: colors.paper }}>
      <View style={st.seg} accessibilityRole="tablist">
        {([["samhita", t("samhita_library")], ["ncism", t("curriculum_title")]] as const).map(([k, label]) => (
          <Pressable key={k} accessibilityRole="tab" accessibilityState={{ selected: tab === k }} onPress={() => setTab(k)} style={[st.segBtn, tab === k && st.segOn]}>
            <Text style={[st.segText, tab === k && { color: "#fff" }]}>{label}</Text>
          </Pressable>
        ))}
      </View>
      {tab === "samhita" ? <SamhitaLibrary /> : <NcismCurriculum />}
    </View>
  );
}

function SamhitaLibrary() {
  const { t, locale, data } = useApp();
  const sections = content.samhitaLibrary().map((g) => ({ title: g.title[locale], key: g.text_id, data: g.chapters }));
  const right = (e: RegistryEntry) => {
    const p = data.progress[e.content_id];
    const mark = e.completeness ? MARK[e.completeness] : "";
    return p ? `${p.percent}% ${mark}` : mark || undefined;
  };
  return (
    <SectionList
      contentContainerStyle={{ padding: 16, paddingBottom: 40 }}
      sections={sections}
      keyExtractor={(e) => e.content_id}
      stickySectionHeadersEnabled={false}
      initialNumToRender={20}
      ListHeaderComponent={<Text style={st.legend}>● {t("completeness_full")}{"\n"}◐ {t("completeness_partial")}</Text>}
      renderSectionHeader={({ section }) => <Text style={st.section}>{section.title}</Text>}
      renderItem={({ item }) => (
        <View style={st.item}>
          <LinkRow
            href={{ pathname: "/samhita/[id]", params: { id: item.content_id } }}
            title={`${item.chapter_no ?? ""}. ${item.title_hi ?? item.content_id}`}
            subtitle={item.title_en}
            right={right(item)}
          />
        </View>
      )}
    />
  );
}

function NcismCurriculum() {
  const { t } = useApp();
  const curricula = useAsync<Curriculum[]>(() => content.getMany("curriculum"), []);
  if (!curricula) return <Loading />;
  const sections = curricula.map((c) => ({
    key: c.content_id,
    title: `${c.title_hi} · ${c.title_en}`,
    sub: `NCISM ${c.version}`,
    data: c.subjects.map((s) => ({ c, s, stats: subjectStats(c, s.subject_id) })),
  }));
  return (
    <SectionList
      contentContainerStyle={{ padding: 16, paddingBottom: 40 }}
      sections={sections}
      keyExtractor={(x) => `${x.c.year}-${x.s.subject_id}`}
      stickySectionHeadersEnabled={false}
      renderSectionHeader={({ section }) => (
        <View>
          <Text style={st.section}>{section.title}</Text>
          <Text style={st.legend}>{section.sub}</Text>
        </View>
      )}
      renderItem={({ item: { c, s, stats } }) => (
        <View style={st.item}>
          <LinkRow
            href={{ pathname: "/curriculum/[year]/[subject]", params: { year: String(c.year), subject: s.subject_id } }}
            title={s.name_hi ?? s.name_en}
            subtitle={`${s.name_en} · ${stats.topics} ${t("topics")}${stats.linked ? ` · ${stats.linked} ${t("linked_content")}` : ""}`}
          />
        </View>
      )}
    />
  );
}

const st = StyleSheet.create({
  seg: { flexDirection: "row", margin: 16, marginBottom: 0, borderRadius: 999, borderWidth: 1, borderColor: colors.forest, overflow: "hidden" },
  segBtn: { flex: 1, paddingVertical: 9, alignItems: "center" },
  segOn: { backgroundColor: colors.forest },
  segText: { fontWeight: "700", color: colors.forest },
  legend: { color: colors.muted, fontSize: 12, marginBottom: 8 },
  section: { fontSize: 18, fontWeight: "700", color: colors.forest, marginTop: 18, marginBottom: 6 },
  item: { backgroundColor: "#fff" },
});
