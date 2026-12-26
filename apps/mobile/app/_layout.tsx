import { useEffect } from "react";
import * as SystemUI from "expo-system-ui";
import { Pressable, Text, View } from "react-native";
import { Stack, type ErrorBoundaryProps } from "expo-router";
import { StatusBar } from "expo-status-bar";
import { SafeAreaProvider } from "react-native-safe-area-context";
import { NotificationsBridge } from "../src/components/notifications-bridge";
import { AppProviders, useApp } from "../src/providers";
import { installGlobalErrorHandler, reportError } from "../src/report-error";
import { ThemeProvider, useColors, useScheme } from "../src/theme";

installGlobalErrorHandler();

/** Screen-level crash fallback (expo-router): report, then offer a retry. */
export function ErrorBoundary({ error, retry }: ErrorBoundaryProps) {  const colors = useColors();

  useEffect(() => reportError(error, { fatal: true }), [error]);
  return (
    <View style={{ flex: 1, alignItems: "center", justifyContent: "center", padding: 24, backgroundColor: colors.paper }}>
      <Text style={{ fontSize: 18, fontWeight: "700", color: colors.forest, textAlign: "center" }}>कुछ गड़बड़ हुई · Something went wrong</Text>
      <Text style={{ marginTop: 8, textAlign: "center" }}>This error has been reported automatically.</Text>
      <Pressable onPress={() => void retry()} accessibilityRole="button" style={{ marginTop: 16, paddingVertical: 10, paddingHorizontal: 20, borderRadius: 8, backgroundColor: colors.forestFill }}>
        <Text style={{ color: colors.onForest, fontWeight: "700" }}>फिर प्रयास करें · Try again</Text>
      </Pressable>
    </View>
  );
}

function RootStack() {  const colors = useColors();

  const { t } = useApp();
  return (
    <Stack
      screenOptions={{
        headerStyle: { backgroundColor: colors.paper },
        headerTintColor: colors.forest,
        headerTitleStyle: { fontWeight: "700" },
        headerShadowVisible: false,
        contentStyle: { backgroundColor: colors.paper },
      }}
    >
      <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
      <Stack.Screen name="mock" options={{ title: t("mock_test") }} />
      <Stack.Screen name="daily-quiz" options={{ title: t("daily_quiz") }} />
      <Stack.Screen name="daily-shloka" options={{ title: t("daily_shloka") }} />
      <Stack.Screen name="saved" options={{ title: t("saved_title") }} />
      <Stack.Screen name="exams/index" options={{ title: t("exams_title") }} />
      <Stack.Screen name="exam-countdown" options={{ title: t("exam_title") }} />
      <Stack.Screen name="exams/aiapget" options={{ title: t("aiapget_prep") }} />
      <Stack.Screen name="tools/index" options={{ title: t("tools_title") }} />
      <Stack.Screen name="community/index" options={{ title: t("community_title") }} />
      <Stack.Screen name="news/index" options={{ title: t("news_title") }} />
      <Stack.Screen name="coming-soon" options={{ title: t("coming_soon") }} />
      <Stack.Screen name="flashcards" options={{ title: t("flashcards_title") }} />
      <Stack.Screen name="dravya/index" options={{ title: t("dravya_title") }} />
      <Stack.Screen name="dravya/[id]" options={{ title: t("dravya_title") }} />
      <Stack.Screen name="dravya/compare" options={{ title: t("dravya_compare_title") }} />
      <Stack.Screen name="bookmarks" options={{ title: t("nav_bookmarks") }} />
      <Stack.Screen name="notes" options={{ title: t("nav_notes") }} />
      <Stack.Screen name="sign-in" options={{ title: t("sign_in") }} />
      <Stack.Screen name="reset-password" options={{ title: t("reset_title") }} />
      <Stack.Screen name="auth/callback" options={{ title: t("sign_in") }} />
      <Stack.Screen name="delete-account" options={{ title: t("delete_account") }} />
      <Stack.Screen name="feedback" options={{ title: t("feedback_title"), presentation: "modal" }} />
      <Stack.Screen name="notifications" options={{ title: t("notifications_title") }} />
      <Stack.Screen name="search" options={{ title: t("search_title") }} />
    </Stack>
  );
}

/**
 * The chrome follows the scheme: the status bar icons flip, and the window background (which the Android
 * navigation bar sits over) is painted with the page paper, so neither strip stays white in dark mode.
 */
function ThemedShell() {
  const scheme = useScheme();
  const colors = useColors();
  useEffect(() => {
    void SystemUI.setBackgroundColorAsync(colors.paper).catch(() => undefined);
  }, [colors.paper]);
  return (
    <>
      <StatusBar style={scheme === "dark" ? "light" : "dark"} />
      <RootStack />
      <NotificationsBridge />
    </>
  );
}

export default function RootLayout() {
  return (
    <SafeAreaProvider>
      <ThemeProvider>
        <AppProviders>
          <ThemedShell />
        </AppProviders>
      </ThemeProvider>
    </SafeAreaProvider>
  );
}
