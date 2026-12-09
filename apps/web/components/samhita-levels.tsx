/**
 * Samhita level pages (server components): text (/samhita/<text>), sthana (/samhita/<text>/<division>)
 * and chapter hub (/samhita/<text>/<division>/<chapter>). The chapter reader stays at /samhita/<content_id>
 * (its parts at /samhita/<content_id>/<n>) and is the hub's Read tab.
 */
import Link from "next/link";
import { divisionGroups, samhitaPaths, type SamhitaStructure, type StructureChapter, type StructureDivision } from "@aaptakosha/core";
import { Bi } from "./bi";
import { Breadcrumbs, CardGrid, chips, CollectionCard, CoverCard, DraftLabel, type Chip, type Crumb } from "./cards";
import { ChapterHub } from "./chapter-hub";
import { ContinueLink } from "./progress-ring";
import { chapterPages } from "@/lib/chapter-pages";
import { content, titleOf } from "@/lib/content";
import { accentClass } from "@/lib/samhita-style";
import { stateOf, summaryOfDivision, summaryOfText } from "@/lib/structure";

const HOME: Crumb = { label: { en: "Home", hi: "होम" }, href: "/" };
const LIBRARY: Crumb = { label: { en: "Samhitas", hi: "संहिताएँ" }, href: samhitaPaths.library() };

export function textCrumb(t: SamhitaStructure, link = true): Crumb {
  return { label: { en: t.title.en, hi: t.title.sa }, href: link ? samhitaPaths.text(t.text_id) : undefined };
}
export function divisionCrumb(t: SamhitaStructure, d: StructureDivision, link = true): Crumb {
  return { label: { en: d.title.en, hi: d.title.sa }, href: link ? samhitaPaths.division(t.text_id, d.id) : undefined };
}
export function chapterCrumb(t: SamhitaStructure, d: StructureDivision, c: StructureChapter, link = true): Crumb {
  return { label: { en: `${c.label}. ${c.iast}`, hi: `${c.label}. ${c.sa}` }, href: link ? samhitaPaths.hub(t.text_id, d.id, c.slug) : undefined };
}
export const samhitaCrumbs = { HOME, LIBRARY };

const kindLabel = (d: StructureDivision) =>
  d.kind === "khanda" ? { en: "Khanda", hi: "खण्ड" } : d.kind === "group" ? { en: "Body system", hi: "शरीर-तन्त्र" } : { en: "Sthana", hi: "स्थान" };

// ------------------------------------------------------------------ text

