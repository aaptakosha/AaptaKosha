"use client";
/**
 * One shared action menu for every verse in a chapter.
 *
 * The server renders, per verse, only a plain "⋯" <button data-verse-menu> and an empty
 * <div data-verse-slot>. This single client component listens for clicks on those buttons
 * (event delegation), opens one popover menu (Bookmark / Note / Report) next to the pressed
 * button, and portals the user's own notes and the note editor into the verse's slot. So a
 * 260-verse chapter carries one client component instead of hundreds.
 */
import { useEffect, useMemo, useRef, useState, type KeyboardEvent } from "react";
import { createPortal } from "react-dom";
import { deleteNote, isBookmarked, liveNotes, toggleBookmark, upsertNote } from "@aaptakosha/core";
import { useFeedback } from "./feedback";
import { useLocale, useUserData } from "./providers";

type Open = { verseId: string; label: string; button: HTMLButtonElement };
type Editing = { verseId: string; noteId: string | "new" };

const BTN_SELECTOR = "button[data-verse-menu]";
/** A slot or button names its verse directly, or (compact verse HTML) takes the id of its <article>. */
const verseOf = (el: HTMLElement, own: string | undefined) => own || el.closest("article")?.id || "";

export function VerseMenuHost({ contentId, rootId = "reader" }: { contentId: string; rootId?: string }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const { openFeedback } = useFeedback();
  const [open, setOpen] = useState<Open | null>(null);
  const [editing, setEditing] = useState<Editing | null>(null);
  const [draft, setDraft] = useState("");
  const [slots, setSlots] = useState<Map<string, HTMLElement>>(new Map());
  const [buttons, setButtons] = useState<Map<string, HTMLButtonElement>>(new Map());
  const menuRef = useRef<HTMLDivElement>(null);

  // Collect the server-rendered buttons and slots once, then delegate clicks.
  useEffect(() => {
    const root = document.getElementById(rootId);
    if (!root) return;
    const s = new Map<string, HTMLElement>();
    root.querySelectorAll<HTMLElement>("[data-verse-slot]").forEach((el) => s.set(verseOf(el, el.dataset.verseSlot), el));
    const b = new Map<string, HTMLButtonElement>();
    root.querySelectorAll<HTMLButtonElement>(BTN_SELECTOR).forEach((el) => b.set(verseOf(el, el.dataset.verseMenu), el));
    setSlots(s);
    setButtons(b);
    const onClick = (e: MouseEvent) => {
      const btn = (e.target as Element | null)?.closest?.(BTN_SELECTOR) as HTMLButtonElement | null;
      if (!btn || !root.contains(btn)) return;
      const verseId = verseOf(btn, btn.dataset.verseMenu);
      setOpen((cur) => (cur?.verseId === verseId ? null : { verseId, label: btn.dataset.label ?? "", button: btn }));
    };
    root.addEventListener("click", onClick);
    return () => root.removeEventListener("click", onClick);
  }, [rootId]);

  // Reflect state on the plain buttons: expanded + bookmarked marker.
  useEffect(() => {
    buttons.forEach((btn, verseId) => {
      btn.setAttribute("aria-expanded", open?.verseId === verseId ? "true" : "false");
      btn.classList.toggle("on", isBookmarked(data, contentId, verseId));
    });
  }, [buttons, open, data, contentId]);

  const close = (refocus: boolean) => {
    if (refocus) open?.button.focus();
    setOpen(null);
  };

  // Focus the first item on open; close on outside click.
  useEffect(() => {
    if (!open) return;
    menuRef.current?.querySelector<HTMLButtonElement>("[role=menuitem]")?.focus();
    const onDown = (e: PointerEvent) => {
      const target = e.target as Node;
      if (menuRef.current?.contains(target) || open.button.contains(target)) return;
      setOpen(null);
    };
    document.addEventListener("pointerdown", onDown);
    return () => document.removeEventListener("pointerdown", onDown);
  }, [open]);

  const onMenuKey = (e: KeyboardEvent<HTMLDivElement>) => {
    const items = Array.from(menuRef.current?.querySelectorAll<HTMLButtonElement>("[role=menuitem]") ?? []);
    const i = items.indexOf(document.activeElement as HTMLButtonElement);
    if (e.key === "Escape") {
      e.preventDefault();
      close(true);
    } else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      const n = items.length;
      items[(i + (e.key === "ArrowDown" ? 1 : -1) + n) % n]?.focus();
    } else if (e.key === "Home" || e.key === "End") {
      e.preventDefault();
      items[e.key === "Home" ? 0 : items.length - 1]?.focus();
    } else if (e.key === "Tab") {
      setOpen(null);
    }
  };

  const notesByVerse = useMemo(() => {
    const m = new Map<string, ReturnType<typeof liveNotes>>();
    for (const n of liveNotes(data, contentId)) {
      if (!n.verse_id) continue;
      m.set(n.verse_id, [...(m.get(n.verse_id) ?? []), n]);
    }
    return m;
  }, [data, contentId]);

  const save = () => {
    const body = draft.trim();
    if (body && editing) {
      const ed = editing;
      update((d) => upsertNote(d, { id: ed.noteId === "new" ? undefined : ed.noteId, content_id: contentId, verse_id: ed.verseId, body }).data);
    }
    setEditing(null);
    setDraft("");
  };
  const cancel = () => {
    setEditing(null);
    setDraft("");
  };

  const marked = open ? isBookmarked(data, contentId, open.verseId) : false;
  const menuHost = open?.button.parentElement;
  const verseName = open ? `${t("verse_actions")} ${open.label}`.trim() : "";

  // Verses that need something drawn in their slot: notes, or the open editor.
  const slotVerses = new Set<string>([...notesByVerse.keys()]);
  if (editing) slotVerses.add(editing.verseId);

  return (
    <>
      {open && menuHost
        ? createPortal(
            <div ref={menuRef} className="verse-menu" role="menu" aria-label={verseName} onKeyDown={onMenuKey}>
              <button
                type="button"
                role="menuitem"
                className="verse-menu-item"
                onClick={() => {
                  const o = open;
                  update((d) => toggleBookmark(d, contentId, o.verseId, o.label));
                  close(true);
                }}
              >
                <span aria-hidden="true">{marked ? "★" : "☆"}</span> {marked ? t("remove_bookmark") : t("bookmark")}
              </button>
              <button
                type="button"
                role="menuitem"
                className="verse-menu-item"
                onClick={() => {
                  setEditing({ verseId: open.verseId, noteId: "new" });
                  setDraft("");
                  setOpen(null);
                }}
              >
                <span aria-hidden="true">✎</span> {t("add_note")}
              </button>
              <button
                type="button"
                role="menuitem"
                className="verse-menu-item"
                onClick={() => {
                  const ref = `${contentId}#${open.verseId}`;
                  setOpen(null);
                  openFeedback({ kind: "content_error", contentRef: ref });
                }}
              >
                <span aria-hidden="true">⚑</span> {t("report_mistake")}
              </button>
            </div>,
            menuHost,
          )
        : null}
      {[...slotVerses].map((verseId) => {
        const slot = slots.get(verseId);
        if (!slot) return null;
        const notes = notesByVerse.get(verseId) ?? [];
        const edit = editing?.verseId === verseId ? editing : null;
        return createPortal(
          <>
            {notes.map((n) =>
              edit?.noteId === n.id ? null : (
                <div key={n.id} className="user-note">
                  <p>{n.body}</p>
                  <div className="verse-actions-row">
                    <button type="button" className="link-btn" onClick={() => { setEditing({ verseId, noteId: n.id }); setDraft(n.body); }}>{t("edit")}</button>
                    <button type="button" className="link-btn danger" onClick={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</button>
                  </div>
                </div>
              ),
            )}
            {edit && (
              <div className="note-editor">
                <textarea
                  value={draft}
                  onChange={(e) => setDraft(e.target.value)}
                  onKeyDown={(e) => { if (e.key === "Escape") { cancel(); buttons.get(verseId)?.focus(); } }}
                  rows={3}
                  maxLength={20000}
                  autoFocus
                  aria-label={`${t("add_note")} · ${buttons.get(verseId)?.dataset.label ?? ""}`}
                />
                <div className="verse-actions-row">
                  <button type="button" className="btn btn-small" onClick={save}>{t("save")}</button>
                  <button type="button" className="link-btn" onClick={cancel}>{t("cancel")}</button>
                </div>
              </div>
            )}
          </>,
          slot,
          verseId,
        );
      })}
    </>
  );
}
