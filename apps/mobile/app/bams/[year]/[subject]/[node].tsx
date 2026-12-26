import { Stack, useLocalSearchParams } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { chapterResources, findNode, type CurriculumNode } from "@aaptakosha/core";
import { content, noteExams } from "@aaptakosha/content";
import { ChapterChips } from "../../../../src/components/chapter-chips";
import { Card, H2, LinkRow, Loading, P, Pill, Screen, SoonBadge } from "../../../../src/components/ui";
import { findSubjectIn, useCurricula } from "../../../../src/bams";
import { hrefForId, titleOf } from "../../../../src/links";
import { useApp } from "../../../../src/providers";
import { themed } from "../../../../src/theme";

const entry = (id: string) => content.entry(id);

function Topics({ nodes, depth = 0 }: { nodes: CurriculumNode[]; depth?: number }) {  const st = useSt();

  return (
    <>
      {nodes.map((n) => (
        <View key={n.node_id} style={{ marginLeft: depth * 12, gap: 2 }}>
          <Text style={st.topic}>• {n.code ? `${n.code} ` : ""}{n.name}</Text>
          {n.children?.length ? <Topics nodes={n.children} depth={depth + 1} /> : null}
        </View>
      ))}
    </>
  );
}

function Links({ ids }: { ids: string[] }) {
  return (
    <>
      {ids.map((id) => {
        const href = hrefForId(id);
        const title = titleOf(entry(id));
        const en = entry(id)?.title_en;
        return href ? <LinkRow key={id} href={href} title={title} subtitle={en && en !== title ? en : undefined} /> : null;
      })}
    </>
  );
}

/** One syllabus chapter: everything linked to it (notes, Samhita reading, quizzes), its topics, and what is still coming. */
export default function ChapterScreen() {  const st = useSt();

  const { year, subject, node } = useLocalSearchParams<{ year: string; subject: string; node: string }>();
  const { t, locale } = useApp();
  const hi = locale === "hi";
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  const found = findSubjectIn(curricula, year, subject);
  const n = found && node ? findNode(found.subject.nodes, node) : undefined;
  if (!found || !n) return <Screen><P>Not found</P></Screen>;
  const res = chapterResources(n, entry, noteExams);
  const mcqCount = res.noteMcqs.reduce((a, id) => a + (noteExams[id]?.mcq ?? 0), 0);
  return (
    <Screen>
      <Stack.Screen options={{ title: n.name }} />
      <Text style={st.h1}>{n.name}</Text>
      <P muted>{found.subject.name_en} · {n.code}</P>
      {n.term || n.marks ? (
        <View style={{ flexDirection: "row", gap: 6 }}>
          {n.term ? <Pill text={`${t("term")} ${n.term}`} /> : null}
          {n.marks ? <Pill text={`${n.marks} marks`} /> : null}
        </View>
      ) : null}
      <ChapterChips res={res} openChapter={() => undefined} />

      {res.notes.length ? <Card><H2>{t("study_notes")}</H2><Links ids={res.notes} /></Card> : null}
      {res.supportingNotes?.length ? <Card><H2>{hi ? "सहायक पाठ" : "Supporting reading"}</H2><Links ids={res.supportingNotes} /></Card> : null}
      {res.samhita.length ? <Card><H2>{t("samhita_reading")}</H2><Links ids={res.samhita} /></Card> : null}
      {res.quizzes.length ? <Card><H2>{t("chapter_tests")}</H2><Links ids={res.quizzes} /></Card> : null}
      {res.dravya.length ? <Card><H2>{hi ? "द्रव्य" : "Dravya"}</H2><Links ids={res.dravya} /></Card> : null}
      {res.written.length || res.noteMcqs.length ? (
        <Card>
          <H2>{hi ? "परीक्षा अभ्यास" : "Exam practice"}</H2>
          {res.written.length ? <LinkRow href={{ pathname: "/note-exam", params: { ids: res.written.join(","), part: "written" } }} title={hi ? "लघु/दीर्घ प्रश्न · मौखिक" : "SAQ / LAQ · Viva"} subtitle={hi ? "परीक्षा अभ्यास" : "Exam practice"} /> : null}
          {res.noteMcqs.length ? <LinkRow href={{ pathname: "/note-exam", params: { ids: res.noteMcqs.join(","), part: "mcq" } }} title={hi ? "MCQ अभ्यास" : "MCQ practice"} subtitle={mcqCount ? (hi ? `${mcqCount} प्रश्न` : `${mcqCount} questions`) : undefined} /> : null}
        </Card>
      ) : null}
      {!res.notes.length && !res.supportingNotes?.length && !res.samhita.length && !res.quizzes.length && !res.dravya.length ? (
        <Card>
          <H2>{t("study_notes")}</H2>
          <SoonBadge label={t("coming_soon")} />
          <P muted small>{t("coming_soon_note")}</P>
        </Card>
      ) : null}

      {n.children?.length ? (
        <Card>
          <H2>{t("chapter_topics")}</H2>
          <Topics nodes={n.children} />
        </Card>
      ) : null}
      <P muted small>NCISM {found.curriculum.version}{n.source_locator ? ` · ${n.source_locator}` : ""}</P>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  h1: { fontSize: 23, fontWeight: "700", color: colors.ink },
  topic: { fontSize: 15, lineHeight: 22, color: colors.ink },
}));
