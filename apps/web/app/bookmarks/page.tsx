import type { Metadata } from "next";
import { T } from "@/components/providers";
import { BookmarksList } from "@/components/saved-lists";
import { contentIndex } from "@/lib/content";

export const metadata: Metadata = { title: "Bookmarks" };

export default function BookmarksPage() {
  return (
    <div className="stack">
      <h1><T k="nav_bookmarks" /></h1>
      <BookmarksList index={contentIndex()} />
    </div>
  );
}
