import { parseMarkdown, type Span } from "@aaptakosha/core";
import { Fragment } from "react";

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
        if (s.code) return <code key={i}>{s.text}</code>;
        if (s.bold && s.italic) return <strong key={i}><em>{text}</em></strong>;
        if (s.bold) return <strong key={i}>{text}</strong>;
        if (s.italic) return <em key={i}>{text}</em>;
        return <Fragment key={i}>{text}</Fragment>;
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
          case "hr":
            return <hr key={i} />;
        }
      })}
    </div>
  );
}
