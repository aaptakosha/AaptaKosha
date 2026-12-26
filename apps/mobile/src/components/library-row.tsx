import { StyleSheet, Text, View } from "react-native";
import { colors } from "../theme";
import { useTheme } from "../theme-mode";

/**
 * What is left of the Samhita library's row system now that the texts themselves are cards: the group
 * heading above them, and the one-line "coming" row for a classic the library has an introduction for
 * but no chapters yet. Those classics are not cards: there is nothing to open.
 */
export function LibraryGroupHead({ label }: { label: string }) {
  return (
    <View style={s.group}>
      <Text style={s.groupText}>{label}</Text>
      <View style={s.groupRule} />
    </View>
  );
}

/** A text the library has an introduction for but no chapters yet: one line, code, both names, and its mark. */
export function ComingRow({ code, main, sub, mark }: { code: string; main: string; sub?: string; mark: string }) {
  const { colors: t } = useTheme();
  return (
    <View style={s.rowSoon} accessible accessibilityLabel={[main, sub, mark].filter(Boolean).join(". ")}>
      <Text style={s.codeSoon}>{code}</Text>
      <View style={s.soonBody}>
        <Text style={[s.titleSoon, { color: t.sub }]}>{main}</Text>
        {sub ? <Text style={[s.subSoon, { color: t.muted }]}>{sub}</Text> : null}
      </View>
      <Text style={s.mark} numberOfLines={1}>{mark}</Text>
    </View>
  );
}

const s = StyleSheet.create({
  group: { flexDirection: "row", alignItems: "center", gap: 10, marginTop: 8, marginBottom: 2 },
  groupText: { fontSize: 11, fontWeight: "700", letterSpacing: 1.1, textTransform: "uppercase", color: colors.turmericText },
  groupRule: { flex: 1, height: 1, backgroundColor: colors.line },
  // The code, both names and the mark keep one left edge and one right edge: a long name wraps inside
  // the middle column, and the mark holds its own column so it never drops to a line of its own.
  rowSoon: { flexDirection: "row", alignItems: "center", gap: 8, paddingTop: 9, paddingBottom: 10, paddingLeft: 16, borderBottomWidth: 1, borderBottomColor: colors.line },
  codeSoon: { minWidth: 40, flexShrink: 0, fontSize: 11, fontWeight: "700", letterSpacing: 0.3, color: colors.turmericText, opacity: 0.45 },
  soonBody: { flex: 1, flexDirection: "row", flexWrap: "wrap", alignItems: "baseline", columnGap: 8 },
  titleSoon: { fontSize: 15, fontWeight: "600" },
  subSoon: { fontSize: 14 },
  mark: { flexShrink: 0, fontSize: 11.5, fontWeight: "700", color: colors.turmericText },
});
