import { groupSections, isShlokaGlossLine, parseMarkdown, type Block, type CalloutKind, type SectionLabel, type Span, type TableBlock } from "@aaptakosha/core";
import { Fragment, type ReactNode } from "react";
import { NoteExpandAll } from "./note-expand-all";

const CALLOUT_LABEL: Record<CalloutKind, { icon: string; label: string }> = {
  shloka: { icon: "ॐ", label: "श्लोक" },
  key: { icon: "★", label: "Key point" },
  memory: { icon: "◆", label: "Memory aid" },
  mistake: { icon: "⚠", label: "Common mistake" },
  exam: { icon: "✎", label: "Exam" },
  clinical: { icon: "✚", label: "Clinical" },
};

function Spans({ spans }: { spans: Span[] }) {
  return (
    <>
      {spans.map((s, i) => {
        const text = s.text.split("\n").map((line, j, arr) => (
          <Fragment key={j}>
            {line}
            {j < arr.length - 1 ? <br /> : null}
          </Fragment>
        ));
        let node: ReactNode = text;
        if (s.code) node = <code>{s.text}</code>;
        else {
          if (s.italic) node = <em>{node}</em>;
          if (s.bold) node = <strong>{node}</strong>;
        }
        if (s.highlight) node = <mark className="md-mark">{node}</mark>;
        return <Fragment key={i}>{node}</Fragment>;
      })}
    </>
  );
}

const LABEL_TEXT: Record<SectionLabel, string> = { must: "Must know", good: "Good to know" };

function Label({ label }: { label?: SectionLabel }) {
  return label ? <span className={`md-label md-label-${label}`}>{LABEL_TEXT[label]}</span> : null;
}

function headingTag(level: number) {
  return (`h${Math.min(level + 1, 6)}`) as "h2";
}

/**
 * Renders a study note with the shared core Markdown parser (same output as the mobile app).
 * Notes with 3+ `## ` sections fold each section into a native <details> (first / "In one look" open),
 * with an "Expand all" toggle; shorter notes render flat as before.
 */
export function Markdown({ source }: { source: string }) {
  const layout = groupSections(parseMarkdown(source));
  if (!layout.collapsible) return <div className="prose"><BlockList blocks={layout.head} titleH1 /></div>;
  return (
    <div className="prose">
      <BlockList blocks={layout.head} titleH1 />
      <NoteExpandAll />
      {layout.sections.map((s, i) => {
        const H = headingTag(s.heading.level);
        return (
          <details key={i} className="note-section" open={s.open}>
            <summary><H><Spans spans={s.heading.spans} /></H><Label label={s.heading.label} /></summary>
            <div className="note-section-body"><BlockList blocks={s.blocks} /></div>
          </details>
        );
      })}
    </div>
  );
}

function Table({ b }: { b: TableBlock }) {
  return (
    <div className="table-wrap">
      <table>
        <thead><tr>{b.header.map((h, j) => <th key={j}><Spans spans={h} /></th>)}</tr></thead>
        <tbody>{b.rows.map((r, j) => <tr key={j}>{r.map((c, k) => <td key={k}><Spans spans={c} /></td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}

/** `titleH1`: the note's own `# Title` (its first block) is the page's one <h1>; other headings shift down a level. */
function BlockList({ blocks, titleH1 = false }: { blocks: Block[]; titleH1?: boolean }) {
  return (
    <>
      {blocks.map((b, i) => {
        switch (b.type) {
          case "heading": {
            if (titleH1 && i === 0 && b.level === 1) return <h1 key={i} className="note-title"><Spans spans={b.spans} /></h1>;
            const H = headingTag(b.level);
            return <H key={i}><Spans spans={b.spans} />{b.label && <> <Label label={b.label} /></>}</H>;
          }
          case "paragraph":
            return <p key={i}><Spans spans={b.spans} /></p>;
          case "list": {
            const L = b.ordered ? "ol" : "ul";
            return <L key={i}>{b.items.map((it, j) => <li key={j}><Spans spans={it} /></li>)}</L>;
          }
          case "quote":
            return (
              <blockquote key={i} className="sanskrit-quote">
                {b.body
                  ? b.body.map((x, j) => (x.type === "table" ? <Table key={j} b={x} /> : <p key={j}><Spans spans={x.spans} /></p>))
                  : b.lines.map((l, j) => <p key={j}><Spans spans={l} /></p>)}
              </blockquote>
            );
          case "callout": {
            const meta = CALLOUT_LABEL[b.kind];
            const shloka = b.kind === "shloka";
            return (
              <aside key={i} className={`callout callout-${b.kind}`} role="note">
                <div className="callout-head">
                  <span className="callout-icon" aria-hidden="true">{meta.icon}</span>
                  <span className="callout-label">{meta.label}</span>
                  {b.title && <span className="callout-title"><Spans spans={b.title} /></span>}
                </div>
                {(b.body ?? b.lines.map((spans) => ({ type: "paragraph" as const, spans }))).map((x, j) => {
                  if (x.type === "table") return <Table key={j} b={x} />;
                  const verse = shloka && !isShlokaGlossLine(x.spans);
                  return <p key={j} className={verse ? "callout-verse" : shloka ? "callout-gloss" : undefined} lang={verse ? "sa" : undefined}><Spans spans={x.spans} /></p>;
                })}
              </aside>
            );
          }
          case "table":
            return <Table key={i} b={b} />;
          case "code":
            return <pre key={i}><code>{b.text}</code></pre>;
          case "image":
            // Plain <img>: note infographics are static SVGs in public/notes/img/ (no optimisation needed).
            return (
              <figure key={i} className="note-figure">
                {/* The scroll wrapper is the figure's own viewport: on a narrow screen the plate keeps a
                    legible floor width and pans inside this box, while the caption stays at column width. */}
                <div className="note-figure-scroll">
                  <img src={b.src} alt={b.alt} loading="lazy" decoding="async" />
                </div>
                {b.alt && <figcaption>{b.alt}</figcaption>}
              </figure>
            );
          case "hr":
            return <hr key={i} />;
        }
      })}
    </>
  );
}
