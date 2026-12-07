import { ComingSoon, Screen } from "../../src/components/ui";
import { useApp } from "../../src/providers";

/** Tools: placeholder until this section has real, checked content. */
export default function ToolsScreen() {
  const { t } = useApp();
  return (
    <Screen>
      <ComingSoon title={`${t("tools_title")} · ${t("coming_soon")}`} note={t("coming_soon_note")} icon="construct-outline" />
    </Screen>
  );
}
