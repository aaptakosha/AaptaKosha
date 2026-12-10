/**
 * Keeps notifications in step with the app: asks for permission once on the first launch, registers the push token after sign-in (and sends the
 * welcome notification for a new account), re-plans study reminders when today's study, card due
 * dates, language or settings change and when the app comes back to the foreground, and opens the
 * screen a tapped notification points to.
 */
import * as Notifications from "expo-notifications";
import { router } from "expo-router";
import { useEffect, useMemo, useRef } from "react";
import { AppState } from "react-native";
import { dayKey, hashString } from "@aaptakosha/core";
import { askOnFirstLaunch, pathFromNotification, registerPushToken, rescheduleReminders, welcomeIfNew } from "../notifications";
import { useApp } from "../providers";

const listeners = new Set<() => void>();
/** Call after changing reminder settings so the plan is rebuilt now. */
export function remindersChanged(): void {
  listeners.forEach((l) => l());
}

export function NotificationsBridge() {
  const { session, data, ready, locale } = useApp();
  const uid = session?.user.id;
  const latest = useRef({ data, locale });
  useEffect(() => {
    latest.current = { data, locale };
  }, [data, locale]);

  // First launch: ask once (reminders are on by default), then plan them.
  useEffect(() => {
    if (!ready) return;
    const t = setTimeout(() => {
      void askOnFirstLaunch()
        .then((granted) => (granted ? rescheduleReminders(latest.current.data, latest.current.locale) : undefined))
        .catch((e: unknown) => console.warn("notification permission", e));
    }, 800);
    return () => clearTimeout(t);
  }, [ready]);

  // After sign-in: permission → push token → welcome (new accounts) → reminders.
  useEffect(() => {
    if (!session) return;
    const user = session.user;
    void (async () => {
      await registerPushToken();
      await welcomeIfNew(user, latest.current.locale);
      await rescheduleReminders(latest.current.data, latest.current.locale);
    })();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [uid]);

  // Re-plan reminders when what they depend on changes.
  const studiedToday = Boolean(data.study_days[dayKey()]);
  const cardsSig = useMemo(() => hashString(Object.values(data.cards).map((c) => c?.due_at ?? "").sort().join("|")), [data.cards]);
  useEffect(() => {
    if (!ready) return;
    const t = setTimeout(() => void rescheduleReminders(latest.current.data, latest.current.locale).catch((e: unknown) => console.warn("reminders", e)), 1500);
    return () => clearTimeout(t);
  }, [ready, studiedToday, cardsSig, locale]);
  useEffect(() => {
    const run = () => void rescheduleReminders(latest.current.data, latest.current.locale).catch(() => undefined);
    listeners.add(run);
    const sub = AppState.addEventListener("change", (s) => s === "active" && run());
    return () => {
      listeners.delete(run);
      sub.remove();
    };
  }, []);

  // Tap → deep link (cold start and while running).
  useEffect(() => {
    const open = (r: Notifications.NotificationResponse | null) => {
      const path = r ? pathFromNotification(r.notification) : undefined;
      // Next tick, so the navigator is mounted on a cold start.
      if (path) setTimeout(() => router.push(path as never), 0);
    };
    const last = Notifications.getLastNotificationResponse();
    if (last) {
      open(last);
      Notifications.clearLastNotificationResponse();
    }
    const sub = Notifications.addNotificationResponseReceivedListener(open);
    return () => sub.remove();
  }, []);

  return null;
}
