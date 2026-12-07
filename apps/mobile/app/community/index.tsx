import { ComingSoon, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";

/** Community: placeholder until this section has real, checked content. */
export default function CommunityScreen() {
  const { t } = useApp();
  return (
    <Screen>
      <ComingSoon title={`${t("community_title")} · ${t("coming_soon")}`} note={t("coming_soon_note")} icon="people-outline" />
    </Screen>
  );
}
