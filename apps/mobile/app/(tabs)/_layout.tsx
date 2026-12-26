import Ionicons from "@expo/vector-icons/Ionicons";
import { router, Tabs } from "expo-router";
import type { ComponentProps } from "react";
import { Pressable, Text, View, type ColorValue } from "react-native";
import { KoshaMark } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { useTheme } from "../../src/theme-mode";

type Icon = ComponentProps<typeof Ionicons>["name"];
const icon = (name: Icon, focusedName: Icon) =>
  function TabIcon({ color, size, focused }: { color: ColorValue; size: number; focused: boolean }) {
    return <Ionicons name={focused ? focusedName : name} color={color as string} size={size} />;
  };

function Brand() {
  const { colors } = useTheme();
  return (
    <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
      <KoshaMark size={24} />
      <Text style={{ fontSize: 19, fontWeight: "700", color: colors.forest }}>AaptaKosha</Text>
    </View>
  );
}

/** Five tabs: Home · Samhita · Curriculum · Practice · Me (route names bams/profile kept so old links work). Everything else opens as a stack screen. */
export default function TabsLayout() {
  const { t } = useApp();
  const { colors } = useTheme();
  return (
    <Tabs
      screenOptions={{
        tabBarActiveTintColor: colors.forest,
        tabBarInactiveTintColor: colors.muted,
        tabBarStyle: { backgroundColor: colors.card, borderTopColor: colors.line },
        tabBarLabelStyle: { fontWeight: "600" },
        headerStyle: { backgroundColor: colors.paper },
        headerShadowVisible: false,
        headerTintColor: colors.forest,
        headerTitleStyle: { fontWeight: "700" },
        headerRight: () => (
          <Pressable onPress={() => router.push("/search")} accessibilityRole="button" accessibilityLabel={t("search")} hitSlop={10} style={{ paddingHorizontal: 16 }}>
            <Ionicons name="search-outline" size={22} color={colors.forest} />
          </Pressable>
        ),
      }}
    >
      <Tabs.Screen name="index" options={{ title: t("nav_home"), headerTitle: () => <Brand />, tabBarIcon: icon("home-outline", "home") }} />
      <Tabs.Screen name="samhita" options={{ title: t("nav_samhita"), headerTitle: t("samhita_library"), tabBarIcon: icon("library-outline", "library") }} />
      <Tabs.Screen name="bams" options={{ title: t("nav_curriculum"), headerTitle: t("nav_curriculum"), tabBarIcon: icon("school-outline", "school") }} />
      <Tabs.Screen name="practice" options={{ title: t("nav_practice"), tabBarIcon: icon("checkmark-circle-outline", "checkmark-circle") }} />
      <Tabs.Screen name="profile" options={{ title: t("nav_me"), tabBarIcon: icon("person-circle-outline", "person-circle") }} />
    </Tabs>
  );
}
