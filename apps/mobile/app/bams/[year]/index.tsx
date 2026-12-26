import { Stack, useLocalSearchParams } from "expo-router";
import { View } from "react-native";
import { BAMS_YEARS, paperLabel, subjectSummary } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { EntityCard } from "../../../src/components/entity-card";
import { LevelCover } from "../../../src/components/level-card";
import { ComingSoon, Loading, P, Screen } from "../../../src/components/ui";
import { useCurricula } from "../../../src/bams";
import { useApp } from "../../../src/providers";
import { subjectColour, subjectMonogram } from "../../../src/subject-visuals";
import { useTheme } from "../../../src/theme-mode";
import { titlePair } from "../../../src/title-pair";

const entry = (id: string) => content.entry(id);

/** One professional year: cover, then subject cards (greyed "Coming soon" when nothing is linked yet). */
export default function YearScreen() {
  const { year } = useLocalSearchParams<{ year: string }>();
  const { t, locale } = useApp();
  const { mode, colors } = useTheme();
  const curricula = useCurricula();
  const y = BAMS_YEARS.find((x) => String(x.year) === year);
  if (!y) return <Screen><P>Not found: {year}</P></Screen>;
  if (!curricula) return <Loading />;
  const c = curricula.find((x) => x.year === y.year);
  const subs = (c?.subjects ?? []).map((s) => subjectSummary(s, entry));
  const live = subs.some((s) => s.live);
  return (
    <Screen>
      <Stack.Screen options={{ title: y.short[locale] }} />
      <LevelCover eyebrow={c ? `NCISM ${c.version}` : undefined} {...titlePair(locale, y.title.hi, y.title.en)} accent={colors.nila} chips={[locale === "hi" ? `${subs.length} विषय` : `${subs.length} subjects`, ...(live ? [] : [t("coming_soon")])]}>
        {!live ? <P muted small>{locale === "hi" ? "पाठ्यक्रम दर्ज है; नोट्स, संहिता-लिंक और MCQ अभी लिखे नहीं गए।" : "The syllabus is mapped; notes, Samhita links and MCQs are not written yet."}</P> : null}
      </LevelCover>
      {!c ? (
        <ComingSoon title={t("coming_soon")} note={t("coming_soon_note")} icon="school-outline" />
      ) : (
        <View style={{ gap: 10 }}>
          {subs.map((s) => {
            const chips = [paperLabel(locale, s.papers.length), locale === "hi" ? `${s.liveUnits}/${s.units} इकाइयाँ` : `${s.liveUnits}/${s.units} units`];
            if (s.notes) chips.push(locale === "hi" ? `नोट्स ${s.notes}` : `Notes ${s.notes}`);
            else if (s.mcq) chips.push(`MCQ ${s.mcq}`);
            const { tile, ink } = subjectColour(s.subject.subject_id, mode, !s.live);
            const pair = titlePair(locale, s.subject.name_hi, s.subject.name_en);
            return (
              <EntityCard
                key={s.subject.subject_id}
                href={s.live ? { pathname: "/bams/[year]/[subject]", params: { year: String(y.year), subject: s.subject.subject_id } } : undefined}
                monogram={subjectMonogram(s.subject.subject_id, locale)}
                accent={tile}
                accentInk={ink}
                title={pair.sa}
                subtitle={pair.en}
                code={s.subject.subject_id}
                chips={chips}
                soonLabel={t("coming_soon")}
              />
            );
          })}
        </View>
      )}
    </Screen>
  );
}
