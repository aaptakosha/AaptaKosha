import type { Metadata } from "next";
import { subjectName } from "@aaptakosha/core";
import { Bi } from "@/components/bi";
import Link from "next/link";
import { Breadcrumbs, CardGrid, chips, CollectionCard } from "@/components/cards";
import { T } from "@/components/providers";
import { NotesList } from "@/components/saved-lists";
import { content, contentIndex, titleOf } from "@/lib/content";
import { notesBySubject } from "@/lib/notes";

export const metadata: Metadata = { title: "Notes", description: "BAMS study notes by subject, mapped to the NCISM syllabus: summaries, key shlokas, exam questions and common mistakes, plus your own notes.", alternates: { canonical: "/notes" } };

/** Study notes as subject cards, then the learner's own notes (the page's earlier content, same URL). */
export default async function NotesPage() {
  const groups = await notesBySubject();
  // Notes with no subject (index and roadmap pages) have no subject card to sit on; list them here so
  // they are reachable by a link and not only from the sitemap.
  const ungrouped = content.list("study_note").filter((e) => !(e.subject_ids ?? []).length);
  return (
    <div className="stack">
      <Breadcrumbs items={[{ label: { en: "Home", hi: "होम" }, href: "/" }, { label: { en: "Notes", hi: "नोट्स" } }]} />
      <h1><Bi en="Study notes" hi="अध्ययन नोट्स" /></h1>
      <CardGrid>
        {groups.map((g) => (
          <CollectionCard key={g.subject} href={`/notes/${g.subject}`} number={g.subject.replace(/^AyUG-/, "")} sa={subjectName(g.subject, "hi")} en={subjectName(g.subject, "en")} chips={[chips.notes(g.items.length)]} />
        ))}
      </CardGrid>
      {ungrouped.length > 0 && (
        <section className="kgroup">
          <div className="kgroup-head"><h2><Bi en="Reference pages" hi="संदर्भ पृष्ठ" /></h2></div>
          <ul className="hub-parts">
            {ungrouped.map((e) => (
              <li key={e.content_id}>
                <Link className="chip" href={`/study/${e.content_id}`} prefetch={false}>{titleOf(e)}</Link>
              </li>
            ))}
          </ul>
        </section>
      )}
      <section className="kgroup" id="mine">
        <div className="kgroup-head"><h2><T k="nav_notes" /></h2></div>
        <NotesList index={contentIndex()} />
      </section>
    </div>
  );
}
