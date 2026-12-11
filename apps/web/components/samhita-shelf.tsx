import Link from "next/link";
import { accentClass, SAMHITA_SHORT } from "@/lib/samhita-style";
import { content } from "@/lib/content";
import { TitlePair } from "./bi";
import { Count } from "./providers";

/** The library's texts as coloured book spines; each links to its shelf in the library. */
export function SamhitaShelf() {
  const library = content.samhitaLibrary();
  return (
    <ul className="shelf">
      {library.map((g) => (
        <li key={g.text_id}>
          <Link href={`/samhita/${g.text_id}`} className={`spine ${accentClass(g.text_id)}`}>
            <span className="spine-abbr" aria-hidden>{SAMHITA_SHORT[g.text_id]?.hi ?? ""}</span>
            {/* UI language big, the other small; sr-only separators keep the accessible name "Charaka Samhita, चरकसंहिता, 12 chapters" */}
            <TitlePair hi={g.title.hi} en={g.title.en} enLang="en" className="spine-title" subClassName="spine-en" srSep=", " />
            <span className="sr-only">, </span>
            <span className="sr-only">, </span>
            <span className="spine-count">
              <Count n={g.chapters.length} noun="chapters" />
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}
