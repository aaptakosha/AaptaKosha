import { Link, type Href } from "expo-router";
import type { ReactNode } from "react";
import { ActivityIndicator, Pressable, ScrollView, StyleSheet, Text, View, type ScrollViewProps, type StyleProp, type TextStyle, type ViewStyle } from "react-native";
import { colors, radius, space } from "../theme";

export function Screen({ children, scroll = true, scrollProps }: { children: ReactNode; scroll?: boolean; scrollProps?: ScrollViewProps }) {
  if (!scroll) return <View style={s.screen}>{children}</View>;
  return (
    <ScrollView style={s.screen} contentContainerStyle={s.screenContent} keyboardShouldPersistTaps="handled" {...scrollProps}>
      {children}
    </ScrollView>
  );
}

export function Card({ children, style }: { children: ReactNode; style?: StyleProp<ViewStyle> }) {
  return <View style={[s.card, style]}>{children}</View>;
}

export function H1({ children }: { children: ReactNode }) {
  return <Text style={s.h1}>{children}</Text>;
}
export function H2({ children }: { children: ReactNode }) {
  return <Text style={s.h2}>{children}</Text>;
}
export function P({ children, muted, small, style }: { children: ReactNode; muted?: boolean; small?: boolean; style?: StyleProp<TextStyle> }) {
  return <Text style={[s.p, muted && s.muted, small && s.small, style]}>{children}</Text>;
}
export function Eyebrow({ children }: { children: ReactNode }) {
  return <Text style={s.eyebrow}>{children}</Text>;
}
export function Sanskrit({ children, large }: { children: ReactNode; large?: boolean }) {
  return <Text style={[s.sanskrit, large && { fontSize: 21, lineHeight: 36 }]} selectable>{children}</Text>;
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

export function LinkRow({ href, title, subtitle, right }: { href: Href; title: string; subtitle?: string; right?: string }) {
  return (
    <Link href={href} asChild>
      <Pressable style={({ pressed }) => [s.row, pressed && { backgroundColor: colors.forestSoft }]} accessibilityRole="link">
        <View style={{ flex: 1 }}>
          <Text style={s.rowTitle}>{title}</Text>
          {subtitle ? <Text style={[s.small, s.muted]}>{subtitle}</Text> : null}
        </View>
        {right ? <Text style={[s.small, s.muted]}>{right}</Text> : null}
        <Text style={s.chev}>›</Text>
      </Pressable>
    </Link>
  );
}

export function Pill({ text, warn }: { text: string; warn?: boolean }) {
  return <Text style={[s.pill, warn && { backgroundColor: colors.turmericSoft, color: "#8a5a13" }]}>{text}</Text>;
}

export function Notice({ children }: { children: ReactNode }) {
  return <View style={s.notice}>{typeof children === "string" ? <Text style={s.p}>{children}</Text> : children}</View>;
}

export function ProgressBar({ percent }: { percent: number }) {
  return (
    <View style={s.track}>
      <View style={[s.fill, { width: `${Math.max(0, Math.min(100, percent))}%` }]} />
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
  eyebrow: { fontSize: 12, fontWeight: "700", color: colors.turmeric, letterSpacing: 0.6, textTransform: "uppercase" },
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
