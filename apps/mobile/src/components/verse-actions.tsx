import { router } from "expo-router";
import { useState } from "react";
import { Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { deleteNote, isBookmarked, liveNotes, toggleBookmark, upsertNote } from "@aaptakosha/core";
import { useApp } from "../providers";
import { useColors, themed } from "../theme";
import { Button } from "./ui";

/** Bookmark + note controls (and "Report a mistake") shown under each shloka / content item. */
export function VerseActions({ contentId, verseId, label }: { contentId: string; verseId?: string; label?: string }) {  const colors = useColors();
  const st = useSt();

  const { t, data, update } = useApp();
  const marked = isBookmarked(data, contentId, verseId);
  const notes = liveNotes(data, contentId).filter((n) => n.verse_id === verseId);
  const [editing, setEditing] = useState<string | null>(null);
  const [draft, setDraft] = useState("");

  const save = () => {
    const body = draft.trim();
    if (body) update((d) => upsertNote(d, { id: editing === "new" ? undefined : (editing ?? undefined), content_id: contentId, verse_id: verseId, body }).data);
    setEditing(null);
    setDraft("");
  };

  return (
    <View style={st.wrap}>
      <View style={st.row}>
        <Pressable accessibilityRole="button" accessibilityState={{ selected: marked }} style={[st.chip, marked && st.chipOn]} onPress={() => update((d) => toggleBookmark(d, contentId, verseId, label))}>
          <Text style={[st.chipText, marked && { color: colors.turmeric }]}>{marked ? "★ " + t("bookmarked") : "☆ " + t("bookmark")}</Text>
        </Pressable>
        <Pressable accessibilityRole="button" style={st.chip} onPress={() => { setEditing("new"); setDraft(""); }}>
          <Text style={st.chipText}>✎ {t("add_note")}</Text>
        </Pressable>
        <Pressable
          accessibilityRole="button"
          style={st.chip}
          onPress={() => router.push({ pathname: "/feedback", params: { kind: "content_error", ref: verseId ?? contentId } })}
        >
          <Text style={st.chipText}>⚑ {t("report_mistake")}</Text>
        </Pressable>
      </View>
      {notes.map((n) =>
        editing === n.id ? null : (
          <View key={n.id} style={st.note}>
            <Text style={st.noteText}>{n.body}</Text>
            <View style={st.row}>
              <Text style={st.link} onPress={() => { setEditing(n.id); setDraft(n.body); }}>{t("edit")}</Text>
              <Text style={[st.link, { color: colors.bad }]} onPress={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</Text>
            </View>
          </View>
        ),
      )}
      {editing && (
        <View style={{ gap: 8 }}>
          <TextInput value={draft} onChangeText={setDraft} multiline style={st.input} autoFocus maxLength={20000} accessibilityLabel={t("add_note")} />
          <View style={st.row}>
            <Button small title={t("save")} onPress={save} />
            <Button small variant="ghost" title={t("cancel")} onPress={() => { setEditing(null); setDraft(""); }} />
          </View>
        </View>
      )}
    </View>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  wrap: { marginTop: 8, gap: 8 },
  row: { flexDirection: "row", gap: 8, flexWrap: "wrap", alignItems: "center" },
  chip: { borderWidth: 1, borderColor: colors.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 5 },
  chipOn: { borderColor: colors.turmeric },
  chipText: { color: colors.muted, fontSize: 13 },
  note: { backgroundColor: colors.turmericSoft, borderRadius: 10, padding: 10, gap: 4 },
  noteText: { fontSize: 15, color: colors.ink },
  link: { color: colors.forest, textDecorationLine: "underline", fontSize: 13 },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, minHeight: 80, backgroundColor: colors.fieldBg, fontSize: 15, textAlignVertical: "top" },
}));
