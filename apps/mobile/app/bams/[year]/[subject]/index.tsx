import { Stack, useLocalSearchParams } from "expo-router";
import { View } from "react-native";
import { BAMS_YEARS, subjectSummary } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { GroupTitle, LevelCard, LevelCover } from "../../../../src/components/level-card";
import { Button, Card, LinkRow, Loading, P, Screen } from "../../../../src/components/ui";
import { titleOf } from "../../../../src/links";
import { notesBySubject } from "../../../../src/notes-data";
import { findSubjectIn, useCurricula } from "../../../../src/bams";
import { useApp } from "../../../../src/providers";
import { colors } from "../../../../src/theme";
import { router } from "expo-router";

const entry = (id: string) => content.entry(id);

/** One subject: cover, its study notes (notes live inside the subject), then each paper's units as cards; a unit with content opens its topic hub. */
const NOTES_PREVIEW = 6;
export default function SubjectScreen() {
  const { year, subject } = useLocalSearchParams<{ year: string; subject: string }>();
  const { t, locale } = useApp();
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  const found = findSubjectIn(curricula, year, subject);
  if (!found) return <Screen><P>Not found</P></Screen>;
  const s = subjectSummary(found.subject, entry);
  const y = BAMS_YEARS.find((x) => String(x.year) === year);
  const name = locale === "hi" ? s.subject.name_hi ?? s.subject.name_en : s.subject.name_en;
  const other = locale === "hi" ? (s.subject.name_hi ? s.subject.name_en : undefined) : s.subject.name_hi;
  const notes = notesBySubject.find((g) => g.subject === s.subject.subject_id)?.items ?? [];
  const cover = [locale === "hi" ? `${s.papers.length} प्रश्नपत्र` : `${s.papers.length} papers`, locale === "hi" ? `${s.liveUnits}/${s.units} इकाइयाँ` : `${s.liveUnits}/${s.units} units`];
  if (s.mcq) cover.push(`MCQ ${s.mcq}`);
  return (
    <Screen>
      <Stack.Screen options={{ title: name }} />
      <LevelCover eyebrow={`${s.subject.subject_id}${y ? ` · ${y.short[locale]}` : ""}`} sa={name} en={other} chips={cover} accent={colors.nila}>
        {s.mcq ? <View style={{ marginTop: 10 }}><Button small title={locale === "hi" ? `${s.mcq} MCQ अभ्यास` : `Practise ${s.mcq} MCQs`} onPress={() => router.push({ pathname: "/practice/subject/[subject]", params: { subject: s.subject.subject_id } })} /></View> : null}
      </LevelCover>
      {notes.length ? (
        <View style={{ gap: 8 }}>
          <GroupTitle>{locale === "hi" ? `अध्ययन नोट्स · ${notes.length}` : `Study notes · ${notes.length}`}</GroupTitle>
          <Card style={{ paddingVertical: 4 }}>
            {notes.slice(0, NOTES_PREVIEW).map((e) => (
              <LinkRow key={e.content_id} href={{ pathname: "/study/[id]", params: { id: e.content_id } }} title={titleOf(e)} />
            ))}
            {notes.length > NOTES_PREVIEW ? (
              <LinkRow href={{ pathname: "/notes-library/[subject]", params: { subject: s.subject.subject_id } }} title={locale === "hi" ? `सभी ${notes.length} नोट्स →` : `All ${notes.length} notes →`} />
            ) : null}
          </Card>
        </View>
      ) : null}
      {s.papers.map((p) => (
        <View key={p.code} style={{ gap: 8 }}>
          <GroupTitle>{p.label[locale]} · {locale === "hi" ? `${p.units.length} इकाइयाँ` : `${p.units.length} units`}</GroupTitle>
          {p.units.map((u) => {
            const chips: string[] = [];
            if (u.notes) chips.push(locale === "hi" ? `नोट्स ${u.notes}` : `Notes ${u.notes}`);
            if (u.mcq) chips.push(`MCQ ${u.mcq}`);
            if (u.topics) chips.push(locale === "hi" ? `${u.topics} विषय-बिन्दु` : `${u.topics} topics`);
            const meta = [u.node.term ? `${t("term")} ${u.node.term}` : "", u.node.marks ? `${u.node.marks} marks` : ""].filter(Boolean).join(" · ");
            return (
              <LevelCard
                key={u.node.node_id}
                href={u.live ? { pathname: "/bams/[year]/[subject]/[node]", params: { year: year!, subject: subject!, node: u.node.node_id } } : undefined}
                number={`${p.code}.${u.node.code}`}
                sa={u.node.name}
                en={meta || undefined}
                chips={chips}
                accent={colors.nila}
                soonLabel={t("coming_soon")}
              />
            );
          })}
        </View>
      ))}
    </Screen>
  );
}
