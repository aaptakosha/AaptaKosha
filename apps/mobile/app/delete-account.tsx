import { router } from "expo-router";
import { useState } from "react";
import { StyleSheet, Text, TextInput, View } from "react-native";
import { DELETE_CONFIRM_WORD, isDeleteConfirmed } from "@aaptakosha/core";
import { Button, Card, Notice, P, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";
import { themed } from "../src/theme";

/**
 * Me → Delete account. Typed confirmation, then public.delete_my_account()
 * runs as the signed-in user; the app signs out and clears AsyncStorage data.
 */
export default function DeleteAccountScreen() {  const st = useSt();

  const { t, session, deleteAccount } = useApp();
  const [typed, setTyped] = useState("");
  const [state, setState] = useState<"idle" | "deleting" | "done" | "error">("idle");

  if (state === "done") {
    return (
      <Screen>
        <Notice>✓ {t("delete_account_done")}</Notice>
        <Button title={t("nav_profile")} onPress={() => router.replace("/profile")} />
      </Screen>
    );
  }
  if (!session) {
    return (
      <Screen>
        <Notice>{t("delete_account_signin")}</Notice>
        <Button title={t("sign_in")} onPress={() => router.replace("/sign-in")} />
      </Screen>
    );
  }

  const confirm = async () => {
    if (!isDeleteConfirmed(typed)) return;
    setState("deleting");
    try {
      await deleteAccount();
      setState("done");
    } catch (e) {
      console.warn("account deletion failed", e);
      setState("error");
    }
  };

  const busy = state === "deleting";
  return (
    <Screen>
      <Card>
        <P>{t("delete_account_intro")}</P>
        <P muted small>{session.user.email}</P>
        <Text style={st.label}>{t("delete_account_type")}</Text>
        <TextInput
          value={typed}
          onChangeText={setTyped}
          placeholder={DELETE_CONFIRM_WORD}
          autoCapitalize="characters"
          autoCorrect={false}
          autoComplete="off"
          editable={!busy}
          style={st.input}
          accessibilityLabel={t("delete_account_type")}
        />
        {state === "error" ? <Text style={st.bad} accessibilityRole="alert">{t("delete_account_failed")}</Text> : null}
        <View style={st.row}>
          <Button
            variant="danger"
            title={busy ? t("delete_account_deleting") : t("delete_account_confirm")}
            disabled={busy || !isDeleteConfirmed(typed)}
            onPress={() => void confirm()}
          />
          <Button variant="ghost" title={t("cancel")} disabled={busy} onPress={() => router.back()} />
        </View>
      </Card>
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  label: { fontWeight: "700", color: colors.ink },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, backgroundColor: colors.fieldBg, fontSize: 16, color: colors.ink },
  bad: { color: colors.bad, fontWeight: "600" },
  row: { flexDirection: "row", gap: 10, flexWrap: "wrap", alignItems: "center" },
}));
