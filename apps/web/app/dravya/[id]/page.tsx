import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import type { ReactNode } from "react";
import type { MessageKey } from "@aaptakosha/core";
import { ByLocale } from "@/components/bi";
import { T } from "@/components/providers";
import { VerseActions } from "@/components/verse-actions";
import { dravyaSets } from "@/lib/dravya";
import "../dravya.css";

export const dynamicParams = false;

export async function generateStaticParams() {
  return (await dravyaSets()).flatMap((s) => s.items.map((d) => ({ id: d.dravya_id })));
}

type Params = { params: Promise<{ id: string }> };

async function find(id: string) {
  for (const set of await dravyaSets()) {
    const i = set.items.findIndex((x) => x.dravya_id === id);
    const d = set.items[i];
    if (d) return { set, d, prev: set.items[i - 1], next: set.items[i + 1] };
  }
  return undefined;
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { id } = await params;
  const hit = await find(id);
  if (!hit) return {};
  const { d } = hit;
  return {
    title: `${d.name_sa} (${d.name_en}) — Dravya`,
    description: `${d.name_sa} · ${d.botanical_name}${d.family ? ` (${d.family})` : ""}: rasa, guna, virya, vipaka, karma, gana and identification for BAMS Dravyaguna study.`,
    alternates: { canonical: `/dravya/${id}` },
  };
}

function Soon() {
  return <span className="chip chip-soon"><T k="coming_soon" /></span>;
}

function Row({ k, children }: { k: MessageKey; children: ReactNode }) {
  return (
    <div>
      <dt><T k={k} /></dt>
      <dd>{children ?? <Soon />}</dd>
    </div>
  );
}

const list = (v: readonly string[] | undefined, sep = ", ") => (v && v.length ? v.join(sep) : undefined);

function Section({ title, children }: { title: MessageKey; children: ReactNode }) {
  return (
    <section className="card dossier-section">
      <h2 className="section-title"><T k={title} /></h2>
      {children}
    </section>
  );
}

function Bullets({ items }: { items?: readonly string[] }) {
  if (!items?.length) return <Soon />;
  return <ul className="dossier-list">{items.map((x, i) => <li key={i}>{x}</li>)}</ul>;
}

