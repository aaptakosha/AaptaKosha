import { router } from "expo-router";
import { useState } from "react";
import { StyleSheet, Text, TextInput } from "react-native";
import { Button, Card, Notice, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { supabase } from "../src/supabase";
import { themed } from "../src/theme";

/** Set a new password after opening a reset link (the recovery session is already active). */
export default function ResetPassword() {  const st = useSt();

  const { t, session } = useApp();
  const [pw, setPw] = useState("");
  const [pw2, setPw2] = useState("");
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);

  if (!supabase || !session) return <Screen><Notice>{t("reset_link_invalid")}</Notice></Screen>;
  const client = supabase;

  const save = async () => {
    if (pw !== pw2) {
      setMsg(t("passwords_dont_match"));
      return;
    }
    setBusy(true);
    setMsg(null);
    const { error } = await client.auth.updateUser({ password: pw });
    setBusy(false);
    if (error) setMsg(error.message);
    else setDone(true);
  };

  if (done) {
    return (
      <Screen>
        <Notice>✓ {t("password_updated")}</Notice>
        <Button title={t("nav_profile")} onPress={() => router.replace("/profile")} />
      </Screen>
    );
  }
  return (
    <Screen>
      <Card>
        <Text style={st.label}>{t("new_password")}</Text>
        <TextInput value={pw} onChangeText={setPw} secureTextEntry autoComplete="new-password" style={st.input} accessibilityLabel={t("new_password")} />
        <Text style={st.label}>{t("confirm_password")}</Text>
        <TextInput value={pw2} onChangeText={setPw2} secureTextEntry autoComplete="new-password" style={st.input} accessibilityLabel={t("confirm_password")} />
        <Button title={t("save")} disabled={busy || pw.length < 8} onPress={() => void save()} />
        {msg ? <Text style={st.bad} accessibilityRole="alert">{msg}</Text> : null}
      </Card>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  label: { fontWeight: "700", color: colors.ink },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, backgroundColor: colors.fieldBg, fontSize: 16, color: colors.ink },
  bad: { color: colors.bad, fontWeight: "600" },
}));
