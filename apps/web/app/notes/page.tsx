import type { Metadata } from "next";
import { T } from "@/components/providers";
import { NotesList } from "@/components/saved-lists";
import { contentIndex } from "@/lib/content";

export const metadata: Metadata = { title: "My notes" };

export default function NotesPage() {
  return (
    <div className="stack">
      <h1><T k="nav_notes" /></h1>
      <NotesList index={contentIndex()} />
    </div>
  );
}
