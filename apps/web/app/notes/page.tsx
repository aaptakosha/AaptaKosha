import type { Metadata } from "next";
import { subjectName } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { T } from "@/components/providers";
import { NotesList } from "@/components/saved-lists";
import { contentIndex } from "@/lib/content";
import { notesBySubject } from "@/lib/notes";

export const metadata: Metadata = { title: "Notes", description: "BAMS study notes by subject, mapped to the NCISM syllabus: summaries, key shlokas, exam questions and common mistakes, plus your own notes.", alternates: { canonical: "/notes" } };

/** Study notes as subject cards, then the learner's own notes (the page's earlier content, same URL). */
export default async function NotesPage() {
  const groups = await notesBySubject();
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Notes", hi: "नोट्स" } }]} />
      <h1><Bi en="Study notes" hi="अध्ययन नोट्स" /></h1>
      <CardGrid>
        {groups.map((g) => (
          <CollectionCard key={g.subject} href={`/notes/${g.subject}`} number={g.subject.replace(/^AyUG-/, "")} sa={subjectName(g.subject, "hi")} en={subjectName(g.subject, "en")} chips={[chips.notes(g.items.length)]} />
        ))}
      </CardGrid>
      <section className="kgroup" id="mine">
        <div className="kgroup-head"><h2><T k="nav_notes" /></h2></div>
        <NotesList index={contentIndex()} />
      </section>
    </div>
  );
}
