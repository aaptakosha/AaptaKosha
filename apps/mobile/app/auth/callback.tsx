import { router, useLocalSearchParams } from "expo-router";
import { useEffect, useState } from "react";
import { ActivityIndicator } from "react-native";
import { completeAuth } from "../../src/auth";
import { Button, Card, P, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";
import { useColors } from "../../src/theme";

/**
 * Landing route for aaptakosha://auth/callback (Google, email sign-in link,
 * sign-up confirmation, password reset). Exchanges the PKCE code for a session.
 */
export default function AuthCallback() {  const colors = useColors();

  const params = useLocalSearchParams<Record<string, string>>();
  const { t } = useApp();
  const [error, setError] = useState<string | null>(null);
  const key = JSON.stringify(params);

  useEffect(() => {
    let alive = true;
    const timer = setTimeout(() => alive && setError(t("sign_in_failed")), 15000);
    void completeAuth(JSON.parse(key) as Record<string, string>).then((r) => {
      if (!alive) return;
      clearTimeout(timer);
      if (!r.ok) setError(r.error === "not_configured" ? t("not_configured") : r.error === "missing_code" ? t("sign_in_failed") : r.error);
      else if (r.recovery) router.replace("/reset-password");
      else router.replace("/profile");
    });
    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [key, t]);

  return (
    <Screen>
      <Card style={{ alignItems: "center" }}>
        {error ? (
          <>
            <P>{error}</P>
            <Button title={t("back_to_sign_in")} onPress={() => router.replace("/sign-in")} />
          </>
        ) : (
          <>
            <ActivityIndicator color={colors.forest} />
            <P>{t("signing_in")}</P>
          </>
        )}
      </Card>
    </Screen>
  );
}
