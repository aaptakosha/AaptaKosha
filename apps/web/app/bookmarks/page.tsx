import type { Metadata } from "next";
import { T } from "@/components/providers";
import { BookmarksList } from "@/components/saved-lists";
import { contentIndex } from "@/lib/content";

export const metadata: Metadata = { title: "Bookmarks", description: "Your saved shlokas, notes and chapters on AaptaKosha, in one list.", alternates: { canonical: "/bookmarks" } };

export default function BookmarksPage() {
  return (
    <div className="stack">
      <h1><T k="nav_bookmarks" /></h1>
      <BookmarksList index={contentIndex()} />
    </div>
  );
}
