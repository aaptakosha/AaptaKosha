import { subjectSummary } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { View } from "react-native";
import { LevelCard } from "../../src/components/level-card";
import { Loading, P, Screen } from "../../src/components/ui";
import { useCurricula } from "../../src/bams";
import { useApp } from "../../src/providers";
import { BAMS_YEARS } from "@aaptakosha/core";

const entry = (id: string) => content.entry(id);
const ORD = ["1st", "2nd", "3rd"];

/** Curriculum tab: the three professional years (Third = Final) as cards → subjects → papers/units → topic hub. */
export default function CurriculumTab() {
  const { t, locale } = useApp();
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  return (
    <Screen>
      <P muted>NCISM · {t("bams_course")}</P>
      <View style={{ gap: 10 }}>
        {BAMS_YEARS.map((y, i) => {
          const c = curricula.find((x) => x.year === y.year);
          const subs = (c?.subjects ?? []).map((s) => subjectSummary(s, entry));
          const live = subs.some((s) => s.live);
          const units = subs.reduce((a, s) => a + s.units, 0);
          const chips = [locale === "hi" ? `${subs.length} विषय` : `${subs.length} subjects`, locale === "hi" ? `${units} इकाइयाँ` : `${units} units`];
          if (!live) chips.push(t("coming_soon"));
          return (
            <LevelCard
              key={y.year}
              href={c ? { pathname: "/bams/[year]", params: { year: String(y.year) } } : undefined}
              number={ORD[i]}
              sa={y.title.hi}
              en={y.title.en}
              chips={chips}
              soonLabel={t("coming_soon")}
            />
          );
        })}
        <LevelCard href="/notes-library" number="✎" sa={locale === "hi" ? "अध्ययन नोट्स" : "Study notes"} en={locale === "hi" ? "विषयवार" : "Grouped by subject"} soonLabel={t("coming_soon")} />
      </View>
    </Screen>
  );
}
