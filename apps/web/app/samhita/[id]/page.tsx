import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { buildReaderGroups, type Verse } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { ReadingTracker } from "@/components/reading-tracker";
import { VerseActions } from "@/components/verse-actions";
import { content } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return content.list("samhita_chapter").map((e) => ({ id: e.content_id }));
}

type Params = { params: Promise<{ id: string }> };

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const e = content.entry(id);
  return { title: e ? `${e.title_hi ?? id}` : id };
}

function VerseBlock({ v, index, chapterId }: { v: Verse; index: number; chapterId: string }) {
  return (
    <article id={v.verse_id} className={`verse verse-${v.kind}`} data-verse-index={index}>
      <header className="verse-head">
        <span className="verse-label">{v.label || "•"}</span>
        {v.section_hi && <span className="muted small">{v.section_hi}</span>}
        {v.recitation && <span className="pill"><T k="recitation" /></span>}
        {v.quality_flags?.length ? <span className="pill warn">⚠ source text needs editorial check</span> : null}
      </header>
      {/* Fixed study order: श्लोक → हिन्दी अनुवाद → व्याख्या → टीका */}
      <p className="sanskrit" lang="sa">{v.sanskrit}</p>
      {v.anuvad_hi && (
        <div className="layer"><p className="layer-label"><T k="anuvad" /></p><p lang="hi">{v.anuvad_hi}</p></div>
      )}
      {v.vyakhya_hi && (
        <div className="layer"><p className="layer-label"><T k="vyakhya" /></p><p lang="hi">{v.vyakhya_hi}</p></div>
      )}
      {v.vyakhya_en && (
        <div className="layer"><p className="layer-label"><T k="vyakhya" /> (English)</p><p lang="en">{v.vyakhya_en}</p></div>
      )}
      {v.tika?.map((tk) => (
        <details key={tk.commentary_id} className="layer tika">
          <summary className="layer-label">{tk.commentary_id === "tika" ? <T k="tika" /> : <><T k="tika" /> — {tk.label_hi}</>}</summary>
          <p lang="hi">{tk.text_hi}</p>
        </details>
      ))}
      <VerseActions contentId={chapterId} verseId={v.verse_id} label={v.label} />
    </article>
  );
}

export default async function ReaderPage({ params }: Params) {
  const { id } = await params;
  if (!content.has(id)) notFound();
  const ch = await content.get(id, "samhita_chapter");
  const groups = buildReaderGroups(ch);
  return (
    <div className="reader">
      <nav className="crumbs"><Link href="/samhita"><T k="samhita_library" /></Link> › {ch.text_title_hi} › {ch.section_title_hi}</nav>
      <header className="reader-head">
        <p className="eyebrow">{ch.text_title_hi} · {ch.section_title_hi} · {ch.chapter_no}</p>
        <h1>{ch.title_hi}</h1>
        {ch.title_en && <p className="muted">{ch.title_en}</p>}
        <p className="muted small">{ch.verses.length} <T k="verses" /> · {ch.completeness === "full" ? <T k="completeness_full" /> : ch.completeness === "partial" ? <T k="completeness_partial" /> : <T k="completeness_outline" />}</p>
        {ch.academic_only && <p className="notice"><T k="academic_disclaimer" /></p>}
        <VerseActions contentId={ch.content_id} label={ch.title_hi} />
      </header>

      {ch.units.length > 0 && (
        <details className="card toc">
          <summary><T k="units" /> ({ch.units.length})</summary>
          <ol>
            {ch.units.map((u) => (
              <li key={u.unit_id}>{u.verse_ids[0] ? <a href={`#${u.verse_ids[0]}`}>{u.title_hi}</a> : u.title_hi}{u.range && <span className="muted small"> ({u.range})</span>}</li>
            ))}
          </ol>
        </details>
      )}

      {ch.range_notes?.length ? (
        <details className="card">
          <summary><T k="range_notes" /></summary>
          {ch.range_notes.map((r, i) => <p key={i}><b>{r.range}</b> — {r.text_hi}</p>)}
        </details>
      ) : null}

      {groups.map((g, gi) => (
        <section key={g.unit?.unit_id ?? `g${gi}`} className="unit">
          {g.unit && (
            <header className="unit-head">
              <h2>{g.unit.title_hi}</h2>
              {g.unit.summary_hi && <p className="muted">{g.unit.summary_hi}</p>}
            </header>
          )}
          {g.items.map((item) =>
            item.type === "verse" ? (
              <VerseBlock key={item.verse.verse_id} v={item.verse} index={item.index} chapterId={ch.content_id} />
            ) : (
              <details key={item.block.block_id} className="layer tika tika-block">
                <summary className="layer-label"><T k="tika" />{item.block.range ? ` (${item.block.range})` : ""}{item.block.title_hi ? ` — ${item.block.title_hi}` : ""}</summary>
                {item.block.entries.map((e) => <p key={e.commentary_id}><b>{e.label_hi}:</b> {e.text_hi}</p>)}
              </details>
            ),
          )}
        </section>
      ))}

      {ch.colophon && <p className="sanskrit colophon">{ch.colophon}</p>}

      {ch.study_aids?.map((a) => (
        <section key={a.aid_id} className="card">
          <h3>{a.title_hi}</h3>
          {a.columns && a.rows ? (
            <div className="table-wrap"><table><thead><tr>{a.columns.map((c) => <th key={c}>{c}</th>)}</tr></thead><tbody>{a.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody></table></div>
          ) : null}
          {a.steps && <ol>{a.steps.map((s, i) => <li key={i}>{typeof s === "string" ? s : JSON.stringify(s)}</li>)}</ol>}
          {a.note_hi && <p className="muted">{a.note_hi}</p>}
        </section>
      ))}

      {ch.study_prompts?.length ? (
        <section className="card"><h3><T k="study_prompts" /></h3><ol>{ch.study_prompts.map((p, i) => <li key={i}>{p.prompt_hi}</li>)}</ol></section>
      ) : null}

      {ch.editorial_notes?.length ? <section className="card muted small">{ch.editorial_notes.map((n, i) => <p key={i}>{n}</p>)}</section> : null}

      {ch.sources.length > 0 && (
        <section className="card small">
          <h3><T k="sources" /></h3>
          <ul>{ch.sources.map((s, i) => <li key={i}>{s.url ? <a href={s.url} rel="noopener noreferrer" target="_blank">{s.name}</a> : s.name}{s.role && <span className="muted"> — {s.role}</span>}</li>)}</ul>
        </section>
      )}
      <ReadingTracker contentId={ch.content_id} verseIds={ch.verses.map((v) => v.verse_id)} />
    </div>
  );
}
