/**
 * The year picker's building blocks: the three professional years as big selectable cards (the
 * onboarding screen) and as a compact chip row (Me → Your year). The names and the subject lists
 * come from the curriculum content, never from a list in this file.
 */
import { BAMS_YEARS, type Curriculum, type Locale, type ProfYear } from "@aaptakosha/core";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { radius, space, themed, useColors } from "../theme";
import { titlePair } from "../title-pair";

/** The subjects a year teaches, for the line under its name. */
function subjectLine(curricula: Curriculum[] | null, year: ProfYear, locale: Locale): string {
  const subjects = curricula?.find((c) => c.year === year)?.subjects ?? [];
  const names = subjects.map((s) => (locale === "hi" ? s.name_hi : s.name_en)).filter(Boolean);
  if (!names.length) return "";
  const shown = names.slice(0, 3).join(" · ");
  return names.length > 3 ? `${shown} …` : shown;
}

export function subjectCount(curricula: Curriculum[] | null, year: ProfYear): number {
  return curricula?.find((c) => c.year === year)?.subjects.length ?? 0;
}

/** One year as a card: number, name in the app language, the other script under it, its subjects. */
export function YearChoice({
  year,
  curricula,
  locale,
  selected,
  onPress,
  subjectLabel,
}: {
  year: (typeof BAMS_YEARS)[number];
  curricula: Curriculum[] | null;
  locale: Locale;
  selected: boolean;
  onPress: () => void;
  /** "{a} subjects", already translated */
  subjectLabel: (n: number) => string;
}) {
  const colors = useColors();
  const s = useS();
  const title = titlePair(locale, year.title.hi, year.title.en);
  const n = subjectCount(curricula, year.year);
  const subjects = subjectLine(curricula, year.year, locale);
  return (
    <Pressable
      accessibilityRole="radio"
      accessibilityState={{ checked: selected }}
      accessibilityLabel={`${title.sa}${n ? `, ${subjectLabel(n)}` : ""}`}
      onPress={onPress}
      style={({ pressed }) => [s.choice, selected && s.choiceOn, pressed && { opacity: 0.9 }]}
    >
      <View style={[s.num, selected && { backgroundColor: colors.forest }]}>
        <Text style={[s.numText, selected && { color: "#fff" }]}>{year.year}</Text>
      </View>
      <View style={{ flex: 1, gap: 3 }}>
        <Text style={s.choiceTitle}>{title.sa}</Text>
        {title.en ? <Text style={s.choiceSub}>{title.en}</Text> : null}
        {subjects ? <Text style={s.choiceMeta}>{subjects}</Text> : null}
        {n ? <Text style={s.choiceCount}>{subjectLabel(n)}</Text> : null}
      </View>
      <Text style={[s.chev, selected && { color: colors.forest }]}>{selected ? "✓" : "›"}</Text>
    </Pressable>
  );
}

/** The three years as chips, for the Me tab where a full card would push the dashboard down. */
export function YearChips({
  year,
  locale,
  onChoose,
  noneLabel,
}: {
  year: ProfYear | null;
  locale: Locale;
  onChoose: (y: ProfYear) => void;
  noneLabel: string;
}) {
  const s = useS();
  return (
    <View style={s.chips} accessibilityRole="radiogroup" accessibilityLabel={noneLabel}>
      {BAMS_YEARS.map((y) => {
        const on = year === y.year;
        return (
          <Pressable
            key={y.year}
            accessibilityRole="radio"
            accessibilityState={{ checked: on }}
            onPress={() => onChoose(y.year)}
            style={[s.chip, on && s.chipOn]}
          >
            <Text style={[s.chipText, on && s.chipTextOn]} numberOfLines={1}>
              {y.short[locale]}
            </Text>
          </Pressable>
        );
      })}
    </View>
  );
}

const useS = themed((colors) => StyleSheet.create({
  choice: {
    flexDirection: "row",
    alignItems: "center",
    gap: space(3),
    backgroundColor: colors.card,
    borderRadius: radius,
    borderWidth: 1,
    borderColor: colors.line,
    borderLeftWidth: 4,
    borderLeftColor: colors.paperDeep,
    padding: space(4),
  },
  choiceOn: { borderColor: colors.forest, borderLeftColor: colors.forest, backgroundColor: colors.forestSoft },
  num: {
    width: 40,
    height: 40,
    borderRadius: 12,
    alignItems: "center",
    justifyContent: "center",
    backgroundColor: colors.paperDeep,
  },
  numText: { fontSize: 18, fontWeight: "700", color: colors.muted },
  choiceTitle: { fontSize: 17, fontWeight: "700", color: colors.ink },
  choiceSub: { fontSize: 13, lineHeight: 19, color: colors.muted },
  choiceMeta: { fontSize: 12.5, lineHeight: 18, color: colors.turmericText },
  choiceCount: { fontSize: 12, color: colors.muted },
  chev: { fontSize: 20, color: colors.muted },
  chips: { flexDirection: "row", flexWrap: "wrap", gap: space(2) },
  chip: { paddingVertical: 7, paddingHorizontal: 14, borderRadius: 999, borderWidth: 1, borderColor: colors.line, backgroundColor: colors.paper },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { fontSize: 14, color: colors.muted, fontWeight: "600" },
  chipTextOn: { color: colors.forest, fontWeight: "700" },
}));
