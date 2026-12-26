import { subjectSummary, yearFirst } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { View } from "react-native";
import { LevelCard } from "../../src/components/level-card";
import { Loading, P, Screen } from "../../src/components/ui";
import { useCurricula } from "../../src/bams";
import { useApp } from "../../src/providers";
import { BAMS_YEARS } from "@aaptakosha/core";
import { useYear } from "../../src/year";
import { useColors } from "../../src/theme";
import { titlePair } from "../../src/title-pair";

const entry = (id: string) => content.entry(id);
const ORD = ["1st", "2nd", "3rd"];

/**
 * Curriculum tab: the three professional years (Third = Final) as cards → subjects → papers/units → topic hub.
 * Title in the app language first, the other language below. Notes live inside each subject.
 * The reader's own year comes first and is marked, so the screen opens on it; every other year stays one tap away.
 */
export default function CurriculumTab() {
  const colors = useColors();
  const { t, locale } = useApp();
  const { year } = useYear();
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  return (
    <Screen>
      <P muted>NCISM · {t("bams_course")}</P>
      <View style={{ gap: 10 }}>
        {yearFirst(BAMS_YEARS, year).map((y) => {
          const c = curricula.find((x) => x.year === y.year);
          const subs = (c?.subjects ?? []).map((s) => subjectSummary(s, entry));
          const live = subs.some((s) => s.live);
          const units = subs.reduce((a, s) => a + s.units, 0);
          const chips = [locale === "hi" ? `${subs.length} विषय` : `${subs.length} subjects`, locale === "hi" ? `${units} इकाइयाँ` : `${units} units`];
          if (year === y.year) chips.push(t("year_your"));
          if (!live) chips.push(t("coming_soon"));
          return (
            <LevelCard
              key={y.year}
              href={c ? { pathname: "/bams/[year]", params: { year: String(y.year) } } : undefined}
              number={ORD[y.year - 1]}
              {...titlePair(locale, y.title.hi, y.title.en)}
              chips={chips}
              accent={year === y.year ? colors.forest : colors.nila}
              soonLabel={t("coming_soon")}
            />
          );
        })}
      </View>
    </Screen>
  );
}
