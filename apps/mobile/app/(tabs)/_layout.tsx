import Ionicons from "@expo/vector-icons/Ionicons";
import { Tabs } from "expo-router";
import type { ComponentProps } from "react";
import type { ColorValue } from "react-native";
import { useApp } from "../../src/providers";
import { colors } from "../../src/theme";

type Icon = ComponentProps<typeof Ionicons>["name"];
const icon = (name: Icon) =>
  function TabIcon({ color, size }: { color: ColorValue; size: number }) {
    return <Ionicons name={name} color={color as string} size={size} />;
  };

/** Three tabs: Practice (daily study), Curriculum (Samhita + NCISM), Me (account, progress, saved). */
export default function TabsLayout() {
  const { t } = useApp();
  return (
    <Tabs
      screenOptions={{
        tabBarActiveTintColor: colors.forest,
        tabBarInactiveTintColor: colors.muted,
        tabBarStyle: { backgroundColor: "#fff", borderTopColor: colors.line },
        headerStyle: { backgroundColor: colors.paper },
        headerTintColor: colors.forest,
        headerTitleStyle: { fontWeight: "700" },
      }}
    >
      <Tabs.Screen name="index" options={{ title: t("nav_practice"), headerTitle: t("app_name"), tabBarIcon: icon("checkmark-circle-outline") }} />
      <Tabs.Screen name="curriculum" options={{ title: t("nav_curriculum"), tabBarIcon: icon("book-outline") }} />
      <Tabs.Screen name="me" options={{ title: t("nav_me"), tabBarIcon: icon("person-circle-outline") }} />
    </Tabs>
  );
}
