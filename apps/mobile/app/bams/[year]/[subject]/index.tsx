import { Stack, useLocalSearchParams } from "expo-router";
import { View } from "react-native";
import { BAMS_YEARS, subjectSummary } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { GroupTitle, LevelCard, LevelCover } from "../../../../src/components/level-card";
import { Button, Loading, P, Screen } from "../../../../src/components/ui";
import { findSubjectIn, useCurricula } from "../../../../src/bams";
import { useApp } from "../../../../src/providers";
import { colors } from "../../../../src/theme";
import { router } from "expo-router";

const entry = (id: string) => content.entry(id);

/** One subject: cover, then each paper's units as cards; a unit with content opens its topic hub. */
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
  const cover = [locale === "hi" ? `${s.papers.length} प्रश्नपत्र` : `${s.papers.length} papers`, locale === "hi" ? `${s.liveUnits}/${s.units} इकाइयाँ` : `${s.liveUnits}/${s.units} units`];
  if (s.mcq) cover.push(`MCQ ${s.mcq}`);
  return (
    <Screen>
      <Stack.Screen options={{ title: name }} />
      <LevelCover eyebrow={`${s.subject.subject_id}${y ? ` · ${y.short[locale]}` : ""}`} sa={s.subject.name_hi ?? s.subject.name_en} en={s.subject.name_en} chips={cover} accent={colors.nila}>
        {s.mcq ? <View style={{ marginTop: 10 }}><Button small title={locale === "hi" ? `${s.mcq} MCQ अभ्यास` : `Practise ${s.mcq} MCQs`} onPress={() => router.push({ pathname: "/practice/subject/[subject]", params: { subject: s.subject.subject_id } })} /></View> : null}
      </LevelCover>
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
