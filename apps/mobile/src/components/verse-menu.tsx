/**
 * One "⋯" action menu per verse (Bookmark / Note / Report a mistake), like the website reader:
 * actions no longer repeat under every verse. The verse's own notes and the note editor show inline.
 */
import { router } from "expo-router";
import { useState } from "react";
import { Modal, Pressable, StyleSheet, Text, TextInput, View } from "react-native";
import { deleteNote, isBookmarked, liveNotes, toggleBookmark, upsertNote } from "@aaptakosha/core";
import { useApp } from "../providers";
import type { TintColors } from "../reader-settings";
import { useColors, themed } from "../theme";
import { Button } from "./ui";

/** The ⋯ button; ★ when the verse is bookmarked. */
export function VerseMenuButton({ contentId, verseId, label, tint, onAddNote }: { contentId: string; verseId: string; label: string; tint: TintColors; onAddNote: () => void }) {  const colors = useColors();
  const st = useSt();

  const { t, data, update } = useApp();
  const [open, setOpen] = useState(false);
  const marked = isBookmarked(data, contentId, verseId);
  const name = `${t("verse_actions")} ${label}`.trim();
  const item = (icon: string, text: string, onPress: () => void) => (
    <Pressable key={text} accessibilityRole="menuitem" onPress={() => { setOpen(false); onPress(); }} style={({ pressed }) => [st.item, pressed && { backgroundColor: colors.forestSoft }]}>
      <Text style={st.itemIcon}>{icon}</Text>
      <Text style={st.itemText}>{text}</Text>
    </Pressable>
  );
  return (
    <>
      <Pressable onPress={() => setOpen(true)} accessibilityRole="button" accessibilityLabel={name} accessibilityState={{ expanded: open, selected: marked }} hitSlop={8} style={[st.btn, { borderColor: tint.line }]}>
        <Text style={[st.btnText, { color: marked ? colors.turmeric : tint.muted }]}>{marked ? "★" : "⋯"}</Text>
      </Pressable>
      <Modal visible={open} transparent animationType="fade" onRequestClose={() => setOpen(false)}>
        <Pressable style={st.backdrop} onPress={() => setOpen(false)} accessibilityLabel={t("close")}>
          <View style={st.menu} accessibilityRole="menu" accessibilityLabel={name}>
            <Text style={st.menuTitle}>{name}</Text>
            {item(marked ? "★" : "☆", marked ? t("remove_bookmark") : t("bookmark"), () => update((d) => toggleBookmark(d, contentId, verseId, label)))}
            {item("✎", t("add_note"), onAddNote)}
            {item("⚑", t("report_mistake"), () => router.push({ pathname: "/feedback", params: { kind: "content_error", ref: `${contentId}#${verseId}` } }))}
          </View>
        </Pressable>
      </Modal>
    </>
  );
}

/** The learner's notes on one verse, with edit/delete, and the editor when open. */
export function VerseNotes({ contentId, verseId, editing, setEditing, tint }: { contentId: string; verseId: string; editing: string | null; setEditing: (id: string | null) => void; tint: TintColors }) {  const colors = useColors();
  const st = useSt();

  const { t, data, update } = useApp();
  const notes = liveNotes(data, contentId).filter((n) => n.verse_id === verseId);
  const [draft, setDraft] = useState("");
  const [seeded, setSeeded] = useState<string | null>(null);
  if (editing !== seeded) {
    // Seed the editor once per open (existing note body, or empty for a new one).
    setSeeded(editing);
    setDraft(editing && editing !== "new" ? (notes.find((n) => n.id === editing)?.body ?? "") : "");
  }
  if (!notes.length && !editing) return null;
  const close = () => setEditing(null);
  const save = () => {
    const body = draft.trim();
    if (body && editing) update((d) => upsertNote(d, { id: editing === "new" ? undefined : editing, content_id: contentId, verse_id: verseId, body }).data);
    close();
  };
  return (
    <View style={{ gap: 8, marginTop: 6 }}>
      {notes.map((n) =>
        editing === n.id ? null : (
          <View key={n.id} style={[st.note, { backgroundColor: tint.soft }]}>
            <Text style={[st.noteText, { color: tint.ink }]}>{n.body}</Text>
            <View style={st.row}>
              <Text style={[st.link, { color: tint.link }]} accessibilityRole="button" onPress={() => setEditing(n.id)}>{t("edit")}</Text>
              <Text style={[st.link, { color: colors.bad }]} accessibilityRole="button" onPress={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</Text>
            </View>
          </View>
        ),
      )}
      {editing ? (
        <View style={{ gap: 8 }}>
          <TextInput value={draft} onChangeText={setDraft} multiline style={st.input} autoFocus maxLength={20000} accessibilityLabel={t("add_note")} />
          <View style={st.row}>
            <Button small title={t("save")} onPress={save} />
            <Button small variant="ghost" title={t("cancel")} onPress={close} />
          </View>
        </View>
      ) : null}
    </View>
  );
}

const useSt = themed((colors) => StyleSheet.create({
  btn: { borderWidth: 1, borderRadius: 999, minWidth: 34, height: 30, paddingHorizontal: 8, alignItems: "center", justifyContent: "center", marginLeft: "auto" },
  btnText: { fontSize: 16, fontWeight: "700", lineHeight: 18 },
  backdrop: { flex: 1, backgroundColor: colors.overlay, justifyContent: "center", padding: 32 },
  menu: { backgroundColor: colors.card, borderRadius: 16, paddingVertical: 8, overflow: "hidden" },
  menuTitle: { fontSize: 13, color: colors.muted, paddingHorizontal: 18, paddingVertical: 8 },
  item: { flexDirection: "row", alignItems: "center", gap: 12, paddingHorizontal: 18, paddingVertical: 14 },
  itemIcon: { fontSize: 17, width: 22, textAlign: "center", color: colors.forest },
  itemText: { fontSize: 16, color: colors.ink },
  row: { flexDirection: "row", gap: 12, flexWrap: "wrap", alignItems: "center" },
  note: { borderRadius: 10, padding: 10, gap: 4 },
  noteText: { fontSize: 15 },
  link: { textDecorationLine: "underline", fontSize: 13 },
  input: { borderWidth: 1, borderColor: colors.line, borderRadius: 10, padding: 10, minHeight: 80, backgroundColor: colors.fieldBg, fontSize: 15, textAlignVertical: "top", color: colors.ink },
}));
