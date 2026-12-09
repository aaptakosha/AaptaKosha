import { parseMarkdown, type CalloutKind, type Span } from "@aaptakosha/core";
import { Fragment, type ReactNode } from "react";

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

/** Renders a study note with the shared core Markdown parser (same output as the mobile app). */
export function Markdown({ source }: { source: string }) {
  const blocks = parseMarkdown(source);
  return (
    <div className="prose">
      {blocks.map((b, i) => {
        switch (b.type) {
          case "heading": {
            const H = (`h${Math.min(b.level + 1, 6)}`) as "h2";
            return <H key={i}><Spans spans={b.spans} /></H>;
          }
          case "paragraph":
            return <p key={i}><Spans spans={b.spans} /></p>;
          case "list": {
            const L = b.ordered ? "ol" : "ul";
            return <L key={i}>{b.items.map((it, j) => <li key={j}><Spans spans={it} /></li>)}</L>;
          }
          case "quote":
            return <blockquote key={i} className="sanskrit-quote">{b.lines.map((l, j) => <p key={j}><Spans spans={l} /></p>)}</blockquote>;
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
                {b.lines.map((l, j) => (
                  <p key={j} className={shloka ? "callout-verse" : undefined} lang={shloka ? "sa" : undefined}><Spans spans={l} /></p>
                ))}
              </aside>
            );
          }
          case "table":
            return (
              <div key={i} className="table-wrap">
                <table>
                  <thead><tr>{b.header.map((h, j) => <th key={j}><Spans spans={h} /></th>)}</tr></thead>
                  <tbody>{b.rows.map((r, j) => <tr key={j}>{r.map((c, k) => <td key={k}><Spans spans={c} /></td>)}</tr>)}</tbody>
                </table>
              </div>
            );
          case "code":
            return <pre key={i}><code>{b.text}</code></pre>;
          case "image":
            // Plain <img>: note infographics are static SVGs in public/notes/img/ (no optimisation needed).
            return (
              <figure key={i} className="note-figure">
                <img src={b.src} alt={b.alt} loading="lazy" decoding="async" />
                {b.alt && <figcaption>{b.alt}</figcaption>}
              </figure>
            );
          case "hr":
            return <hr key={i} />;
        }
      })}
    </div>
  );
}
