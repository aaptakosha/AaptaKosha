import { Stack, useLocalSearchParams } from "expo-router";
import { LevelCard, LevelCover } from "../../../src/components/level-card";
import { P, Screen } from "../../../src/components/ui";
import { aiapget } from "../../../src/practice-data";
import { useApp } from "../../../src/providers";
import { scoreLine, scoreMatch } from "../../../src/score";
import { colors } from "../../../src/theme";

/** One AIAPGET year: its parts as cards with best score. (The timed full paper is on the web for now.) */
export default function AiapgetYearScreen() {
  const { year } = useLocalSearchParams<{ year: string }>();
  const { t, locale, data } = useApp();
  const y = aiapget.find((x) => String(x.year) === year);
  if (!y) return <Screen><P>Not found</P></Screen>;
  return (
    <Screen>
      <Stack.Screen options={{ title: `AIAPGET ${y.year}` }} />
      <LevelCover eyebrow={locale === "hi" ? "आधिकारिक NTA प्रश्नपत्र" : "Official NTA paper"} sa={`AIAPGET ${y.year}`} en="Ayurveda" chips={[`MCQ ${y.questions}`]} accent={colors.sindoor} />
      {y.parts.map((p, i) => (
        <LevelCard
          key={p.content_id}
          href={{ pathname: "/practice/[id]", params: { id: p.content_id } }}
          number={String(i + 1)}
          sa={locale === "hi" ? `भाग ${i + 1}` : `Part ${i + 1}`}
          chips={[`MCQ ${p.question_count ?? 0}`]}
          extra={scoreLine(data.attempts, scoreMatch.assessment([p.content_id]), locale)}
          accent={colors.sindoor}
          soonLabel={t("coming_soon")}
        />
      ))}
    </Screen>
  );
}
