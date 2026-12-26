import Ionicons from "@expo/vector-icons/Ionicons";
import { router, type Href } from "expo-router";
import type { ComponentProps, ReactNode } from "react";
import { ActivityIndicator, Pressable, ScrollView, StyleSheet, Text, View, type PressableProps, type ScrollViewProps, type StyleProp, type TextStyle, type ViewStyle } from "react-native";
import { colors, radius, space } from "../theme";
import { useTheme } from "../theme-mode";

type IconName = ComponentProps<typeof Ionicons>["name"];

export function Screen({ children, scroll = true, scrollProps }: { children: ReactNode; scroll?: boolean; scrollProps?: ScrollViewProps }) {
  const { colors: t } = useTheme();
  if (!scroll) return <View style={[s.screen, { backgroundColor: t.paper }]}>{children}</View>;
  return (
    <ScrollView style={[s.screen, { backgroundColor: t.paper }]} contentContainerStyle={s.screenContent} keyboardShouldPersistTaps="handled" {...scrollProps}>
      {children}
    </ScrollView>
  );
}

export function Card({ children, style }: { children: ReactNode; style?: StyleProp<ViewStyle> }) {
  const { colors: t } = useTheme();
  return <View style={[s.card, { backgroundColor: t.card, borderColor: t.line }, style]}>{children}</View>;
}

export function H1({ children }: { children: ReactNode }) {
  const { colors: t } = useTheme();
  return <Text style={[s.h1, { color: t.ink }]}>{children}</Text>;
}
export function H2({ children }: { children: ReactNode }) {
  const { colors: t } = useTheme();
  return <Text style={[s.h2, { color: t.forest }]}>{children}</Text>;
}
export function P({ children, muted, small, style }: { children: ReactNode; muted?: boolean; small?: boolean; style?: StyleProp<TextStyle> }) {
  const { colors: t } = useTheme();
  return <Text style={[s.p, { color: t.ink }, muted && { color: t.muted }, small && s.small, style]}>{children}</Text>;
}
export function Eyebrow({ children }: { children: ReactNode }) {
  const { colors: t } = useTheme();
  return <Text style={[s.eyebrow, { color: t.turmericText }]}>{children}</Text>;
}
export function Sanskrit({ children, large }: { children: ReactNode; large?: boolean }) {
  const { colors: t } = useTheme();
  return <Text style={[s.sanskrit, { color: t.sanskrit }, large && { fontSize: 21, lineHeight: 36 }]} selectable>{children}</Text>;
}

export function Button({
  title,
  onPress,
  variant = "solid",
  disabled,
  small,
  style,
}: {
  title: string;
  onPress?: () => void;
  variant?: "solid" | "ghost" | "accent" | "danger";
  disabled?: boolean;
  small?: boolean;
  style?: StyleProp<ViewStyle>;
}) {
  const bg = variant === "solid" ? colors.forest : variant === "accent" ? colors.turmeric : variant === "danger" ? colors.bad : "transparent";
  return (
    <Pressable
      accessibilityRole="button"
      onPress={onPress}
      disabled={disabled}
      style={({ pressed }) => [
        s.btn,
        { backgroundColor: bg, opacity: disabled ? 0.5 : pressed ? 0.85 : 1 },
        variant === "ghost" && s.btnGhost,
        small && s.btnSmall,
        style,
      ]}
    >
      <Text style={[s.btnText, variant === "ghost" && { color: colors.forest }, small && { fontSize: 14 }]}>{title}</Text>
    </Pressable>
  );
}

/**
 * A pressable that opens an app route. Use this instead of <Link asChild><Pressable style={fn}>:
 * expo-router's Link (Slot) drops a Pressable's function style, so cards lost their background,
 * border and row layout on the device (1.0.2). Here the style is applied by Pressable itself.
 */
export function LinkPress({ href, style, pressedStyle, children, ...rest }: Omit<PressableProps, "style" | "onPress" | "children"> & { href: Href; style?: StyleProp<ViewStyle>; pressedStyle?: StyleProp<ViewStyle>; children: ReactNode }) {
  return (
    <Pressable accessibilityRole="link" {...rest} onPress={() => router.push(href)} style={({ pressed }) => [style, pressed && (pressedStyle ?? { opacity: 0.88 })]}>
      {children}
    </Pressable>
  );
}

export function LinkRow({ href, title, subtitle, right }: { href: Href; title: string; subtitle?: string; right?: string }) {
  return (
    <LinkPress href={href} style={s.row} pressedStyle={{ backgroundColor: colors.forestSoft }}>
      <View style={{ flex: 1 }}>
        <Text style={s.rowTitle}>{title}</Text>
        {subtitle ? <Text style={[s.small, s.muted]}>{subtitle}</Text> : null}
      </View>
      {right ? <Text style={[s.small, s.muted]}>{right}</Text> : null}
      <Text style={s.chev}>›</Text>
    </LinkPress>
  );
}

