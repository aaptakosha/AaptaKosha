/** Me → Notifications: study reminders (on by default) with their times, saved on this device; a card to fix permission shows only while notifications are not allowed. */
import { useEffect, useState } from "react";
import { AppState, Linking, Pressable, StyleSheet, Switch, Text, View } from "react-native";
import { formatReminderTime, REMINDER_KINDS, type ReminderKind, type ReminderSettings } from "@aaptakosha/core";
import { remindersChanged } from "../src/components/notifications-bridge";
import { Button, Card, Loading, Notice, P, Screen } from "../src/components/ui";
import { ensurePermission, loadReminderSettings, permissionStatus, saveReminderSettings } from "../src/notifications";
import { useApp } from "../src/providers";
import { useColors, themed } from "../src/theme";

const LABEL: Record<ReminderKind, { en: string; hi: string; subEn: string; subHi: string }> = {
  shloka: { en: "Shloka of the day", hi: "आज का श्लोक", subEn: "Every day, with the day's verse", subHi: "हर दिन, उस दिन के श्लोक के साथ" },
  streak: { en: "Streak reminder", hi: "लगातार दिन रिमाइंडर", subEn: "Only on days you haven't studied yet", subHi: "केवल उन दिनों जब अभी पढ़ाई नहीं हुई" },
  cards: { en: "Flashcards due", hi: "बकाया फ़्लैशकार्ड", subEn: "Only when cards are due for review", subHi: "केवल जब कार्ड दोहराने हों" },
};

export default function NotificationsScreen() {  const colors = useColors();
  const st = useSt();

  const { locale } = useApp();
  const hi = locale === "hi";
  const [settings, setSettings] = useState<ReminderSettings | null>(null);
  const [perm, setPerm] = useState<"granted" | "denied" | "undetermined" | null>(null);

  useEffect(() => {
    void loadReminderSettings().then(setSettings);
    const check = () => void permissionStatus().then(setPerm);
    check();
    const sub = AppState.addEventListener("change", (s) => s === "active" && check());
    return () => sub.remove();
  }, []);

  if (!settings || !perm) return <Loading />;

  const change = (kind: ReminderKind, patch: Partial<ReminderSettings[ReminderKind]>) => {
    const next = { ...settings, [kind]: { ...settings[kind], ...patch } };
    setSettings(next);
    void saveReminderSettings(next).then(remindersChanged);
  };
  const shift = (kind: ReminderKind, minutes: number) => {
    const r = settings[kind];
    const total = (((r.hour * 60 + r.minute + minutes) % 1440) + 1440) % 1440;
    change(kind, { hour: Math.floor(total / 60), minute: total % 60 });
  };

  return (
    <Screen>
      {perm !== "granted" ? (
        <Card style={{ borderLeftWidth: 4, borderLeftColor: colors.turmeric }}>
          <P>{hi ? "सूचनाएँ बंद हैं, इसलिए रिमाइंडर नहीं दिखेंगे।" : "Notifications are off, so reminders can't be shown."}</P>
          <P small muted>{hi ? "फ़ोन की सेटिंग में आप्तकोश के लिए सूचनाएँ चालू करें।" : "Turn on notifications for AaptaKosha in your phone's settings."}</P>
          {perm === "undetermined" ? (
            <Button title={hi ? "सूचनाएँ चालू करें" : "Allow notifications"} onPress={() => void ensurePermission().then(async (ok) => { setPerm(await permissionStatus()); if (ok) remindersChanged(); })} />
          ) : null}
          <Button variant="ghost" title={hi ? "फ़ोन सेटिंग खोलें" : "Open phone settings"} onPress={() => void Linking.openSettings()} />
        </Card>
      ) : null}

      {REMINDER_KINDS.map((k) => {
        const r = settings[k];
        const l = LABEL[k];
        return (
          <Card key={k}>
            <View style={st.row}>
              <View style={{ flex: 1 }}>
                <Text style={st.title}>{hi ? l.hi : l.en}</Text>
                <P small muted>{hi ? l.subHi : l.subEn}</P>
              </View>
              <Switch value={r.on} onValueChange={(on) => change(k, { on })} accessibilityLabel={hi ? l.hi : l.en} trackColor={{ true: colors.forest, false: colors.line }} thumbColor={colors.onForest} />
            </View>
            {r.on ? (
              <View style={st.row} accessibilityRole="adjustable" accessibilityLabel={`${hi ? "समय" : "Time"}, ${hi ? l.hi : l.en}`} accessibilityValue={{ text: formatReminderTime(r) }} accessibilityActions={[{ name: "increment" }, { name: "decrement" }]} onAccessibilityAction={(e) => shift(k, e.nativeEvent.actionName === "increment" ? 15 : -15)}>
                <Text style={st.label}>{hi ? "समय" : "Time"}</Text>
                <View style={st.time}>
                  <Step label="−1h" onPress={() => shift(k, -60)} />
                  <Step label="−15" onPress={() => shift(k, -15)} />
                  <Text style={st.clock}>{formatReminderTime(r)}</Text>
                  <Step label="+15" onPress={() => shift(k, 15)} />
                  <Step label="+1h" onPress={() => shift(k, 60)} />
                </View>
              </View>
            ) : null}
          </Card>
        );
      })}
      <Notice>{hi ? "रिमाइंडर इसी फ़ोन पर बनते हैं; इनके लिए साइन-इन ज़रूरी नहीं।" : "Reminders are made on this phone; they work without signing in."}</Notice>
    </Screen>
  );
}

function Step({ label, onPress }: { label: string; onPress: () => void }) {  const st = useSt();

  return (
    <Pressable onPress={onPress} style={st.step} accessible={false} hitSlop={4}>
      <Text style={st.stepText}>{label}</Text>
    </Pressable>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  row: { flexDirection: "row", alignItems: "center", gap: 10 },
  title: { fontSize: 16, fontWeight: "700", color: colors.ink },
  label: { fontSize: 14, color: colors.muted },
  time: { flex: 1, flexDirection: "row", alignItems: "center", justifyContent: "flex-end", gap: 6 },
  clock: { fontSize: 18, fontWeight: "700", color: colors.forest, minWidth: 58, textAlign: "center", fontVariant: ["tabular-nums"] },
  step: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 8, paddingVertical: 6, backgroundColor: colors.fieldBg },
  stepText: { fontSize: 12, color: colors.forest, fontWeight: "600" },
}));
