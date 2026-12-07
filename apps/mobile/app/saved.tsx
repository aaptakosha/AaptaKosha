import { liveBookmarks, liveNotes } from "@aaptakosha/core";
import { Card, LinkRow, Screen } from "../src/components/ui";
import { useApp } from "../src/providers";

/** Bookmarks & Notes hub. */
export default function SavedScreen() {
  const { t, data } = useApp();
  return (
    <Screen>
      <Card style={{ paddingVertical: 4 }}>
        <LinkRow href="/bookmarks" title={`★ ${t("nav_bookmarks")}`} right={String(liveBookmarks(data).length)} />
        <LinkRow href="/notes" title={`✎ ${t("nav_notes")}`} right={String(liveNotes(data).length)} />
      </Card>
    </Screen>
  );
}