export function Pill({ text, warn }: { text: string; warn?: boolean }) {
  return <Text style={[s.pill, warn && { backgroundColor: colors.turmericSoft, color: "#8a5a13" }]}>{text}</Text>;
}

export function Notice({ children }: { children: ReactNode }) {
  return <View style={s.notice}>{typeof children === "string" ? <Text style={s.p}>{children}</Text> : children}</View>;
}

export function ProgressBar({ percent }: { percent: number }) {
  const { colors: t } = useTheme();
  return (
    <View style={[s.track, { backgroundColor: t.forestSoft }]}>
      <View style={[s.fill, { backgroundColor: t.forest, width: `${Math.max(0, Math.min(100, percent))}%` }]} />
    </View>
  );
}

export function Loading() {
  return (
    <View style={{ padding: 40 }}>
      <ActivityIndicator color={colors.forest} />
    </View>
  );
}

export const s = StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.paper },
  screenContent: { padding: space(4), paddingBottom: space(12), gap: space(3) },
  card: { backgroundColor: colors.card, borderRadius: radius, borderWidth: 1, borderColor: colors.line, padding: space(4), gap: space(2) },
  h1: { fontSize: 26, fontWeight: "700", color: colors.ink },
  h2: { fontSize: 18, fontWeight: "700", color: colors.forest },
  p: { fontSize: 16, lineHeight: 26, color: colors.ink },
  muted: { color: colors.muted },
  small: { fontSize: 13, lineHeight: 20 },
  eyebrow: { fontSize: 12, fontWeight: "700", color: colors.turmericText, letterSpacing: 0.6, textTransform: "uppercase" },
  sanskrit: { fontSize: 19, lineHeight: 33, color: colors.sanskrit },
  btn: { borderRadius: 999, paddingVertical: 12, paddingHorizontal: 18, alignItems: "center", justifyContent: "center" },
  btnGhost: { borderWidth: 1, borderColor: colors.forest },
  btnSmall: { paddingVertical: 7, paddingHorizontal: 14 },
  btnText: { color: "#fff", fontWeight: "700", fontSize: 16 },
  row: { flexDirection: "row", alignItems: "center", gap: space(2), paddingVertical: space(3), paddingHorizontal: space(2), borderBottomWidth: 1, borderBottomColor: colors.line },
  rowTitle: { fontSize: 16, color: colors.ink, fontWeight: "600" },
  chev: { fontSize: 22, color: colors.muted },
  pill: { alignSelf: "flex-start", fontSize: 12, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, backgroundColor: colors.forestSoft, color: colors.forest, overflow: "hidden" },
  notice: { backgroundColor: colors.turmericSoft, borderLeftWidth: 4, borderLeftColor: colors.turmeric, padding: space(3), borderRadius: 10 },
  track: { height: 8, borderRadius: 99, backgroundColor: colors.forestSoft, overflow: "hidden" },
  fill: { height: 8, borderRadius: 99, backgroundColor: colors.forest },
  layerLabel: { fontSize: 12, fontWeight: "700", color: colors.forest, letterSpacing: 0.4, marginTop: space(2) },
});

/** The Kosha mark (three palm leaves tied with a cord), drawn with Views so no SVG dependency is needed. Decorative. */
export function KoshaMark({ size = 28 }: { size?: number }) {
  const u = size / 32;
  const leaf = (top: number, left: number, color: string) => (
    <View style={{ position: "absolute", top: top * u, left: left * u, width: 23 * u, height: 5.5 * u, borderRadius: 2.75 * u, backgroundColor: color }} />
  );
  const knot = (top: number, r: number, color: string) => (
    <View style={{ position: "absolute", top: (top - r) * u, left: (16 - r) * u, width: 2 * r * u, height: 2 * r * u, borderRadius: r * u, backgroundColor: color }} />
  );
  return (
    <View style={{ width: size, height: size }} accessible={false} importantForAccessibility="no-hide-descendants">
      <View style={{ position: "absolute", left: 15.25 * u, top: 2.5 * u, width: 1.5 * u, height: 27 * u, borderRadius: u, backgroundColor: colors.ink }} />
      {leaf(6, 3, colors.turmeric)}
      {leaf(13.25, 6, colors.forest)}
      {leaf(20.5, 3, colors.sindoor)}
      {knot(8.75, 1.2, colors.paper)}
      {knot(16, 1.2, colors.paper)}
      {knot(23.25, 1.2, colors.paper)}
      {knot(29.5, 1.6, colors.ink)}
    </View>
  );
}

