import { ComingSoon, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";

/** News: placeholder until this section has real, checked content. */
export default function NewsScreen() {
  const { t } = useApp();
  return (
    <Screen>
      <ComingSoon title={`${t("news_title")} · ${t("coming_soon")}`} note={t("coming_soon_note")} icon="newspaper-outline" />
    </Screen>
  );
}