export function TextLevel({ text: t }: { text: SamhitaStructure }) {
  const s = summaryOfText(t);
  const intro = content.introNote(t.text_id);
  const i = t.intro;
  const cover: Chip[] = [chips.chapters(s.written, s.total)];
  if (s.notes) cover.push(chips.notes(s.notes));
  if (s.mcq) cover.push(chips.mcq(s.mcq));
  return (
    <div className={`stack ${accentClass(t.text_id)}`}>
      <Breadcrumbs items={[HOME, LIBRARY, textCrumb(t, false)]} />
      <CoverCard
        accent={accentClass(t.text_id)}
        eyebrow={<Bi en="Samhita" hi="संहिता" />}
        sa={t.title.sa}
        en={t.title.en}
        tagline={t.tagline}
        chips={cover}
        progressIds={s.writtenIds}
        actions={
          <>
            {s.writtenIds.length ? <ContinueLink ids={s.writtenIds} /> : null}
            {intro ? <Link className="btn btn-ghost" href={`/study/${intro.content_id}`} prefetch={false}><Bi en="Full introduction" hi="विस्तृत परिचय" /></Link> : null}
          </>
        }
      >
        <div className="kcover-intro">
          <dl className="kfacts">
            <div style={{ gridColumn: "1 / -1" }}>
              <dt><Bi en="Author lineage" hi="ग्रन्थकार परम्परा" /></dt>
              <dd>
                <ol className="klineage">
                  {i.lineage.map((p) => (
                    <li key={p.en}>
                      <span className="who"><b lang="sa"><Bi en={p.en} hi={p.sa} /></b><small><Bi en={p.role.en} hi={p.role.hi} /></small></span>
                    </li>
                  ))}
                </ol>
              </dd>
            </div>
            <div><dt><Bi en="Period" hi="काल" /></dt><dd><Bi en={i.period.en} hi={i.period.hi} /></dd></div>
            <div><dt><Bi en="Structure" hi="संरचना" /></dt><dd><Bi en={i.structure.en} hi={i.structure.hi} /></dd></div>
            <div><dt><Bi en="Importance" hi="महत्त्व" /></dt><dd><Bi en={i.importance.en} hi={i.importance.hi} /></dd></div>
            {i.commentaries.length > 0 && (
              <div>
                <dt><Bi en="Main commentaries" hi="प्रमुख टीकाएँ" /></dt>
                <dd>
                  <ul>
                    {i.commentaries.map((c) => (
                      <li key={c.name.en}>
                        <b lang="sa"><Bi en={c.name.en} hi={c.name.sa} /></b> — <Bi en={c.author.en} hi={c.author.hi} />
                        {c.period ? <span className="muted"> (<Bi en={c.period.en} hi={c.period.hi} />)</span> : null}
                      </li>
                    ))}
                  </ul>
                </dd>
              </div>
            )}
            {i.exam_points.length > 0 && (
              <div style={{ gridColumn: "1 / -1" }}>
                <dt><Bi en="Exam points" hi="परीक्षा-उपयोगी बिन्दु" /></dt>
                <dd><ul>{i.exam_points.map((p) => <li key={p.en}><Bi en={p.en} hi={p.hi} /></li>)}</ul></dd>
              </div>
            )}
          </dl>
          {t.review_status === "ai_drafted" ? <DraftLabel /> : null}
        </div>
      </CoverCard>
      <section>
        <div className="kgroup-head"><h2><Bi en={t.divisions[0]?.kind === "khanda" ? "Khandas" : t.divisions[0]?.kind === "group" ? "Chapters by body system" : "Sthanas"} hi={t.divisions[0]?.kind === "khanda" ? "खण्ड" : t.divisions[0]?.kind === "group" ? "शरीर-तन्त्र के अनुसार अध्याय" : "स्थान"} /></h2></div>
        <CardGrid>
          {s.divisions.map((ds, n) => {
            const d = ds.division;
            const c: Chip[] = [chips.chapters(ds.written, ds.total)];
            if (ds.notes) c.push(chips.notes(ds.notes));
            if (ds.mcq) c.push(chips.mcq(ds.mcq));
            else if (ds.cards) c.push(chips.cards(ds.cards));
            return (
              <CollectionCard
                key={d.id}
                href={ds.live ? samhitaPaths.division(t.text_id, d.id) : undefined}
                number={String(n + 1)}
                sa={d.title.sa}
                en={d.title.en}
                sub={d.gloss}
                chips={c}
                progressIds={ds.writtenIds}
              />
            );
          })}
        </CardGrid>
      </section>
    </div>
  );
}

// -------------------------------------------------------------- division

function chapterChips(c: StructureChapter): Chip[] {
  const s = stateOf(c);
  const out: Chip[] = [];
  if (!s.written) out.push(chips.textSoon());
  if (s.notes.length) out.push(chips.notes(s.notes.length));
  if (s.links.mcq) out.push(chips.mcq(s.links.mcq));
  if (s.written && s.links.review_pending) out.push(chips.pending());
  if (s.links.cards) out.push(chips.cards(s.links.cards));
  if (s.written && s.links.verses && out.length < 2) out.unshift(chips.verses(s.links.verses));
  return out;
}

export function DivisionLevel({ text: t, division: d }: { text: SamhitaStructure; division: StructureDivision }) {
  const s = summaryOfDivision(d);
  const cover: Chip[] = [chips.chapters(s.written, s.total)];
  if (s.notes) cover.push(chips.notes(s.notes));
  if (s.mcq) cover.push(chips.mcq(s.mcq));
  return (
    <div className={`stack ${accentClass(t.text_id)}`}>
      <Breadcrumbs items={[HOME, LIBRARY, textCrumb(t), divisionCrumb(t, d, false)]} />
      <CoverCard
        accent={accentClass(t.text_id)}
        eyebrow={<><Bi en={t.title.en} hi={t.title.sa} /> · <Bi en={kindLabel(d).en} hi={kindLabel(d).hi} /></>}
        sa={d.title.sa}
        en={d.title.en}
        tagline={d.gloss}
        chips={cover}
        progressIds={s.writtenIds}
        actions={s.writtenIds.length ? <ContinueLink ids={s.writtenIds} /> : null}
      >
        {d.intro ? (
          <div className="kcover-intro">
            <p><Bi en={d.intro.en} hi={d.intro.hi} /></p>
            {d.groups?.length ? (
              <ul className="chip-row" aria-label="Groups">
                {d.groups.map((g) => <li key={g.from} className="kchip"><span lang="sa">{g.title.sa}</span> <span className="muted">{g.from === g.to ? g.from : `${g.from}–${g.to}`}</span></li>)}
              </ul>
            ) : null}
            {t.review_status === "ai_drafted" ? <DraftLabel /> : null}
          </div>
        ) : null}
      </CoverCard>
      {divisionGroups(d).map((g, gi) => (
        <section key={gi} className="kgroup">
          {g.title ? (
            <div className="kgroup-head">
              <h2 lang="sa">{g.title.title.sa}</h2>
              <span className="muted"><Bi en={g.title.gloss.en} hi={g.title.gloss.hi} /> · {g.title.from === g.title.to ? g.title.from : `${g.title.from}–${g.title.to}`}</span>
            </div>
          ) : (
            <div className="kgroup-head"><h2><Bi en="Chapters" hi="अध्याय" /></h2></div>
          )}
          <CardGrid>
            {g.chapters.map((c) => {
              const st = stateOf(c);
              return (
                <CollectionCard
                  key={c.slug}
                  href={st.live ? samhitaPaths.hub(t.text_id, d.id, c.slug) : undefined}
                  number={c.label}
                  sa={c.sa}
                  en={c.iast}
                  chips={chapterChips(c)}
                  progressIds={st.written ? [c.id] : undefined}
                />
              );
            })}
          </CardGrid>
        </section>
      ))}
    </div>
  );
}

