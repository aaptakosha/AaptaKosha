import { ROADMAP, STATUS_LABEL, type RoadmapItem } from "@/lib/roadmap";
import { Bi } from "./bi";

export function RoadmapCards({ items = ROADMAP, headingLevel = 3 }: { items?: RoadmapItem[]; headingLevel?: 2 | 3 }) {
  const H = headingLevel === 2 ? "h2" : "h3";
  return (
    <ul className="roadmap-grid">
      {items.map((it) => (
        <li key={it.id} className={`rm-card rm-${it.status}`}>
          <span className={`status status-${it.status}`}>
            <span className="status-dot" aria-hidden />
            <Bi hi={STATUS_LABEL[it.status].hi} en={STATUS_LABEL[it.status].en} />
          </span>
          <H className="rm-title"><Bi hi={it.title.hi} en={it.title.en} /></H>
          <p className="rm-line"><Bi hi={it.line.hi} en={it.line.en} /></p>
          {it.when && <p className="rm-when"><Bi hi={it.when.hi} en={it.when.en} /></p>}
        </li>
      ))}
    </ul>
  );
}
