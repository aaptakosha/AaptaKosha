import { Stack, useLocalSearchParams } from "expo-router";
import { ComingSoon, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";

/** Generic "Coming soon" screen for an item that has no checked content yet (e.g. SAQ/LAQ, video, university PYQ). */
export default function ComingSoonScreen() {
  const { title } = useLocalSearchParams<{ title?: string }>();
  const { t } = useApp();
  return (
    <Screen>
      <Stack.Screen options={{ title: title || t("coming_soon") }} />
      <ComingSoon title={title ? `${title} · ${t("coming_soon")}` : t("coming_soon")} note={t("coming_soon_note")} />
    </Screen>
  );
}
