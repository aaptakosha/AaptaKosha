import { Stack, useLocalSearchParams } from "expo-router";
import { View } from "react-native";
import { GroupTitle, LevelCard, LevelCover } from "../../../src/components/level-card";
import { P, Screen } from "../../../src/components/ui";
import { samhitaPractice } from "../../../src/practice-data";
import { useApp } from "../../../src/providers";
import { scoreLine, scoreMatch } from "../../../src/score";
import { samhitaAccent, useColors } from "../../../src/theme";
import { titlePair } from "../../../src/title-pair";

/** Samhita-wise practice: chapters of one text that have MCQs; a card opens the chapter hub. */
export default function SamhitaPracticeScreen() {
  const colors = useColors();
  const { text } = useLocalSearchParams<{ text: string }>();
  const { t, locale, data } = useApp();
  const x = samhitaPractice.find((p) => p.text.text_id === text);
  if (!x) return <Screen><P>Not found</P></Screen>;
  const accent = samhitaAccent(colors, x.text.text_id).strong;
  return (
    <Screen>
      <Stack.Screen options={{ title: locale === "hi" ? x.text.title.sa : x.text.title.en }} />
      <LevelCover eyebrow={locale === "hi" ? "संहितानुसार अभ्यास" : "Samhita-wise practice"} {...titlePair(locale, x.text.title.sa, x.text.title.en)} chips={[`MCQ ${x.mcq}`, locale === "hi" ? `${x.chapters} अध्याय` : `${x.chapters} ch`]} accent={accent} />
      {x.divisions.filter((d) => d.chapters.length).map((d) => (
        <View key={d.division.id} style={{ gap: 8 }}>
          <GroupTitle>{locale === "hi" ? `${d.division.title.sa} · ${d.division.title.en}` : `${d.division.title.en} · ${d.division.title.sa}`}</GroupTitle>
          {d.chapters.map((s) => (
            <LevelCard
              key={s.chapter.id}
              href={{ pathname: "/library/[text]/[sthana]/[chapter]", params: { text: x.text.text_id, sthana: d.division.id, chapter: s.chapter.slug } }}
              number={s.chapter.label}
              {...titlePair(locale, s.chapter.sa, s.chapter.iast)}
              chips={[`MCQ ${s.links.mcq ?? 0}`, locale === "hi" ? `${s.links.sets?.length ?? 0} सेट` : `${s.links.sets?.length ?? 0} sets`]}
              extra={scoreLine(data.attempts, scoreMatch.assessment(s.links.sets ?? []), locale)}
              accent={accent}
              soonLabel={t("coming_soon")}
            />
          ))}
        </View>
      ))}
    </Screen>
  );
}
