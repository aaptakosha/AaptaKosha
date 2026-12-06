import Link from "next/link";
import type { Metadata } from "next";
import { subjectStats } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { content } from "@/lib/content";

export const metadata: Metadata = { title: "NCISM curriculum" };

export default async function CurriculumPage() {
  const curricula = await content.getMany("curriculum");
  return (
    <div className="stack">
      <h1><T k="curriculum_title" /></h1>
      {curricula.map((c) => (
        <section key={c.content_id} id={`year-${c.year}`} className="card year-section">
          <h2>{c.title_hi} <span className="muted">· {c.title_en}</span></h2>
          <p className="muted small">NCISM {c.version}</p>
          <ul className="subject-list">
            {c.subjects.map((s) => {
              const st = subjectStats(c, s.subject_id);
              return (
                <li key={s.subject_id}>
                  <Link href={`/curriculum/${c.year}/${s.subject_id}`} className="subject-link">
                    <span>
                      <b>{s.name_hi ?? s.name_en}</b>
                      <span className="muted small"> · {s.name_en} · {s.subject_id}</span>
                    </span>
                    <span className="muted small">
                      {st.topics} <T k="topics" />{st.linked ? <> · {st.linked} <T k="linked_content" /></> : null}
                    </span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
