import { Stack } from "expo-router";
import { StatusBar } from "expo-status-bar";
import { SafeAreaProvider } from "react-native-safe-area-context";
import { AppProviders, useApp } from "../src/providers";
import { colors } from "../src/theme";

function RootStack() {
  const { t } = useApp();
  return (
    <Stack
      screenOptions={{
        headerStyle: { backgroundColor: colors.paper },
        headerTintColor: colors.forest,
        headerTitleStyle: { fontWeight: "700" },
        contentStyle: { backgroundColor: colors.paper },
      }}
    >
      <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
      <Stack.Screen name="mock" options={{ title: t("mock_test") }} />
      <Stack.Screen name="flashcards" options={{ title: t("flashcards_title") }} />
      <Stack.Screen name="dravya" options={{ title: t("dravya_title") }} />
      <Stack.Screen name="bookmarks" options={{ title: t("nav_bookmarks") }} />
      <Stack.Screen name="notes" options={{ title: t("nav_notes") }} />
      <Stack.Screen name="sign-in" options={{ title: t("sign_in") }} />
      <Stack.Screen name="reset-password" options={{ title: t("reset_title") }} />
      <Stack.Screen name="auth/callback" options={{ title: t("sign_in") }} />
      <Stack.Screen name="delete-account" options={{ title: t("delete_account") }} />
      <Stack.Screen name="feedback" options={{ title: t("feedback_title"), presentation: "modal" }} />
    </Stack>
  );
}

export default function RootLayout() {
  return (
    <SafeAreaProvider>
      <AppProviders>
        <StatusBar style="dark" />
        <RootStack />
      </AppProviders>
    </SafeAreaProvider>
  );
}
