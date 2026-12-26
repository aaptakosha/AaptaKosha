import { useEffect, useState, type ReactNode } from "react";
import * as SystemUI from "expo-system-ui";
import { ActivityIndicator, Pressable, StyleSheet, Text, View } from "react-native";
import { router, Stack, usePathname, useRootNavigationState, type ErrorBoundaryProps } from "expo-router";
import { StatusBar } from "expo-status-bar";
import { SafeAreaProvider } from "react-native-safe-area-context";
import { yearAsked } from "@aaptakosha/core";
import { NotificationsBridge } from "../src/components/notifications-bridge";
import { AppProviders, useApp } from "../src/providers";
import { installGlobalErrorHandler, reportError } from "../src/report-error";
import { ThemeProvider, themed, useColors, useScheme, useTheme } from "../src/theme";

installGlobalErrorHandler();

/** Screens a signed-out visitor may see: signing in, and the links that finish a sign-in or a password reset. */
const PUBLIC_ROUTES = ["/sign-in", "/reset-password"];
const isPublicRoute = (path: string) => PUBLIC_ROUTES.includes(path) || path.startsWith("/auth/");

/**
 * How long to wait for the account's first sync before asking for the year. Someone who already
 * answered on another device has the answer on the server; asking them again would be the one
 * thing the picker promises never to do.
 */
const SYNC_GRACE_MS = 2500;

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

/**
 * Every screen needs a signed-in account. This gate holds the navigation in place and sends a
 * signed-out visitor to Sign in, and a signed-in reader who has not answered the year question
 * yet to the picker. Nothing behind it renders for a signed-out visitor: an opaque, themed cover
 * sits over the navigation until the redirect has happened.
 *
 * It sits inside ThemeProvider, so the cover and the sign-in screen it leads to are already
 * painted in the resolved scheme rather than flashing light on a dark device.
 */
function AuthGate({ children }: { children: ReactNode }) {
  const { t, session, authReady, configured, ready, data, sync } = useApp();
  const colors = useColors();
  const st = useSt();
  const path = usePathname() ?? "/";
  const nav = useRootNavigationState();
  const uid = session?.user.id ?? null;
  // The grace period starts when the session appears, not when the app does: a reader who signs in
  // after browsing the sign-in screen still gets the sync a chance to say they already answered.
  const [waited, setWaited] = useState(false);
  useEffect(() => {
    setWaited(false);
    const id = setTimeout(() => setWaited(true), SYNC_GRACE_MS);
    return () => clearTimeout(id);
  }, [uid]);

  const signedIn = !!session;
  const asked = yearAsked(data);
  // synced / error are both settled: either the server answered, or it cannot be reached and the
  // local copy is all there is. Waiting forever offline would lock the app.
  const syncSettled = sync === "synced" || sync === "error";

  const target =
    !configured || !authReady
      ? null
      : !signedIn
        ? isPublicRoute(path)
          ? null
          : "/sign-in"
        : !ready
          ? null
          : !asked
            ? syncSettled || waited
              ? path === "/year-picker"
                ? null
                : "/year-picker"
              : null
            : path === "/year-picker"
              ? "/"
              : null;

  useEffect(() => {
    if (!target || !nav?.key) return;
    router.replace(target);
  }, [target, nav?.key]);

  const checking = configured && authReady && signedIn && (!ready || !(asked || syncSettled || waited));
  const cover = !configured || !authReady || checking || target !== null;

  return (
    <View style={{ flex: 1 }}>
      {children}
      {cover ? (
        <View style={st.cover} accessibilityLiveRegion="polite">
          {!configured ? (
            <>
              <Text style={st.coverTitle}>{t("sign_in_unavailable")}</Text>
              <Text style={st.coverNote}>{t("sign_in_unavailable_note")}</Text>
            </>
          ) : (
            <>
              <ActivityIndicator color={colors.forest} />
              <Text style={st.coverNote}>{t("opening")}</Text>
            </>
          )}
        </View>
      ) : null}
    </View>
  );
}

function RootStack() {
  const colors = useColors();
  const { t } = useApp();
  return (
    <AuthGate>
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
        <Stack.Screen name="year-picker" options={{ headerShown: false, gestureEnabled: false }} />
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
    </AuthGate>
  );
}

/**
 * The chrome follows the scheme: the status bar icons flip, and the window background (which the Android
 * navigation bar sits over) is painted with the page paper, so neither strip stays white in dark mode.
 */
function ThemedShell() {
  const scheme = useScheme();
  const colors = useColors();
  const { ready } = useTheme();
  useEffect(() => {
    void SystemUI.setBackgroundColorAsync(colors.paper).catch(() => undefined);
  }, [colors.paper]);
  // Theme resolves before auth: until the stored choice is read, show a blank in the paper colour,
  // never a white frame that would flip a moment later.
  if (!ready) {
    return <View style={{ flex: 1, backgroundColor: colors.paper }} />;
  }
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

const useSt = themed((colors) => StyleSheet.create({
  cover: {
    ...StyleSheet.absoluteFill,
    alignItems: "center",
    justifyContent: "center",
    gap: 12,
    padding: 32,
    backgroundColor: colors.paper,
  },
  coverTitle: { fontSize: 18, fontWeight: "700", color: colors.forest, textAlign: "center" },
  coverNote: { fontSize: 14, lineHeight: 22, color: colors.muted, textAlign: "center" },
}));
