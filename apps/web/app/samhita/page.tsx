import Link from "next/link";
import type { Metadata } from "next";
import { Count, T } from "@/components/providers";
import { SamhitaShelf } from "@/components/samhita-shelf";
import { samhitaSthanas, type RegistryEntry } from "@aaptakosha/core";
import { Duo } from "@/components/bi";
import { content, titleOf } from "@/lib/content";
import { accentClass } from "@/lib/samhita-style";

export const metadata: Metadata = { title: "Samhita library" };

export default function SamhitaLibrary() {
  const library = content.samhitaLibrary();
  const more = content.introNotesWithoutChapters();
  const intro = (textId: string) => {
    const e = content.introNote(textId);
    return e ? <p><Link className="btn btn-small btn-ghost" href={`/study/${e.content_id}`}>📖 <T k="samhita_intro" /></Link></p> : null;
  };
  return (
    <div className="stack">
      <h1><T k="samhita_library" /></h1>
      <SamhitaShelf />
      {library.map((group) => (
        <section key={group.text_id} id={group.text_id} className={`card shelf-card ${accentClass(group.text_id)}`}>
          <h2 className="text-title">{group.title.hi} <span className="muted">· {group.title.en}</span></h2>
          <p className="muted small"><Count n={group.chapters.length} noun="chapters" /></p>
          {intro(group.text_id)}
          {/* Chapters grouped by Sthana / Khanda, so numbering that restarts per khanda (Sharangadhara) reads correctly. */}
          {samhitaSthanas(group.text_id, group.chapters)
            .filter((s) => s.chapters.length > 0)
            .map((s) => (
              <div key={s.section_id} className="sthana">
                <h3 className="sthana-title" id={`${group.text_id}-${s.section_id}`}><Duo hi={s.title.hi} en={s.title.en} /> <span className="muted small">({s.chapters.length})</span></h3>
                <ChapterList chapters={s.chapters} />
              </div>
            ))}
        </section>
      ))}
      {more.length > 0 && (
        <section className="card">
          <h2 className="text-title"><T k="samhita_intro_more" /></h2>
          <ul className="chapter-list">
            {more.map((e) => (
              <li key={e.content_id}>
                <Link href={`/study/${e.content_id}`} className="chapter-link">
                  <span className="chapter-name">📖 {titleOf(e)}</span>
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}
      <p className="muted small">● <T k="completeness_full" /> · ◐ <T k="completeness_partial" /> · ○ <T k="completeness_outline" /></p>
    </div>
  );
}

function ChapterList({ chapters }: { chapters: RegistryEntry[] }) {
  return (
    <ul className="chapter-list">
      {chapters.map((c) => (
        <li key={c.content_id}>
          <Link href={`/samhita/${c.content_id}`} className="chapter-link">
            <span className="chapter-no">{c.chapter_no}</span>
            <span className="chapter-name">{titleOf(c)}{c.title_en && <span className="muted small"> · {c.title_en}</span>}</span>
            <span className={`badge badge-${c.completeness}`} title={c.completeness}>{c.completeness === "full" ? "●" : c.completeness === "partial" ? "◐" : "○"}</span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
