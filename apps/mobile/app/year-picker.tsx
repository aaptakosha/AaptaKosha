import { router } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { BAMS_YEARS } from "@aaptakosha/core";
import { Button, KoshaMark, PaletteBand, Screen } from "../src/components/ui";
import { YearChoice } from "../src/components/year-choices";
import { useCurricula } from "../src/bams";
import { useApp } from "../src/providers";
import { useYear } from "../src/year";
import { space, themed } from "../src/theme";

/**
 * First-run year picker, shown once after the first sign-in (the root gate sends every signed-in
 * reader here until they have answered). Picking a year puts its subjects and Samhita chapters
 * first; "Not now" is stored too, so the question is never asked again. The year can be changed
 * later in Me → Your year.
 */
export default function YearPickerScreen() {
  const s = useS();
  const { t, locale } = useApp();
  const { choose } = useYear();
  const curricula = useCurricula();
  const insets = useSafeAreaInsets();
  const pick = (y: 1 | 2 | 3 | 0) => {
    choose(y);
    router.replace("/");
  };

  return (
    <Screen scrollProps={{ contentContainerStyle: [s.content, { paddingTop: insets.top + space(6) }] }}>
      <View style={s.head}>
        <KoshaMark size={40} />
        <Text style={s.brand}>AaptaKosha</Text>
      </View>
      <PaletteBand />
      <Text style={s.title} accessibilityRole="header">
        {t("year_prompt_title")}
      </Text>
      <Text style={s.sub}>{t("year_prompt_sub")}</Text>

      <View style={s.list} accessibilityRole="radiogroup" accessibilityLabel={t("year_prompt_title")}>
        {BAMS_YEARS.map((y) => (
          <YearChoice
            key={y.year}
            year={y}
            curricula={curricula}
            locale={locale}
            selected={false}
            onPress={() => pick(y.year)}
            subjectLabel={(n) => t("year_option_subjects").replace("{a}", String(n))}
          />
        ))}
      </View>

      <View style={s.foot}>
        <Button title={t("year_not_now")} variant="ghost" onPress={() => pick(0)} />
        <Text style={s.footNote}>{t("year_change_note")}</Text>
      </View>
    </Screen>
  );
}

const useS = themed((colors) => StyleSheet.create({
  content: { padding: space(4), paddingBottom: space(12), gap: space(3) },
  head: { flexDirection: "row", alignItems: "center", gap: space(2) },
  brand: { fontSize: 20, fontWeight: "700", color: colors.forest },
  title: { fontSize: 26, lineHeight: 34, fontWeight: "700", color: colors.ink, marginTop: space(3) },
  sub: { fontSize: 15, lineHeight: 24, color: colors.muted },
  list: { gap: space(3), marginTop: space(2) },
  foot: { gap: space(2), marginTop: space(4) },
  footNote: { fontSize: 13, lineHeight: 20, color: colors.muted, textAlign: "center" },
}));
