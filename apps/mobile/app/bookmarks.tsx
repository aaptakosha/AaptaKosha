import { router } from "expo-router";
import { Pressable, StyleSheet, Text } from "react-native";
import { liveBookmarks, toggleBookmark } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, P, Screen } from "../src/components/ui";
import { hrefForId, titleOf } from "../src/links";
import { useApp } from "../src/providers";
import { themed } from "../src/theme";

/** Saved shlokas / chapters / dravya, newest first. */
export default function BookmarksScreen() {  const st = useSt();

  const { t, data, update } = useApp();
  const items = liveBookmarks(data);
  return (
    <Screen>
      {items.length === 0 ? <Card><P muted>{t("bookmarks_empty")}</P></Card> : null}
      {items.map((b) => {
        const href = hrefForId(b.content_id, b.verse_id);
        return (
          <Card key={b.id}>
            <Pressable accessibilityRole="link" disabled={!href} onPress={() => href && router.push(href)}>
              <Text style={st.title}>★ {titleOf(content.entry(b.content_id)) || b.content_id}</Text>
              {b.label ? <P muted small>{b.label}</P> : null}
            </Pressable>
            <Text style={st.del} accessibilityRole="button" onPress={() => update((d) => toggleBookmark(d, b.content_id, b.verse_id))}>{t("delete")}</Text>
          </Card>
        );
      })}
    </Screen>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  title: { fontSize: 16, fontWeight: "700", color: colors.forest },
  del: { color: colors.bad, textDecorationLine: "underline", fontSize: 13, alignSelf: "flex-start" },
}));