/** Thin five-colour band used under headers on the website. */
export function PaletteBand() {
  return (
    <View style={{ flexDirection: "row", height: 3, borderRadius: 2, overflow: "hidden", opacity: 0.85 }} accessible={false}>
      {[colors.forest, colors.turmeric, colors.sindoor, colors.nila, colors.plum].map((c) => <View key={c} style={{ flex: 1, backgroundColor: c }} />)}
    </View>
  );
}

export function SectionTitle({ children, right }: { children: ReactNode; right?: ReactNode }) {
  const { colors: t } = useTheme();
  return (
    <View style={{ flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginTop: space(2) }}>
      <Text style={[s.h2, { color: t.forest }]} accessibilityRole="header">{children}</Text>
      {right}
    </View>
  );
}

/** A clean, honest "Coming soon" state for sections that have no checked content yet. */
export function ComingSoon({ title, note, icon = "hourglass-outline" }: { title: string; note: string; icon?: IconName }) {
  return (
    <View style={s2.soon} accessibilityLabel={`${title}. ${note}`}>
      <View style={s2.soonIcon}><Ionicons name={icon} size={30} color={colors.turmericText} /></View>
      <Text style={[s.h2, { textAlign: "center", color: colors.ink }]}>{title}</Text>
      <Text style={[s.p, s.muted, { textAlign: "center" }]}>{note}</Text>
    </View>
  );
}

export function SoonBadge({ label }: { label: string }) {
  const { colors: t } = useTheme();
  return <Text style={[s2.soonBadge, { color: t.turmericText, backgroundColor: t.turmericSoft }]}>{label}</Text>;
}

/** A colourful grid tile (Explore, BAMS years). */
export function Tile({ href, title, subtitle, icon, strong, soft, ink, badge }: { href: Href; title: string; subtitle?: string; icon: IconName; strong: string; soft: string; ink: string; badge?: string }) {
  return (
    <LinkPress href={href} accessibilityLabel={[title, subtitle, badge].filter(Boolean).join(". ")} style={[s2.tile, { backgroundColor: soft, borderColor: strong }]}>
      <View style={[s2.tileIcon, { backgroundColor: strong }]}><Ionicons name={icon} size={22} color="#fff" /></View>
      <Text style={[s2.tileTitle, { color: ink }]} numberOfLines={2}>{title}</Text>
      {subtitle ? <Text style={s2.tileSub} numberOfLines={2}>{subtitle}</Text> : null}
      {badge ? <SoonBadge label={badge} /> : null}
    </LinkPress>
  );
}

/** Small pill that opens something (chapter chips: Notes / Quiz / SAQ-LAQ / Video). Disabled chips show "soon". */
export function Chip({ label, onPress, active = true, color = colors.forest, soft = colors.forestSoft }: { label: string; onPress?: () => void; active?: boolean; color?: string; soft?: string }) {
  return (
    <Pressable
      onPress={onPress}
      accessibilityRole="button"
      accessibilityState={{ disabled: !active }}
      style={({ pressed }) => [s2.chip, active ? { borderColor: color, backgroundColor: soft } : s2.chipOff, pressed && { opacity: 0.8 }]}
    >
      <Text style={[s2.chipText, { color: active ? color : colors.muted }]}>{label}</Text>
    </Pressable>
  );
}

const s2 = StyleSheet.create({
  soon: { alignItems: "center", gap: space(2), padding: space(6), backgroundColor: colors.card, borderRadius: radius, borderWidth: 1, borderColor: colors.line, borderStyle: "dashed" },
  soonIcon: { width: 60, height: 60, borderRadius: 30, backgroundColor: colors.turmericSoft, alignItems: "center", justifyContent: "center" },
  soonBadge: { alignSelf: "flex-start", fontSize: 11, fontWeight: "700", color: colors.turmericText, backgroundColor: colors.turmericSoft, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, overflow: "hidden" },
  tile: { width: "47%", flexGrow: 1, minHeight: 122, borderRadius: radius, borderWidth: 1, padding: space(3), gap: 6 },
  tileIcon: { width: 38, height: 38, borderRadius: 12, alignItems: "center", justifyContent: "center" },
  tileTitle: { fontSize: 16, fontWeight: "700" },
  tileSub: { fontSize: 12.5, lineHeight: 18, color: colors.muted },
  chip: { borderWidth: 1, borderRadius: 999, paddingHorizontal: 11, paddingVertical: 5, minHeight: 32, justifyContent: "center" },
  chipOff: { borderColor: colors.line, backgroundColor: colors.paper, borderStyle: "dashed" },
  chipText: { fontSize: 13, fontWeight: "600" },
});
