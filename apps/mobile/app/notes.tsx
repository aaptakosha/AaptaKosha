import { router } from "expo-router";
import { Pressable, StyleSheet, Text } from "react-native";
import { deleteNote, liveNotes } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";
import { Card, P, Screen } from "../src/components/ui";
import { hrefForId, titleOf } from "../src/links";
import { useApp } from "../src/providers";
import { themed } from "../src/theme";

/** All of the learner's notes, linked back to the shloka they were written on. */
export default function NotesScreen() {  const st = useSt();

  const { t, data, update } = useApp();
  const items = liveNotes(data);
  return (
    <Screen>
      {items.length === 0 ? <Card><P muted>{t("notes_empty")}</P></Card> : null}
      {items.map((n) => {
        const href = hrefForId(n.content_id, n.verse_id);
        return (
          <Card key={n.id}>
            <Pressable accessibilityRole="link" disabled={!href} onPress={() => href && router.push(href)}>
              <Text style={st.title}>{titleOf(content.entry(n.content_id)) || n.content_id}</Text>
            </Pressable>
            <P>{n.body}</P>
            <P muted small>{new Date(n.updated_at).toLocaleString()}</P>
            <Text style={st.del} accessibilityRole="button" onPress={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</Text>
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