// ------------------------------------------------------------ chapter hub

export async function ChapterHubLevel({ text: t, division: d, chapter: c }: { text: SamhitaStructure; division: StructureDivision; chapter: StructureChapter }) {
  const st = stateOf(c);
  const ch = st.written ? await content.get(c.id, "samhita_chapter") : undefined;
  const pages = ch ? chapterPages(ch) : [];
  const partOf = new Map<string, number>();
  pages.forEach((p, i) => p.verseIds.forEach((v) => partOf.set(v, i + 1)));
  const verseHref = (verseId: string) => `${samhitaPaths.read(c.id, partOf.get(verseId) ?? 1)}#${verseId}`;
  const label = (vid: string | undefined) => (vid && ch ? ch.verses.find((v) => v.verse_id === vid)?.label : undefined);
  const notes = st.notes.map((id) => content.entry(id)!).filter(Boolean);
  const noteStatus = new Map<string, string>();
  for (const e of notes)
    if (e.kind === "study_note") noteStatus.set(e.content_id, (await content.get(e.content_id, "study_note")).review_status);
  const sets = (st.links.sets ?? []).map((id) => content.entry(id)).filter((e) => e !== undefined);
  const decks = (st.links.decks ?? []).map((id) => content.entry(id)).filter((e) => e !== undefined);
  const idx = d.chapters.indexOf(c);
  const prev = d.chapters.slice(0, idx).reverse().find((x) => stateOf(x).live);
  const next = d.chapters.slice(idx + 1).find((x) => stateOf(x).live);

  const read = ch ? (
    <div className="stack">
      <div className="kcover-actions" style={{ marginTop: 0 }}>
        <ContinueLink ids={[c.id]} className="btn btn-large" />
      </div>
      <p className="muted small">
        <Bi en={`${ch.verses.length} verses`} hi={`${ch.verses.length} श्लोक`} />
        {ch.completeness !== "full" ? <> · <Bi en="partly in the library" hi="पुस्तकालय में आंशिक" /></> : null}
        {st.links.review_pending ? <> · <Bi en={`${st.links.review_pending} verses awaiting review`} hi={`${st.links.review_pending} श्लोकों की समीक्षा शेष`} /></> : null}
      </p>
      {pages.length > 1 && (
        <div>
          <h3 className="small"><Bi en="Parts" hi="भाग" /></h3>
          <ul className="hub-parts">
            {pages.map((p, i) => (
              <li key={i}>
                <Link className="chip" href={samhitaPaths.read(c.id, i + 1)} prefetch={false}>
                  <Bi en={`Part ${i + 1}`} hi={`भाग ${i + 1}`} />
                  {label(p.verseIds[0]) ? <span className="muted">&nbsp;· {label(p.verseIds[0])}–{label(p.verseIds[p.verseIds.length - 1])}</span> : null}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}
      {ch.units.length > 0 && (
        <details className="card toc">
          <summary><Bi en={`Units (${ch.units.length})`} hi={`इकाइयाँ (${ch.units.length})`} /></summary>
          <ol>
            {ch.units.map((u) => (
              <li key={u.unit_id}>{u.verse_ids[0] ? <a href={verseHref(u.verse_ids[0])}>{u.title_hi}</a> : u.title_hi}{u.range && <span className="muted small"> ({u.range})</span>}</li>
            ))}
          </ol>
        </details>
      )}
    </div>
  ) : (
    <div className="hub-empty">
      <p><Bi en="The Sanskrit text of this chapter is coming soon to the library." hi="इस अध्याय का मूल संस्कृत पाठ जल्द ही पुस्तकालय में आएगा।" /></p>
      {notes.length ? <p><a href="#notes"><Bi en="Read the study notes for this chapter →" hi="इस अध्याय के अध्ययन नोट्स पढ़ें →" /></a></p> : null}
    </div>
  );

  const notesPanel = notes.length ? (
    <ul className="hub-list">
      {notes.map((e) => (
        <li key={e.content_id}>
          <Link href={`/study/${e.content_id}`} prefetch={false}>
            <span lang="hi">{titleOf(e)}</span>
            <span className="muted">{noteStatus.get(e.content_id) === "source_checked" ? <Bi en="Source-checked" hi="स्रोत-जाँचा" /> : noteStatus.get(e.content_id) === "expert_reviewed" ? <Bi en="Expert-reviewed" hi="विशेषज्ञ-समीक्षित" /> : noteStatus.get(e.content_id) === "ai_drafted" ? <Bi en="AI-drafted" hi="AI-ड्राफ़्ट" /> : null}</span>
          </Link>
        </li>
      ))}
    </ul>
  ) : (
    <p className="hub-empty"><Bi en="Notes for this chapter are coming soon." hi="इस अध्याय के नोट्स जल्द आ रहे हैं।" /></p>
  );

  const practicePanel =
    sets.length || decks.length ? (
      <div className="stack">
        {st.links.mcq ? <p className="muted small"><Bi en={`${st.links.mcq} MCQs from this chapter`} hi={`इस अध्याय से ${st.links.mcq} MCQ`} /></p> : null}
        {sets.length > 0 && (
          <ul className="hub-list">
            {sets.map((e) => (
              <li key={e.content_id}>
                <Link href={`/practice/${e.content_id}`} prefetch={false}>
                  <span lang="hi">{titleOf(e)}</span>
                  {e.question_count ? <span className="muted"><Bi en={`${e.question_count} Q`} hi={`${e.question_count} प्रश्न`} /></span> : null}
                </Link>
              </li>
            ))}
          </ul>
        )}
        {decks.length > 0 && (
          <ul className="hub-list">
            {decks.map((e) => (
              <li key={e.content_id}>
                <Link href={`/flashcards?deck=${e.content_id}`} prefetch={false}>
                  <span lang="hi">🃏 {titleOf(e)}</span>
                  {st.links.cards ? <span className="muted"><Bi en={`${st.links.cards} cards from this chapter`} hi={`इस अध्याय से ${st.links.cards} कार्ड`} /></span> : null}
                </Link>
              </li>
            ))}
          </ul>
        )}
      </div>
    ) : (
      <p className="hub-empty"><Bi en="MCQs and flashcards for this chapter are coming soon." hi="इस अध्याय के MCQ और फ़्लैशकार्ड जल्द आ रहे हैं।" /></p>
    );

  const cover: Chip[] = chapterChips(c);
  return (
    <div className={`stack ${accentClass(t.text_id)}`}>
      <Breadcrumbs items={[HOME, LIBRARY, textCrumb(t), divisionCrumb(t, d), chapterCrumb(t, d, c, false)]} />
      <CoverCard
        accent={accentClass(t.text_id)}
        eyebrow={<><Bi en={t.title.en} hi={t.title.sa} /> · <Bi en={d.title.en} hi={d.title.sa} /> · {c.label}</>}
        sa={c.sa}
        en={c.iast}
        chips={cover}
        progressIds={st.written ? [c.id] : undefined}
      />
      <ChapterHub read={read} notes={notesPanel} practice={practicePanel} counts={{ notes: notes.length, practice: (st.links.mcq ?? 0) + (st.links.cards ?? 0) }} />
      {(prev || next) && (
        <nav className="chapter-nav chapter-nav-bottom" aria-label="Chapters">
          {prev ? (
            <Link href={samhitaPaths.hub(t.text_id, d.id, prev.slug)} className="chapter-nav-link prev" rel="prev" prefetch={false}>
              <span className="chapter-nav-dir">← <Bi en="Previous" hi="पिछला" /></span>
              <span className="chapter-nav-title" lang="sa">{prev.label}. {prev.sa}</span>
            </Link>
          ) : <span />}
          {next ? (
            <Link href={samhitaPaths.hub(t.text_id, d.id, next.slug)} className="chapter-nav-link next" rel="next" prefetch={false}>
              <span className="chapter-nav-dir"><Bi en="Next" hi="अगला" /> →</span>
              <span className="chapter-nav-title" lang="sa">{next.label}. {next.sa}</span>
            </Link>
          ) : <span />}
        </nav>
      )}
    </div>
  );
}
