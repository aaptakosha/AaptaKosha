import type { Href } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { themed } from "../theme";
import { LinkPress } from "./ui";

/**
 * The Samhita library's row system: a coloured spine, a metadata line above the title (code, counts),
 * the title in the app language, the other script under it, and the row's own hairline carrying the
 * read progress. No cards, so the list stays readable as the library grows past twenty texts.
 */
export function LibraryGroupHead({ label }: { label: string }) {  const s = useS();

  return (
    <View style={s.group}>
      <Text style={s.groupText}>{label}</Text>
      <View style={s.groupRule} />
    </View>
  );
}

export function LibraryRow({
  href,
  code,
  meta,
  state,
  main,
  sub,
  accent,
  progress,
}: {
  href: Href;
  code: string;
  meta: string;
  state?: string;
  main: string;
  sub?: string;
  accent: string;
  progress?: { done: number; total: number };
}) {  const s = useS();

  const pct = progress && progress.total ? Math.round((progress.done / progress.total) * 100) : 0;
  const label = [main, sub, meta, state].filter(Boolean).join(". ");
  return (
    <LinkPress href={href} accessibilityLabel={label}>
      <View style={s.row}>
        <View style={[s.spine, { backgroundColor: accent }]} />
        <View style={s.top}>
          <Text style={s.meta} numberOfLines={1}>
            <Text style={[s.code, { color: accent }]}>{code}</Text>
            {meta ? <Text style={s.metaRest}>{`  ·  ${meta}`}</Text> : null}
          </Text>
          {state ? <Text style={s.state}>{state}</Text> : null}
        </View>
        <Text style={s.title}>{main}</Text>
        {sub ? <Text style={s.sub}>{sub}</Text> : null}
        <View style={s.rule}>{progress && progress.done > 0 ? <View style={[s.fill, { width: `${Math.max(2, pct)}%`, backgroundColor: accent }]} /> : null}</View>
        <Text style={s.chev}>›</Text>
      </View>
    </LinkPress>
  );
}

/** A text the library has an introduction for but no chapters yet: one line, code, both names, and its mark. */
export function ComingRow({ code, main, sub, mark }: { code: string; main: string; sub?: string; mark: string }) {  const s = useS();

  return (
    <View style={s.rowSoon} accessible accessibilityLabel={[main, sub, mark].filter(Boolean).join(". ")}>
      <Text style={s.codeSoon}>{code}</Text>
      <View style={s.soonBody}>
        <Text style={s.titleSoon}>{main}</Text>
        {sub ? <Text style={s.subSoon}>{sub}</Text> : null}
      </View>
      <Text style={s.mark} numberOfLines={1}>{mark}</Text>
    </View>
  );
}

const useS = themed((colors) => StyleSheet.create({
  group: { flexDirection: "row", alignItems: "center", gap: 10, marginTop: 8, marginBottom: 2 },
  groupText: { fontSize: 11, fontWeight: "700", letterSpacing: 1.1, textTransform: "uppercase", color: colors.turmericText },
  groupRule: { flex: 1, height: 1, backgroundColor: colors.line },
  row: { position: "relative", paddingTop: 11, paddingBottom: 13, paddingLeft: 16, paddingRight: 22 },
  spine: { position: "absolute", left: 0, top: 13, bottom: 14, width: 3, borderRadius: 2 },
  top: { flexDirection: "row", alignItems: "baseline", justifyContent: "space-between", gap: 10 },
  meta: { flex: 1, fontSize: 11.5, lineHeight: 15, fontWeight: "600", letterSpacing: 0.2, color: colors.muted },
  metaRest: { fontWeight: "600", color: colors.muted },
  code: { fontWeight: "700", letterSpacing: 0.3 },
  state: { fontSize: 11.5, lineHeight: 15, fontWeight: "700", letterSpacing: 0.2, color: colors.muted },
  title: { fontSize: 19, lineHeight: 25, fontWeight: "700", color: colors.ink, marginTop: 3 },
  sub: { fontSize: 16, lineHeight: 26, color: colors.mutedStrong },
  rule: { position: "absolute", left: 16, right: 0, bottom: 0, height: 1, backgroundColor: colors.line },
  fill: { position: "absolute", left: 0, bottom: -1, height: 2, borderRadius: 2 },
  chev: { position: "absolute", right: 0, top: "50%", marginTop: -13, fontSize: 19, color: colors.disabledInk },
  // The code, both names and the mark keep one left edge and one right edge: a long name wraps inside
  // the middle column, and the mark holds its own column so it never drops to a line of its own.
  rowSoon: { flexDirection: "row", alignItems: "center", gap: 8, paddingTop: 9, paddingBottom: 10, paddingLeft: 16, borderBottomWidth: 1, borderBottomColor: colors.line },
  codeSoon: { minWidth: 40, flexShrink: 0, fontSize: 11, fontWeight: "700", letterSpacing: 0.3, color: colors.turmericText, opacity: 0.45 },
  soonBody: { flex: 1, flexDirection: "row", flexWrap: "wrap", alignItems: "baseline", columnGap: 8 },
  titleSoon: { fontSize: 15, fontWeight: "600", color: colors.mutedStrong },
  subSoon: { fontSize: 14, color: colors.muted },
  mark: { flexShrink: 0, fontSize: 11.5, fontWeight: "700", color: colors.turmericText },
}));