export default async function DravyaDossier({ params }: Params) {
  const { id } = await params;
  const hit = await find(id);
  if (!hit) notFound();
  const { set, d, prev, next } = hit;
  const anchor = `${set.content_id}.${d.dravya_id}`;
  const fromAuthor = d.provenance?.includes("author_dravyaguna97");
  return (
    <article className="stack dossier">
      <nav className="crumbs"><Link href="/dravya"><T k="dravya_back" /></Link></nav>

      <header className="card dossier-head">
        {d.images?.[0] ? (
          <figure className="dossier-cover">
            <img src={d.images[0].src} alt={`${d.name_en} — ${d.images[0].part}`} width={640} height={480} decoding="async" fetchPriority="high" />
          </figure>
        ) : (
          <div className="dossier-cover dravya-photo-soon"><T k="dravya_no_photo" /></div>
        )}
        <div className="dossier-names">
          {d.ncism_order != null ? (
            <span className="pill"><T k="dravya_ncism_no" /> {d.ncism_order}</span>
          ) : d.syllabus === "supplementary" ? (
            <span className="pill pill-muted"><T k="dravya_supplementary" /></span>
          ) : null}
          <ByLocale
            hi={
              <>
                <h1 className="dossier-sa" lang="sa">{d.name_sa}</h1>
                <p className="dossier-sub">
                  <span lang="hi">{d.name_hi}</span> · {d.name_en}
                  {d.name_iast && <> · <span className="muted">{d.name_iast}</span></>}
                </p>
              </>
            }
            en={
              <>
                <h1 className="dossier-sa" lang="sa-Latn">{d.name_iast ?? d.name_en}</h1>
                <p className="dossier-sub">
                  {d.name_en} · <span lang="sa" className="muted">{d.name_sa}</span>
                  {d.name_hi && d.name_hi !== d.name_sa && <> · <span lang="hi" className="muted">{d.name_hi}</span></>}
                </p>
              </>
            }
          />
          <p className="botanical"><i>{d.botanical_name}</i>{d.family && <span className="muted"> · {d.family}</span>}</p>
          <div className="dossier-actions">
            <Link className="btn" href={`/flashcards?deck=deck.${set.content_id}&dravya=${d.dravya_id}`}>🃏 <T k="dravya_revise_one" /></Link>
            {next && <Link className="btn btn-ghost" href={`/dravya/compare?ids=${d.dravya_id},${next.dravya_id}`}><T k="dravya_compare" /></Link>}
          </div>
        </div>
      </header>

      <Section title="rasa_panchaka">
        <dl className="props">
          <Row k="rasa">{list(d.rasa)}</Row>
          <Row k="guna">{list(d.guna)}</Row>
          <Row k="virya">{d.virya}</Row>
          <Row k="vipaka">{d.vipaka}</Row>
          <Row k="prabhava">{list(d.prabhava)}</Row>
        </dl>
      </Section>

      <Section title="karma">
        <dl className="props">
          <Row k="karma">{list(d.karma)}</Row>
          <Row k="dosha_karma">{d.dosha_karma}</Row>
          <Row k="useful_part">{list(d.useful_part)}</Row>
          <Row k="gana">
            {d.gana ? (
              <>
                {d.gana.charaka && <span>Charaka: {d.gana.charaka.join(", ")}</span>}
                {d.gana.charaka && d.gana.sushruta && <br />}
                {d.gana.sushruta && <span>Sushruta: {d.gana.sushruta.join(", ")}</span>}
              </>
            ) : undefined}
          </Row>
          <Row k="paryaya">{list(d.paryaya)}</Row>
          <Row k="amayika_prayoga">{list(d.amayika_prayoga)}</Row>
          <Row k="matra">{list(d.matra, "; ")}</Row>
          <Row k="kalpa">{list(d.kalpa)}</Row>
        </dl>
        <p className="muted small"><T k="dravya_study_only" /></p>
      </Section>

      {d.shlokas && (
        <Section title="dravya_shlokas">
          {d.shlokas.map((s, i) => (
            <figure key={i} className="dossier-shloka">
              <blockquote className="sanskrit" lang="sa">{s.text_sa}</blockquote>
              <figcaption className="muted small">{s.ref}{s.status !== "verified" && <> — <T k="dravya_verify_verse" /></>}</figcaption>
            </figure>
          ))}
        </Section>
      )}

      <Section title="dravya_identification">
        {d.identification?.description_en && <p>{d.identification.description_en}</p>}
        <Bullets items={d.identification?.points_en} />
        {d.constituents_en && (
          <>
            <h3 className="dossier-h3"><T k="dravya_constituents" /></h3>
            <p>{d.constituents_en.join(", ")}</p>
          </>
        )}
      </Section>

      {d.images && d.images.length > 0 && (
        <Section title="dravya_photos">
          <div className="dossier-gallery">
            {d.images.map((img) => (
              <figure key={img.src}>
                <img src={img.src} alt={`${d.name_en} — ${img.part}`} loading="lazy" decoding="async" width={640} height={480} />
                <figcaption className="small muted">
                  <b>{img.part}</b> · <T k="dravya_photo_credit" />: {img.author} ·{" "}
                  <a href={img.licence_url} rel="license noopener" target="_blank">{img.licence}</a> ·{" "}
                  <a href={img.source_url} rel="noopener" target="_blank">{img.source_name}</a>
                </figcaption>
              </figure>
            ))}
          </div>
        </Section>
      )}

      {(d.exam_points_en || d.viva_en) && (
        <Section title="dravya_exam_points">
          <Bullets items={d.exam_points_en} />
          {d.viva_en && (
            <>
              <h3 className="dossier-h3"><T k="dravya_viva" /></h3>
              <Bullets items={d.viva_en} />
            </>
          )}
        </Section>
      )}

      <footer className="card dossier-source small">
        <p><b><T k="source" />:</b> {d.source}</p>
        {fromAuthor && <p className="muted">🌿 <T k="dravya_from_author" /> (Dravyaguna 97).</p>}
        <p className="muted"><T k="starter_note" /></p>
        <VerseActions contentId={set.content_id} verseId={anchor} label={d.name_sa} />
      </footer>

      <nav className="dossier-nav">
        {prev ? <Link href={`/dravya/${prev.dravya_id}`}>← {prev.name_sa}</Link> : <span />}
        {next ? <Link href={`/dravya/${next.dravya_id}`}>{next.name_sa} →</Link> : <span />}
      </nav>
    </article>
  );
}
