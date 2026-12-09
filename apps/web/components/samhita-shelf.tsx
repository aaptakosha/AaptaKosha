import Link from "next/link";
import { accentClass, SAMHITA_SHORT } from "@/lib/samhita-style";
import { content } from "@/lib/content";
import { Bi } from "./bi";

/** The library's texts as coloured book spines; each links to its shelf in the library. */
export function SamhitaShelf() {
  const library = content.samhitaLibrary();
  return (
    <ul className="shelf">
      {library.map((g) => (
        <li key={g.text_id}>
          <Link href={`/samhita#${g.text_id}`} className={`spine ${accentClass(g.text_id)}`}>
            <span className="spine-abbr" aria-hidden>{SAMHITA_SHORT[g.text_id]?.hi ?? ""}</span>
            <span className="spine-title" lang="sa">{g.title.hi}</span>
            {/* sr-only separators so the link's accessible name reads "चरकसंहिता, Charaka Samhita, 12 chapters" */}
            <span className="sr-only">, </span>
            <span className="spine-en" lang="en">{g.title.en}</span>
            <span className="sr-only">, </span>
            <span className="spine-count">
              {g.chapters.length} <Bi hi="अध्याय" en={g.chapters.length === 1 ? "chapter" : "chapters"} />
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
