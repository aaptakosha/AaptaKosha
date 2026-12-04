"use client";
import { useState } from "react";
import { deleteNote, isBookmarked, liveNotes, toggleBookmark, upsertNote } from "@aaptakosha/core";
import { ReportMistake } from "./feedback";
import { useLocale, useUserData } from "./providers";

/** Bookmark + note controls (and "Report a mistake") shown under each shloka. */
export function VerseActions({ contentId, verseId, label }: { contentId: string; verseId?: string; label?: string }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const marked = isBookmarked(data, contentId, verseId);
  const notes = liveNotes(data, contentId).filter((n) => n.verse_id === verseId);
  const [editing, setEditing] = useState<string | "new" | null>(null);
  const [draft, setDraft] = useState("");

  const save = () => {
    const body = draft.trim();
    if (body) {
      update((d) => upsertNote(d, { id: editing === "new" ? undefined : (editing ?? undefined), content_id: contentId, verse_id: verseId, body }).data);
    }
    setEditing(null);
    setDraft("");
  };

  return (
    <div className="verse-actions">
      <div className="verse-actions-row">
        <button
          type="button"
          className={marked ? "icon-btn on" : "icon-btn"}
          aria-pressed={marked}
          onClick={() => update((d) => toggleBookmark(d, contentId, verseId, label))}
        >
          {marked ? "★" : "☆"} {marked ? t("bookmarked") : t("bookmark")}
        </button>
        <button type="button" className="icon-btn" onClick={() => { setEditing("new"); setDraft(""); }}>
          ✎ {t("add_note")}
        </button>
        <ReportMistake contentRef={verseId ? `${contentId}#${verseId}` : contentId} />
      </div>
      {notes.map((n) =>
        editing === n.id ? null : (
          <div key={n.id} className="user-note">
            <p>{n.body}</p>
            <div className="verse-actions-row">
              <button type="button" className="link-btn" onClick={() => { setEditing(n.id); setDraft(n.body); }}>{t("edit")}</button>
              <button type="button" className="link-btn danger" onClick={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</button>
            </div>
          </div>
        ),
      )}
      {editing && (
        <div className="note-editor">
          <textarea value={draft} onChange={(e) => setDraft(e.target.value)} rows={3} maxLength={20000} autoFocus aria-label={t("add_note")} />
          <div className="verse-actions-row">
            <button type="button" className="btn btn-small" onClick={save}>{t("save")}</button>
            <button type="button" className="link-btn" onClick={() => { setEditing(null); setDraft(""); }}>{t("cancel")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
