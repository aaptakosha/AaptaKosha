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
          {/* One small page-level note instead of a badge on every card. */}
          {(set.review_status === "needs_expert_review" || set.items.some((d) => d.review_status === "needs_expert_review")) && (
            <details className="notice small">
              <summary><T k="starter_note" /></summary>
              <p lang="hi">{set.disclaimer_hi}</p>
              <p lang="en">{set.disclaimer_en}</p>
            </details>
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
                  <div><dt><T k="dosha_karma" /></dt><dd>{d.dosha_karma}</dd></div>
                  {d.useful_part && <div><dt><T k="useful_part" /></dt><dd>{d.useful_part.join(", ")}</dd></div>}
                  <div><dt><T k="paryaya" /></dt><dd>{d.paryaya.join(", ")}</dd></div>
                  {d.gana && (
                    <div><dt><T k="gana" /></dt><dd>
                      {d.gana.charaka && <span>Charaka: {d.gana.charaka.join(", ")}</span>}
                      {d.gana.charaka && d.gana.sushruta && <br />}
                      {d.gana.sushruta && <span>Sushruta: {d.gana.sushruta.join(", ")}</span>}
                    </dd></div>
                  )}
                  <div><dt><T k="amayika_prayoga" /></dt><dd>{d.amayika_prayoga.join(", ")}</dd></div>
                  <div><dt><T k="matra" /></dt><dd>{d.matra.join("; ")}</dd></div>
                  <div><dt><T k="kalpa" /></dt><dd>{d.kalpa.join(", ")}</dd></div>
                </dl>
                <p className="muted small"><T k="source" />: {d.source}</p>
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
