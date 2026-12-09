/** Review badge (audit C1): a calm status pill; tap it to show what the label means. */
import { useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import type { ReviewBadge as Badge } from "@aaptakosha/core";
import { useApp } from "../providers";
import { colors } from "../theme";

export function ReviewBadge({ badge, count }: { badge: Badge; count?: number }) {
  const { t } = useApp();
  const [open, setOpen] = useState(false);
  const warn = badge.tone === "warn";
  const label = `${count != null ? `${count} ` : ""}${t(badge.label)}`;
  return (
    <View style={st.wrap}>
      <Pressable onPress={() => setOpen((o) => !o)} accessibilityRole="button" accessibilityState={{ expanded: open }} accessibilityHint={t(badge.hint)} hitSlop={6}>
        <Text style={[st.pill, badge.tone === "ok" && st.ok, warn && st.warn]}>{label} ⓘ</Text>
      </Pressable>
      {open ? <Text style={st.hint}>{t(badge.hint)}</Text> : null}
    </View>
  );
}

const st = StyleSheet.create({
  wrap: { alignSelf: "flex-start", maxWidth: "100%" },
  pill: { fontSize: 12, paddingHorizontal: 8, paddingVertical: 2, borderRadius: 999, borderWidth: 1, borderColor: "#e2d6bb", color: colors.muted, overflow: "hidden" },
  ok: { color: colors.forest },
  warn: { color: colors.turmericText, backgroundColor: colors.turmericSoft },
  hint: { fontSize: 13, color: colors.muted, marginTop: 4, lineHeight: 18 },
});
