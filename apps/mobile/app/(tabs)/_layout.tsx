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
      <Tabs.Screen name="index" options={{ title: t("nav_home"), headerTitle: t("app_name"), tabBarIcon: icon("home-outline") }} />
      <Tabs.Screen name="samhita" options={{ title: t("nav_samhita"), tabBarIcon: icon("book-outline") }} />
      <Tabs.Screen name="practice" options={{ title: t("nav_practice"), tabBarIcon: icon("checkmark-circle-outline") }} />
      <Tabs.Screen name="curriculum" options={{ title: t("nav_curriculum"), tabBarIcon: icon("school-outline") }} />
      <Tabs.Screen name="me" options={{ title: t("nav_me"), tabBarIcon: icon("person-circle-outline") }} />
    </Tabs>
  );
}
