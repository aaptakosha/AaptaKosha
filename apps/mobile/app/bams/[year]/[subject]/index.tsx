import { Stack, useLocalSearchParams } from "expo-router";
import { View } from "react-native";
import { BAMS_YEARS, chapterResources, paperLabel, subjectSummary } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { EntityCard } from "../../../../src/components/entity-card";
import { GroupTitle, LevelCard } from "../../../../src/components/level-card";
import { Button, Card, LinkRow, Loading, P, Screen } from "../../../../src/components/ui";
import { titleOf } from "../../../../src/links";
import { notesBySubject } from "../../../../src/notes-data";
import { findSubjectIn, useCurricula } from "../../../../src/bams";
import { useApp } from "../../../../src/providers";
import { subjectColour, subjectMonogram } from "../../../../src/subject-visuals";
import { useTheme } from "../../../../src/theme-mode";
import { router } from "expo-router";
import { titlePair } from "../../../../src/title-pair";

const entry = (id: string) => content.entry(id);

/**
 * The paper's own NCISM name when it says more than the ordinal ("Paper I", "Paper 2"); the ordinal
 * label otherwise. Hindi has no paper name in the curriculum, so it keeps the ordinal label.
 */
const paperHeading = (p: { name: string; label: { en: string; hi: string } }, locale: "en" | "hi") => {
  const name = p.name?.trim();
  return locale === "en" && name && !/^paper\s*[ivx\d]+$/i.test(name) ? name : p.label[locale];
};

/**
 * One subject: cover, then each paper's units as cards (a unit with content opens its topic hub, where its notes live).
 * Notes are shown only inside units; notes not mapped to any unit appear in a small "Other notes" card at the bottom,
 * followed by a single link to the subject's full notes library.
 */
export default function SubjectScreen() {
  const { year, subject } = useLocalSearchParams<{ year: string; subject: string }>();
  const { t, locale } = useApp();
  const { mode, colors } = useTheme();
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  const found = findSubjectIn(curricula, year, subject);
  if (!found) return <Screen><P>Not found</P></Screen>;
  const s = subjectSummary(found.subject, entry);
  const y = BAMS_YEARS.find((x) => String(x.year) === year);
  const { sa: name, en: other } = titlePair(locale, s.subject.name_hi, s.subject.name_en);
  const notes = notesBySubject.find((g) => g.subject === s.subject.subject_id)?.items ?? [];
  const mapped = new Set(s.papers.flatMap((p) => p.units.flatMap((u) => { const r = chapterResources(u.node, entry); return [...r.notes, ...(r.supportingNotes ?? [])]; })));
  const unmapped = notes.filter((e) => !mapped.has(e.content_id));
  const cover = [paperLabel(locale, s.papers.length), locale === "hi" ? `${s.liveUnits}/${s.units} इकाइयाँ` : `${s.liveUnits}/${s.units} units`];
  if (s.mcq) cover.push(`MCQ ${s.mcq}`);
  const look = subjectColour(s.subject.subject_id, mode);
  return (
    <Screen>
      <Stack.Screen options={{ title: name }} />
      <EntityCard
        monogram={subjectMonogram(s.subject.subject_id, locale)}
        accent={look.tile}
        accentInk={look.ink}
        title={name}
        subtitle={other}
        code={`${s.subject.subject_id}${y ? ` · ${y.short[locale]}` : ""}`}
        chips={cover}
        soon={false}
        soonLabel={t("coming_soon")}
      />
      {s.mcq ? (
        <View style={{ marginTop: 2 }}>
          <Button small title={locale === "hi" ? `${s.mcq} MCQ अभ्यास` : `Practise ${s.mcq} MCQs`} onPress={() => router.push({ pathname: "/practice/subject/[subject]", params: { subject: s.subject.subject_id } })} />
        </View>
      ) : null}
      {s.papers.map((p) => (
        <View key={p.code} style={{ gap: 8 }}>
          <GroupTitle>{paperHeading(p, locale)} · {locale === "hi" ? `${p.units.length} इकाइयाँ` : `${p.units.length} units`}</GroupTitle>
          {p.units.map((u) => {
            const chips: string[] = [];
            if (u.notes) chips.push(locale === "hi" ? `नोट्स ${u.notes}` : `Notes ${u.notes}`);
            if (u.mcq) chips.push(`MCQ ${u.mcq}`);
            if (u.dravya) chips.push(u.dravya > 1 ? (locale === "hi" ? `द्रव्य ${u.dravya}` : `Dravya ${u.dravya}`) : locale === "hi" ? "द्रव्य" : "Dravya");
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
      {unmapped.length ? (
        <View style={{ gap: 8 }}>
          <GroupTitle>{locale === "hi" ? `अन्य नोट्स · ${unmapped.length}` : `Other notes · ${unmapped.length}`}</GroupTitle>
          <Card style={{ paddingVertical: 4 }}>
            {unmapped.map((e) => (
              <LinkRow key={e.content_id} href={{ pathname: "/study/[id]", params: { id: e.content_id } }} title={titleOf(e)} />
            ))}
          </Card>
        </View>
      ) : null}
      {notes.length ? (
        <Card style={{ paddingVertical: 4 }}>
          <LinkRow href={{ pathname: "/notes-library/[subject]", params: { subject: s.subject.subject_id } }} title={locale === "hi" ? `सभी ${notes.length} नोट्स →` : `All ${notes.length} notes →`} />
        </Card>
      ) : null}
    </Screen>
  );
}
