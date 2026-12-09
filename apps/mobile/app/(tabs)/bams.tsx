import { BAMS_YEARS } from "@aaptakosha/core";
import { StyleSheet, View } from "react-native";
import { Loading, P, Screen, Tile } from "../../src/components/ui";
import { useCurricula } from "../../src/bams";
import { useApp } from "../../src/providers";
import { palette } from "../../src/theme";

const TONES = [palette.neem, palette.nila, palette.sindoor, palette.plum];

/** BAMS tab: the three professional years (the third is the final year) → subjects → papers → chapters. */
export default function BamsTab() {
  const { t, locale } = useApp();
  const curricula = useCurricula();
  if (!curricula) return <Loading />;
  return (
    <Screen>
      <P muted>NCISM · {t("bams_course")}</P>
      <View style={st.grid}>
        {BAMS_YEARS.map((y, i) => {
          const c = curricula.find((x) => x.year === y.year);
          const tone = TONES[i] ?? palette.neem;
          return (
            <Tile
              key={y.year}
              href={{ pathname: "/bams/[year]", params: { year: String(y.year) } }}
              icon="school-outline"
              title={y.short[locale]}
              subtitle={c ? `${y.title[locale]} · ${c.subjects.length} ${t("subjects").toLowerCase()}` : y.title[locale]}
              badge={c ? undefined : t("coming_soon")}
              {...tone}
            />
          );
        })}
      </View>
    </Screen>
  );
}

const st = StyleSheet.create({ grid: { flexDirection: "row", flexWrap: "wrap", gap: 12 } });
