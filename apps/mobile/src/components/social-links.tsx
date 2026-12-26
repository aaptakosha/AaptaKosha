/**
 * "Follow AaptaKosha" row for Me: the four official profiles, same handles and order as
 * apps/web/lib/site.ts (which also feeds the website footer and its JSON-LD sameAs).
 * Quiet by design: muted glyphs in card-coloured circles, no brand colours, 44x44 targets.
 */
import FontAwesome5 from "@expo/vector-icons/FontAwesome5";
import Ionicons from "@expo/vector-icons/Ionicons";
import * as WebBrowser from "expo-web-browser";
import type { ComponentProps } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";
import { useApp } from "../providers";
import { SOCIAL_LINKS, type SocialPlatform } from "../site";
import { useColors, themed } from "../theme";

/** Ionicons has no Telegram logo, so that one comes from FontAwesome5 (already installed, brand set). */
const IONICONS: Record<Exclude<SocialPlatform, "telegram">, ComponentProps<typeof Ionicons>["name"]> = {
  facebook: "logo-facebook",
  instagram: "logo-instagram",
  youtube: "logo-youtube",
};

export function SocialLinks() {  const colors = useColors();
  const s = useS();

  const { t } = useApp();
  return (
    <View style={s.wrap}>
      <Text style={s.label}>{t("follow_us")}</Text>
      <View style={s.row}>
        {SOCIAL_LINKS.map((link) => (
          <Pressable
            key={link.platform}
            accessibilityRole="link"
            accessibilityLabel={`${t("app_name")} — ${link.name}`}
            accessibilityHint={t("opens_new_tab")}
            onPress={() => void WebBrowser.openBrowserAsync(link.href).catch(() => {})}
            style={({ pressed }) => [s.btn, pressed && { backgroundColor: colors.forestSoft }]}
          >
            {link.platform === "telegram" ? (
              <FontAwesome5 name="telegram" brand size={18} color={colors.muted} />
            ) : (
              <Ionicons name={IONICONS[link.platform]} size={18} color={colors.muted} />
            )}
          </Pressable>
        ))}
      </View>
    </View>
  );
}

const useS = themed((colors) => StyleSheet.create({
  wrap: { gap: 6 },
  label: { fontSize: 13, fontWeight: "600", color: colors.muted },
  row: { flexDirection: "row", gap: 10 },
  btn: { width: 44, height: 44, borderRadius: 999, borderWidth: 1, borderColor: colors.line, backgroundColor: colors.card, alignItems: "center", justifyContent: "center" },
}));
