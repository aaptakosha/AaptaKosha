/**
 * Notifications on Android (expo-notifications):
 * - on the first launch the app asks once for notification permission (reminders default ON);
 * - push: after sign-in the app asks for permission (Android 13+ POST_NOTIFICATIONS), gets this
 *   device's Expo push token and registers it in public.push_tokens; the token row is removed on
 *   sign-out and goes with the account on deletion;
 * - a welcome notification right after a new account's first sign-in;
 * - local study reminders (shloka of the day, streak, flashcards due) planned by core planReminders;
 * - every notification carries data.url = "aaptakosha://<path>", opened on tap.
 */
import AsyncStorage from "@react-native-async-storage/async-storage";
import Constants from "expo-constants";
import * as Device from "expo-device";
import * as Notifications from "expo-notifications";
import { Platform } from "react-native";
import { dayKey, parseReminderSettings, pickDailyShloka, planReminders, REMINDER_PATHS, REMINDERS_KEY, type Locale, type ReminderSettings, type UserData } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { supabase } from "./supabase";

export const SCHEME = "aaptakosha://";
const TOKEN_KEY = "aaptakosha:push-token";
const ASKED_KEY = "aaptakosha:notif-asked";
const WELCOMED_KEY = (uid: string) => `aaptakosha:welcomed:${uid}`;
const REMINDER_CHANNEL = "reminders";

Notifications.setNotificationHandler({
  handleNotification: async () => ({ shouldShowBanner: true, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false }),
});

let channelsReady: Promise<void> | null = null;
function ensureChannels(): Promise<void> {
  if (Platform.OS !== "android") return Promise.resolve();
  channelsReady ??= Promise.all([
    // "default" receives remote pushes sent without a channel.
    Notifications.setNotificationChannelAsync("default", { name: "AaptaKosha", importance: Notifications.AndroidImportance.DEFAULT }),
    Notifications.setNotificationChannelAsync(REMINDER_CHANNEL, { name: "Study reminders", importance: Notifications.AndroidImportance.DEFAULT }),
  ]).then(() => undefined);
  return channelsReady;
}

export async function permissionStatus(): Promise<"granted" | "denied" | "undetermined"> {
  const p = await Notifications.getPermissionsAsync();
  return p.granted ? "granted" : p.canAskAgain ? "undetermined" : "denied";
}

/** Ask once (the system shows its dialog only while it may still ask). */
export async function ensurePermission(): Promise<boolean> {
  await ensureChannels();
  const cur = await Notifications.getPermissionsAsync();
  if (cur.granted) return true;
  if (!cur.canAskAgain) return false;
  return (await Notifications.requestPermissionsAsync()).granted;
}

/**
 * First launch (signed in or not): ask for notification permission once, so the study reminders
 * (on by default) can be shown. Later launches never ask again; the Notifications screen offers
 * the phone's settings if the learner said no. Returns whether permission is granted.
 */
export async function askOnFirstLaunch(): Promise<boolean> {
  const asked = await AsyncStorage.getItem(ASKED_KEY).catch(() => "1");
  if (asked) return (await Notifications.getPermissionsAsync()).granted;
  await AsyncStorage.setItem(ASKED_KEY, "1").catch(() => undefined);
  return ensurePermission();
}

/** Get this device's Expo push token and register it for the signed-in learner. Quietly does nothing on emulators or without permission. */
export async function registerPushToken(): Promise<void> {
  if (!supabase || !Device.isDevice) return;
  if (!(await ensurePermission())) return;
  const projectId = (Constants.expoConfig?.extra as { eas?: { projectId?: string } } | undefined)?.eas?.projectId ?? Constants.easConfig?.projectId;
  try {
    const { data: token } = await Notifications.getExpoPushTokenAsync(projectId ? { projectId } : undefined);
    const { error } = await supabase.rpc("register_push_token", { p_token: token, p_platform: Platform.OS === "ios" ? "ios" : "android" });
    if (error) throw error;
    await AsyncStorage.setItem(TOKEN_KEY, token);
  } catch (e) {
    console.warn("push token registration failed", e);
  }
}

/** Remove this device's token row (call while still signed in, before sign-out or account deletion). */
export async function unregisterPushToken(): Promise<void> {
  const token = await AsyncStorage.getItem(TOKEN_KEY).catch(() => null);
  if (!token) return;
  try {
    if (supabase) await supabase.from("push_tokens").delete().eq("token", token);
  } catch (e) {
    console.warn("push token removal failed", e);
  }
  await AsyncStorage.removeItem(TOKEN_KEY).catch(() => undefined);
}

