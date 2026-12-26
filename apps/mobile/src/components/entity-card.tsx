import type { Href } from "expo-router";
import { StyleSheet, Text, View } from "react-native";
import { useTheme } from "../theme-mode";
import { LinkPress } from "./ui";

/**
 * One card for anything the library lists as a thing: a Samhita, a BAMS subject, a search hit, a
 * "continue reading" row. A 44px monogram panel in the entity's own colour, the title in that colour,
 * the other script under it, then whatever the caller carries (chips for a subject, counts and a read
 * progress bar for a Samhita), and a chevron when it opens something.
 *
 * Geometry and type come from the approved frames of 26 Dec 2026. Callers pass colour, monogram and
 * content; nothing here knows what a subject or a Samhita is, so no screen can drift into its own version.
 */
export type EntityCardProps = {
  href?: Href;
  /** One to three characters, drawn white on the panel. */
  monogram: string;
  /** Panel background. */
  accent: string;
  /** Title colour for the current theme. */
  accentInk: string;
  title: string;
  /** The other script (Devanagari when the app is in English, English when it is in Hindi). */
  subtitle?: string;
  /** A code appended to the subtitle line ("· AyUG-KC", "· Ch."). */
  code?: string;
  /** A metadata line under the subtitle (Samhita counts). Subjects carry chips instead. */
  meta?: string;
  /** Up to three short pills ("2 papers", "13/13 units", "Notes 21"). */
  chips?: string[];
  /** Read progress drawn as a hairline under the body; only pass this where a total is real. */
  progress?: { done: number; total: number };
  /** Greyed, dashed, no chevron. Defaults to "no href". */
  soon?: boolean;
  soonLabel: string;
  /** Samhita cards carry a bigger title and a metadata line; subject cards a smaller one and chips. */
  size?: "subject" | "samhita";
  accessibilityLabel?: string;
};

export function EntityCard({
  href,
  monogram,
  accent,
  accentInk,
  title,
  subtitle,
  code,
  meta,
  chips = [],
  progress,
  soon,
  soonLabel,
  size = "subject",
  accessibilityLabel,
}: EntityCardProps) {
  const { colors, mode } = useTheme();
  const isSoon = soon ?? !href;
  const pct = progress && progress.total ? Math.round((progress.done / progress.total) * 100) : 0;
  const label = accessibilityLabel ?? [title, subtitle, code, meta, ...chips].filter(Boolean).join(". ");

  const body = (
    <View style={[s.card, { backgroundColor: isSoon ? colors.paper : colors.card, borderColor: isSoon ? colors.soonLine : colors.line, borderStyle: isSoon ? "dashed" : "solid" }]}>
      <View style={[s.panel, { backgroundColor: accent, opacity: isSoon ? (mode === "dark" ? 0.72 : 0.5) : 1 }]}>
        <Text style={s.mono} numberOfLines={1}>{monogram}</Text>
      </View>
      <View style={s.body}>
        <Text style={[size === "samhita" ? s.titleS : s.title, { color: accentInk }]}>{title}</Text>
        {subtitle || code ? (
          <Text style={[size === "samhita" ? s.subS : s.sub, { color: colors.sub }]} numberOfLines={2}>
            {subtitle}
            {code ? <Text style={{ color: colors.muted }}>{subtitle ? ` · ${code}` : code}</Text> : null}
          </Text>
        ) : null}
        {meta ? <Text style={[s.meta, { color: colors.muted }]} numberOfLines={1}>{meta}</Text> : null}
        {chips.length && !isSoon ? (
          <View style={s.chips}>
            {chips.slice(0, 3).map((c) => (
              <Text key={c} style={[s.chip, { color: colors.ink, backgroundColor: colors.paper, borderColor: colors.line }]}>{c}</Text>
            ))}
          </View>
        ) : null}
        {progress ? (
          <View style={[s.track, { backgroundColor: accent + "26" }]}>
            {progress.done > 0 ? <View style={[s.fill, { width: `${Math.max(2, pct)}%`, backgroundColor: accent }]} /> : null}
          </View>
        ) : null}
        {isSoon ? <Text style={[s.soon, { color: colors.turmericText, backgroundColor: colors.turmericSoft }]}>{soonLabel}</Text> : null}
      </View>
      {isSoon ? null : <Text style={[s.chev, { color: colors.chev }]}>›</Text>}
    </View>
  );

  return href ? (
    <LinkPress href={href} accessibilityLabel={label}>{body}</LinkPress>
  ) : (
    <View accessible accessibilityLabel={label}>{body}</View>
  );
}

const s = StyleSheet.create({
  card: { flexDirection: "row", alignItems: "stretch", borderRadius: 16, borderWidth: 1, overflow: "hidden" },
  panel: { width: 44, alignItems: "center", justifyContent: "center" },
  mono: { color: "#ffffff", fontWeight: "700", fontSize: 15, letterSpacing: 0.2 },
  body: { flex: 1, paddingTop: 11, paddingBottom: 13, paddingLeft: 13, paddingRight: 12, gap: 2 },
  title: { fontSize: 18, lineHeight: 27, fontWeight: "700" },
  titleS: { fontSize: 19, lineHeight: 26, fontWeight: "700" },
  sub: { fontSize: 14, lineHeight: 22 },
  subS: { fontSize: 16, lineHeight: 26 },
  meta: { fontSize: 11.5, lineHeight: 15, fontWeight: "600", letterSpacing: 0.2, marginTop: 2 },
  chips: { flexDirection: "row", flexWrap: "wrap", gap: 6, marginTop: 4 },
  chip: { fontSize: 12, borderWidth: 1, borderRadius: 999, paddingHorizontal: 8, paddingVertical: 2, overflow: "hidden" },
  track: { height: 4, borderRadius: 2, marginTop: 5, overflow: "hidden" },
  fill: { position: "absolute", left: 0, top: 0, bottom: 0, borderRadius: 2 },
  soon: { alignSelf: "flex-start", marginTop: 4, fontSize: 11, fontWeight: "700", paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  chev: { alignSelf: "center", paddingRight: 10, fontSize: 19 },
});
