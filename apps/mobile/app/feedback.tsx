/**
 * Feedback form (opened as a modal from Me and from "Report a mistake" on content).
 * Works signed out (anon insert) and signed in (user_id kept); rows go to
 * public.feedback, which only admins can read (same table as the website).
 */
import { router, Stack, useLocalSearchParams } from "expo-router";
import { useState } from "react";
import { Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { filledTooFast, type MessageKey } from "@aaptakosha/core";
import { Button, Notice, P, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { supabase } from "../src/supabase";
import { useColors, themed } from "../src/theme";

type Kind = "general" | "content_error" | "bug";
const KINDS: { kind: Kind; key: MessageKey }[] = [
  { kind: "general", key: "feedback_kind_general" },
  { kind: "content_error", key: "feedback_kind_content_error" },
  { kind: "bug", key: "feedback_kind_bug" },
];
const MAX_MESSAGE = 2000;
const isKind = (v: unknown): v is Kind => v === "general" || v === "content_error" || v === "bug";

export default function FeedbackScreen() {  const colors = useColors();
  const st = useSt();

  const params = useLocalSearchParams<{ kind?: string; ref?: string }>();
  const { t, session, configured } = useApp();
  const contentRef = params.ref?.slice(0, 200);
  const [kind, setKind] = useState<Kind>(isKind(params.kind) ? params.kind : "general");
  const [rating, setRating] = useState<number | null>(null);
  const [message, setMessage] = useState("");
  const [email, setEmail] = useState(session?.user.email ?? "");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sent, setSent] = useState(false);
  // Minimum fill time (spam guard, same as the website): a form sent within seconds of opening gets a quiet fake success.
  const [openedAt] = useState(() => Date.now());

  const submit = async () => {
    const body = message.trim();
    if (!body) return;
    if (filledTooFast(openedAt)) {
      setSent(true);
      return;
    }
    if (!supabase) {
      setError(t("not_configured"));
      return;
    }
    setBusy(true);
    setError(null);
    // No .select(): senders have insert-only access, so the row is not returned.
    const { error: err } = await supabase.from("feedback").insert({
      user_id: session?.user.id ?? null,
      kind,
      rating,
      message: body.slice(0, MAX_MESSAGE),
      email: email.trim().slice(0, 254) || null,
      page: `android-app${contentRef ? `:${contentRef}` : ""}`.slice(0, 500),
      content_ref: contentRef ?? null,
    });
    setBusy(false);
    if (err) {
      console.warn("feedback failed", err);
      setError(err.message.includes("rate limit") ? t("rate_limited") : t("error_generic"));
      return;
    }
    setSent(true);
  };

  const title = params.kind === "content_error" ? t("report_mistake") : t("feedback_title");
  if (sent) {
    return (
      <Screen>
        <Stack.Screen options={{ title }} />
        <Notice>✓ {t("feedback_thanks")}</Notice>
        <Button title={t("close")} onPress={() => router.back()} />
      </Screen>
    );
  }

  return (
    <Screen>
      <Stack.Screen options={{ title }} />
      <P muted small>{t("feedback_intro")}</P>
      {!configured ? <Notice>{t("not_configured")}</Notice> : null}
      {contentRef ? <P small><Text style={{ fontWeight: "700" }}>{t("feedback_about")}: </Text>{contentRef}</P> : null}

      <Text style={st.label}>{t("feedback_kind")}</Text>
      <View style={st.row} accessibilityRole="radiogroup">
        {KINDS.map((k) => (
          <Pressable
            key={k.kind}
            accessibilityRole="radio"
            accessibilityState={{ checked: kind === k.kind }}
            onPress={() => setKind(k.kind)}
            style={[st.chip, kind === k.kind && st.chipOn]}
          >
            <Text style={[st.chipText, kind === k.kind && { color: colors.forest, fontWeight: "700" }]}>{t(k.key)}</Text>
          </Pressable>
        ))}
      </View>

      <Text style={st.label}>{t("feedback_rating")}</Text>
      <View style={st.row}>
        {[1, 2, 3, 4, 5].map((n) => (
          <Pressable key={n} accessibilityRole="button" accessibilityLabel={`${n} / 5`} accessibilityState={{ selected: rating === n }} onPress={() => setRating(rating === n ? null : n)} hitSlop={6}>
            <Text style={[st.star, rating !== null && n <= rating && { color: colors.turmeric }]}>{rating !== null && n <= rating ? "★" : "☆"}</Text>
          </Pressable>
        ))}
      </View>

      <Text style={st.label}>{t("feedback_message")}</Text>
      <TextInput value={message} onChangeText={setMessage} multiline maxLength={MAX_MESSAGE} style={[st.input, { minHeight: 120 }]} accessibilityLabel={t("feedback_message")} />
      <P muted small>{message.length}/{MAX_MESSAGE}</P>

      <Text style={st.label}>{t("feedback_email_optional")}</Text>
      <TextInput value={email} onChangeText={setEmail} maxLength={254} autoCapitalize="none" autoComplete="email" keyboardType="email-address" style={st.input} accessibilityLabel={t("feedback_email_optional")} />

      {error ? <Text style={st.error} accessibilityRole="alert">{error}</Text> : null}
      <Button title={busy ? t("feedback_sending") : t("feedback_send")} disabled={busy || !message.trim() || !configured} onPress={() => void submit()} />
      <Button variant="ghost" title={t("cancel")} onPress={() => router.back()} />
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  label: { fontWeight: "700", color: colors.ink, marginTop: 4 },
  row: { flexDirection: "row", gap: 8, flexWrap: "wrap" },
  chip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 6, backgroundColor: colors.fieldBg },
  chipOn: { borderColor: colors.forest, backgroundColor: colors.forestSoft },
  chipText: { color: colors.muted },
  star: { fontSize: 30, color: colors.muted },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, backgroundColor: colors.fieldBg, fontSize: 15, textAlignVertical: "top", color: colors.ink },
  error: { color: colors.bad, fontWeight: "600" },
}));
