import { router } from "expo-router";
import { useEffect, useState } from "react";
import { StyleSheet, Text, TextInput, View } from "react-native";
import { Button, Card, Notice, P, Screen } from "../src/components/ui";
import { AUTH_REDIRECT, signInWithGoogle } from "../src/auth";
import { useApp } from "../src/providers";
import { supabase } from "../src/supabase";
import { themed } from "../src/theme";

type Mode = "in" | "up" | "reset";

/** Email + password, email sign-in link, password reset and Google (Supabase OAuth), all returning via aaptakosha://auth/callback. */
export default function SignInScreen() {  const st = useSt();

  const { t, session, configured } = useApp();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [mode, setMode] = useState<Mode>("in");
  const [msg, setMsg] = useState<string | null>(null);
  const [info, setInfo] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    if (session) router.replace("/profile");
  }, [session]);

  if (!configured || !supabase) return <Screen><Notice>{t("not_configured")}</Notice></Screen>;
  const client = supabase;
  const validEmail = /^\S+@\S+\.\S+$/.test(email.trim());

  const switchMode = (m: Mode) => {
    setMode(m);
    setMsg(null);
    setInfo(null);
  };

  const run = async (fn: () => Promise<void>) => {
    setBusy(true);
    setMsg(null);
    setInfo(null);
    try {
      await fn();
    } catch (e) {
      setMsg(e instanceof Error ? e.message : t("error_generic"));
    } finally {
      setBusy(false);
    }
  };

  const submit = () =>
    run(async () => {
      const addr = email.trim();
      if (mode === "reset") {
        const { error } = await client.auth.resetPasswordForEmail(addr, { redirectTo: AUTH_REDIRECT });
        if (error) setMsg(error.message);
        else setInfo(t("reset_sent"));
        return;
      }
      const res =
        mode === "in"
          ? await client.auth.signInWithPassword({ email: addr, password })
          : await client.auth.signUp({ email: addr, password, options: { emailRedirectTo: AUTH_REDIRECT } });
      if (res.error) setMsg(res.error.message);
      else if (mode === "up" && !res.data.session) setInfo(t("check_email"));
    });

  const magicLink = () =>
    run(async () => {
      const { error } = await client.auth.signInWithOtp({ email: email.trim(), options: { emailRedirectTo: AUTH_REDIRECT } });
      if (error) setMsg(error.message);
      else setInfo(t("magic_link_sent"));
    });

  const google = () =>
    run(async () => {
      const r = await signInWithGoogle();
      if (r && !r.ok) setMsg(r.error === "not_configured" ? t("not_configured") : r.error);
    });

  return (
    <Screen>
      <Card>
        <Button title={`G  ${t("continue_with_google")}`} variant="ghost" disabled={busy} onPress={() => void google()} />
        <Text style={st.or}>— {t("or")} —</Text>
        {mode === "reset" ? <Text style={st.h}>{t("forgot_password")}</Text> : null}
        <Text style={st.label}>{t("email")}</Text>
        <TextInput value={email} onChangeText={setEmail} autoCapitalize="none" autoComplete="email" keyboardType="email-address" textContentType="emailAddress" style={st.input} accessibilityLabel={t("email")} />
        {mode !== "reset" ? (
          <>
            <Text style={st.label}>{t("password")}</Text>
            <TextInput
              value={password}
              onChangeText={setPassword}
              secureTextEntry
              autoCapitalize="none"
              autoComplete={mode === "in" ? "current-password" : "new-password"}
              style={st.input}
              accessibilityLabel={t("password")}
            />
          </>
        ) : null}
        <Button
          title={mode === "in" ? t("sign_in") : mode === "up" ? t("sign_up") : t("reset_send")}
          disabled={busy || !validEmail || (mode !== "reset" && password.length < 8)}
          onPress={() => void submit()}
        />
        {mode === "in" ? (
          <>
            <Text style={st.link} accessibilityRole="button" onPress={() => switchMode("reset")}>{t("forgot_password")}</Text>
            <Text style={st.or}>— {t("or")} —</Text>
            <Button variant="ghost" title={`✉ ${t("magic_link")}`} disabled={busy || !validEmail} onPress={() => void magicLink()} />
          </>
        ) : null}
        <View style={{ alignItems: "center" }}>
          {mode === "reset" ? (
            <Text style={st.link} accessibilityRole="button" onPress={() => switchMode("in")}>{t("back_to_sign_in")}</Text>
          ) : (
            <Text style={st.link} accessibilityRole="button" onPress={() => switchMode(mode === "in" ? "up" : "in")}>{mode === "in" ? t("sign_up") : t("sign_in")}</Text>
          )}
        </View>
        {msg ? <Text style={st.bad} accessibilityRole="alert">{msg}</Text> : null}
        {info ? <Text style={st.ok}>{info}</Text> : null}
      </Card>
      <P muted small>{t("sync_hint")}</P>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  h: { fontSize: 18, fontWeight: "700", color: colors.forest },
  label: { fontWeight: "700", color: colors.ink },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, backgroundColor: colors.fieldBg, fontSize: 16, color: colors.ink },
  or: { textAlign: "center", color: colors.muted },
  link: { color: colors.forest, textDecorationLine: "underline", fontWeight: "600", paddingVertical: 4 },
  bad: { color: colors.bad, fontWeight: "600" },
  ok: { color: colors.ok, fontWeight: "600" },
}));
