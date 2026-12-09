"use client";
import Link from "next/link";
import { deleteNote, liveBookmarks, liveNotes, toggleBookmark } from "@aaptakosha/core";
import { useLocale, useUserData } from "./providers";

type Index = Record<string, { title: string; href?: string; kind: string }>;

function hrefOf(index: Index, contentId: string, verseId?: string) {
  // A saved dravya opens its own dossier page.
  if (index[contentId]?.kind === "dravya_set" && verseId?.startsWith(`${contentId}.`)) return `/dravya/${verseId.slice(contentId.length + 1)}`;
  const base = index[contentId]?.href ?? "#";
  return verseId ? `${base}#${verseId}` : base;
}

export function BookmarksList({ index }: { index: Index }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const items = liveBookmarks(data);
  if (!items.length) return <p className="card muted">{t("bookmarks_empty")}</p>;
  return (
    <ul className="list">
      {items.map((b) => (
        <li key={b.id} className="card list-item">
          <Link href={hrefOf(index, b.content_id, b.verse_id)}>
            <b>{index[b.content_id]?.title ?? b.content_id}</b>
            {b.label && <span className="muted"> · {b.label}</span>}
          </Link>
          <button type="button" className="link-btn danger" onClick={() => update((d) => toggleBookmark(d, b.content_id, b.verse_id))}>{t("delete")}</button>
        </li>
      ))}
    </ul>
  );
}

export function NotesList({ index }: { index: Index }) {
  const { t } = useLocale();
  const { data, update } = useUserData();
  const items = liveNotes(data);
  if (!items.length) return <p className="card muted">{t("notes_empty")}</p>;
  return (
    <ul className="list">
      {items.map((n) => (
        <li key={n.id} className="card">
          <Link href={hrefOf(index, n.content_id, n.verse_id)}><b>{index[n.content_id]?.title ?? n.content_id}</b></Link>
          <p className="note-body">{n.body}</p>
          <p className="muted small">
            {new Date(n.updated_at).toLocaleString()} ·{" "}
            <button type="button" className="link-btn danger" onClick={() => update((d) => deleteNote(d, n.id))}>{t("delete")}</button>
          </p>
        </li>
      ))}
    </ul>
  );
}
