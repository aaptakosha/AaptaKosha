import { Stack, useLocalSearchParams } from "expo-router";
import { paperKey } from "@aaptakosha/core";
import { LevelCard, LevelCover } from "../../../src/components/level-card";
import { P, Screen } from "../../../src/components/ui";
import { aiapget } from "../../../src/practice-data";
import { useApp } from "../../../src/providers";
import { scoreLine, scoreMatch } from "../../../src/score";
import { useColors } from "../../../src/theme";

/** One AIAPGET year: the timed full paper (+4 / −1) and its parts as cards with best score. */
export default function AiapgetYearScreen() {  const colors = useColors();

  const { year } = useLocalSearchParams<{ year: string }>();
  const { t, locale, data } = useApp();
  const y = aiapget.find((x) => String(x.year) === year);
  if (!y) return <Screen><P>Not found</P></Screen>;
  return (
    <Screen>
      <Stack.Screen options={{ title: `P-NET (AIAPGET) ${y.year}` }} />
      <LevelCover eyebrow={locale === "hi" ? "आधिकारिक NTA प्रश्नपत्र" : "Official NTA paper"} sa={`P-NET (AIAPGET) ${y.year}`} en="Ayurveda" chips={[`MCQ ${y.questions}`]} accent={colors.sindoor} />
      <LevelCard
        href={{ pathname: "/practice/paper/[key]", params: { key: paperKey({ exam: "AIAPGET", year: y.year, stream: "Ayurveda" }) } }}
        number="⏱"
        sa={locale === "hi" ? "पूर्ण प्रश्नपत्र" : "Full paper"}
        en={locale === "hi" ? "समयबद्ध · +4 / −1" : "Timed · +4 / −1"}
        chips={[`MCQ ${y.questions}`, locale === "hi" ? "समयबद्ध" : "Timed"]}
        accent={colors.sindoor}
        soonLabel={t("coming_soon")}
      />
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
