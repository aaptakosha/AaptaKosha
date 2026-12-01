import type { Metadata } from "next";
import Link from "next/link";
import { T } from "@/components/providers";
import { VerseActions } from "@/components/verse-actions";
import { content } from "@/lib/content";

export const metadata: Metadata = { title: "Dravya cards" };

export default async function DravyaPage() {
  const sets = await content.getMany("dravya_set");
  return (
    <div className="stack">
      <h1><T k="dravya_title" /></h1>
      {sets.map((set) => (
        <section key={set.content_id} className="stack">
          {set.review_status === "needs_expert_review" && (
            <div className="notice">
              <p><b>⚠ <T k="needs_review" /></b></p>
              <p lang="hi">{set.disclaimer_hi}</p>
              <p lang="en" className="small">{set.disclaimer_en}</p>
            </div>
          )}
          <div className="dravya-grid">
            {set.items.map((d) => (
              <article key={d.dravya_id} id={`${set.content_id}.${d.dravya_id}`} className="card dravya">
                <header>
                  <h2 className="dravya-name">{d.name_sa}</h2>
                  <p className="muted small">{d.name_hi} · {d.name_en}</p>
                  <p className="botanical"><i>{d.botanical_name}</i>{d.family && <span className="muted"> · {d.family}</span>}</p>
                </header>
                <dl className="props">
                  <div><dt><T k="rasa" /></dt><dd>{d.rasa.join(", ")}</dd></div>
                  <div><dt><T k="guna" /></dt><dd>{d.guna.join(", ")}</dd></div>
                  <div><dt><T k="virya" /></dt><dd>{d.virya}</dd></div>
                  <div><dt><T k="vipaka" /></dt><dd>{d.vipaka}</dd></div>
                  <div><dt><T k="karma" /></dt><dd>{d.karma.join(", ")}</dd></div>
                  {d.useful_part && <div><dt>प्रयोज्याङ्ग</dt><dd>{d.useful_part.join(", ")}</dd></div>}
                </dl>
                {d.review_status === "needs_expert_review" && <span className="pill warn"><T k="needs_review" /></span>}
                <VerseActions contentId={set.content_id} verseId={`${set.content_id}.${d.dravya_id}`} label={d.name_sa} />
              </article>
            ))}
          </div>
          <Link className="btn" href={`/flashcards?deck=deck.${set.content_id}`}>🃏 <T k="nav_flashcards" /></Link>
        </section>
      ))}
    </div>
  );
}