/** A welcome notification the first time a new account (created in the last 30 minutes) signs in on this device. */
export async function welcomeIfNew(user: { id: string; created_at?: string }, locale: Locale): Promise<void> {
  const created = user.created_at ? Date.parse(user.created_at) : NaN;
  if (!Number.isFinite(created) || Date.now() - created > 30 * 60_000) return;
  if (await AsyncStorage.getItem(WELCOMED_KEY(user.id))) return;
  await AsyncStorage.setItem(WELCOMED_KEY(user.id), "1");
  if (!(await ensurePermission())) return;
  const hi = locale === "hi";
  await Notifications.scheduleNotificationAsync({
    content: {
      title: hi ? "आप्तकोश में स्वागत है 🙏" : "Welcome to AaptaKosha 🙏",
      body: hi ? "आपकी प्रगति अब फ़ोन और वेब पर सिंक होगी। आज का श्लोक पढ़कर शुरुआत करें।" : "Your progress now syncs across phone and web. Start with today's shloka.",
      data: { url: `${SCHEME}daily-shloka` },
    },
    trigger: null,
  });
}

export async function loadReminderSettings(): Promise<ReminderSettings> {
  return parseReminderSettings(await AsyncStorage.getItem(REMINDERS_KEY).catch(() => null));
}
export async function saveReminderSettings(s: ReminderSettings): Promise<void> {
  await AsyncStorage.setItem(REMINDERS_KEY, JSON.stringify(s));
}

const firstLine = (s: string) => (s.split(/\n|।/)[0] ?? s).trim().slice(0, 120);

/**
 * Replace every scheduled study reminder with a fresh plan for the next 7 days.
 * Does nothing without notification permission.
 */
export async function rescheduleReminders(data: UserData, locale: Locale, settings?: ReminderSettings): Promise<void> {
  if (!(await Notifications.getPermissionsAsync()).granted) return;
  await ensureChannels();
  const s = settings ?? (await loadReminderSettings());
  const now = new Date();
  const plan = planReminders({
    settings: s,
    now,
    studiedToday: Boolean(data.study_days[dayKey(now)]),
    cardDueAt: Object.values(data.cards).flatMap((c) => (c?.due_at ? [c.due_at] : [])),
  });
  const hi = locale === "hi";
  const daily = plan.some((p) => p.kind === "shloka") ? await content.dailySet().catch(() => null) : null;
  await Notifications.cancelAllScheduledNotificationsAsync();
  for (const p of plan) {
    let title: string;
    let body: string;
    if (p.kind === "shloka") {
      title = hi ? "आज का श्लोक" : "Today's shloka";
      body = hi ? "एक श्लोक, उसका अनुवाद और व्याख्या — दो मिनट में।" : "One verse with its translation and explanation, in two minutes.";
      if (daily) {
        const pick = pickDailyShloka(daily, p.day);
        const found = await content.verse(pick.chapter_id, pick.verse_id).catch(() => undefined);
        if (found?.verse.sanskrit) body = firstLine(found.verse.sanskrit);
      }
    } else if (p.kind === "streak") {
      title = hi ? "आज की पढ़ाई बाकी है" : "Keep your streak going";
      body = hi ? "आज एक अध्याय, MCQ या फ़्लैशकार्ड — लगातार दिन बने रहेंगे।" : "Read a few shlokas, try an MCQ or review cards to keep your streak.";
    } else {
      title = hi ? "फ़्लैशकार्ड दोहराने का समय" : "Flashcards due";
      body = hi ? `${p.count} कार्ड दोहराने हैं।` : `${p.count} card${p.count === 1 ? "" : "s"} ready to review.`;
    }
    await Notifications.scheduleNotificationAsync({
      identifier: `ak-${p.kind}-${p.day}`,
      content: { title, body, data: { url: `${SCHEME}${REMINDER_PATHS[p.kind].replace(/^\//, "")}` } },
      trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: p.at, channelId: REMINDER_CHANNEL },
    });
  }
}

/** App path for a notification's data.url ("aaptakosha://flashcards" → "/flashcards"), or undefined. */
export function pathFromNotification(n: Notifications.Notification): string | undefined {
  const url = (n.request.content.data as { url?: unknown } | undefined)?.url;
  if (typeof url !== "string") return undefined;
  if (url.startsWith(SCHEME)) return `/${url.slice(SCHEME.length)}`.replace(/^\/+/, "/");
  if (url.startsWith("/")) return url;
  return undefined;
}
