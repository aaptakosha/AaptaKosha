import { router, Stack, useLocalSearchParams } from "expo-router";
import { useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { BAMS_YEARS, chapterResources, subjectPapers } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { ChapterChips } from "../../../../src/components/chapter-chips";
import { LinkRow, Loading, P, Screen, SoonBadge } from "../../../../src/components/ui";
import { findSubjectIn, useCurricula } from "../../../../src/bams";
import { useApp } from "../../../../src/providers";
import { colors } from "../../../../src/theme";

const entry = (id: string) => content.entry(id);

/** One subject: Paper 1 / Paper 2 switcher, then chapter-wise list with Notes / Quiz / SAQ-LAQ / Video chips. */
export default function SubjectScreen() {
  const { year, subject } = useLocalSearchParams<{ year: string; subject: string }>();
  const { t, locale } = useApp();
  const curricula = useCurricula();
  const [paperIdx, setPaperIdx] = useState(0);
  if (!curricula) return <Loading />;
  const found = findSubjectIn(curricula, year, subject);
  if (!found) return <Screen><P>Not found</P></Screen>;
  const s = found.subject;
  const papers = subjectPapers(s);
  const paper = papers[Math.min(paperIdx, papers.length - 1)]!;
  const y = BAMS_YEARS.find((x) => String(x.year) === year);
  const name = locale === "hi" ? s.name_hi ?? s.name_en : s.name_en;
  return (
    <Screen>
      <Stack.Screen options={{ title: name }} />
      <Text style={st.h1}>{name}</Text>
      <P muted>{locale === "hi" ? s.name_en : s.name_hi ?? ""} · {s.subject_id}{y ? ` · ${y.short[locale]}` : ""}</P>

      {papers.length > 1 ? (
        <View style={st.seg} accessibilityRole="tablist">
          {papers.map((p, i) => (
            <Pressable key={p.node.node_id} accessibilityRole="tab" accessibilityState={{ selected: i === paperIdx }} onPress={() => setPaperIdx(i)} style={[st.segBtn, i === paperIdx && st.segOn]}>
              <Text style={[st.segText, i === paperIdx && { color: "#fff" }]}>{p.label[locale]}</Text>
              <Text style={[st.segSub, i === paperIdx && { color: "#fff" }]}>{p.chapters.length} {t("paper_chapters")}</Text>
            </Pressable>
          ))}
        </View>
      ) : null}
      {paper.node.name && !/^paper\s/i.test(paper.node.name) ? <P muted small>{paper.label[locale]}: {paper.node.name}</P> : null}

      {paper.chapters.length === 0 ? (
        <View style={st.card}>
          <Text style={st.title}>{paper.label[locale]}</Text>
          <SoonBadge label={t("coming_soon")} />
          <P muted small>{t("coming_soon_note")}</P>
        </View>
      ) : (
        paper.chapters.map((n, i) => {
          const res = chapterResources(n, entry);
          const open = () => router.push({ pathname: "/bams/[year]/[subject]/[node]", params: { year: year!, subject: subject!, node: n.node_id } });
          return (
            <View key={n.node_id} style={st.card}>
              <Pressable onPress={open} accessibilityRole="link" style={st.rowHead}>
                <Text style={st.num}>{i + 1}</Text>
                <View style={{ flex: 1 }}>
                  <Text style={st.title}>{n.name}</Text>
                  <Text style={st.meta}>{[n.code !== String(i + 1) ? n.code : "", n.term ? `${t("term")} ${n.term}` : "", n.marks ? `${n.marks} marks` : ""].filter(Boolean).join(" · ")}</Text>
                </View>
                <Text style={st.chev}>›</Text>
              </Pressable>
              <ChapterChips res={res} openChapter={open} />
            </View>
          );
        })
      )}

      <View style={st.list}>
        <LinkRow href={{ pathname: "/coming-soon", params: { title: t("subject_pyq") } }} title={t("subject_pyq")} right={t("coming_soon")} />
      </View>
    </Screen>
  );
}

const st = StyleSheet.create({
  h1: { fontSize: 24, fontWeight: "700", color: colors.ink },
  seg: { flexDirection: "row", borderRadius: 14, borderWidth: 1, borderColor: colors.nila, overflow: "hidden" },
  segBtn: { flex: 1, paddingVertical: 8, alignItems: "center" },
  segOn: { backgroundColor: colors.nila },
  segText: { fontWeight: "700", color: colors.nila },
  segSub: { fontSize: 11, color: colors.muted },
  card: { backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, padding: 12, gap: 10 },
  rowHead: { flexDirection: "row", alignItems: "center", gap: 10 },
  num: { width: 30, height: 30, borderRadius: 10, backgroundColor: colors.nilaSoft, color: colors.nila, textAlign: "center", textAlignVertical: "center", lineHeight: 30, fontWeight: "700", overflow: "hidden" },
  title: { fontSize: 16, fontWeight: "700", color: colors.ink },
  meta: { fontSize: 12, color: colors.muted },
  chev: { fontSize: 22, color: colors.muted },
  list: { backgroundColor: colors.card, borderRadius: 14, borderWidth: 1, borderColor: colors.line, overflow: "hidden" },
});
