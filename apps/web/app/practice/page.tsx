import Link from "next/link";
import { Duo, Bi } from "@/components/bi";
import type { Metadata } from "next";
import { isPyqEntry, subjectName } from "@aaptakosha/core";
import { T } from "@/components/providers";
import { content, titleOf } from "@/lib/content";

export const metadata: Metadata = { title: "MCQ practice" };

export default function PracticePage() {
  const assessments = content.list("assessment");
  const subjects = content.practiceSubjects();
  const pyq = assessments.filter(isPyqEntry);
  const chapterTests = assessments.filter((a) => !isPyqEntry(a));
  return (
    <div className="stack">
      <h1><T k="practice_title" /></h1>
      <section className="grid-2">
        <Link href="/mock" className="card tile-big">
          <span className="tile-icon" aria-hidden>⏱</span>
          <b><T k="mock_test" /></b>
          <span className="muted small">{assessments.reduce((a, e) => a + (e.question_count ?? 0), 0)} <T k="questions" /></span>
        </Link>
        <div className="card">
          <h2 className="section-title"><T k="practice_by_subject" /></h2>
          <ul className="list">
            {subjects.map((s) => (
              <li key={s}>
                <Link href={`/practice/subject/${s}`}><Duo hi={subjectName(s, "hi")} en={subjectName(s, "en")} subClassName="muted small" /></Link>
              </li>
            ))}
          </ul>
        </div>
      </section>
      {pyq.length > 0 && (
        <section className="card" id="aiapget-pyq">
          <h2 className="section-title"><T k="aiapget_pyq" /></h2>
          <p className="muted small"><T k="aiapget_pyq_note" /></p>
          <ul className="list">
            {pyq.map((a) => (
              <li key={a.content_id}>
                <Link href={`/practice/${a.content_id}`}>{titleOf(a)}</Link> <span className="muted small">· {a.question_count} <T k="questions" /></span>
              </li>
            ))}
          </ul>
        </section>
      )}
      <section className="card">
        <h2 className="section-title"><Bi hi="अध्याय टेस्ट" en="Chapter tests" /></h2>
        <ul className="list">
          {chapterTests.map((a) => (
            <li key={a.content_id}>
              <Link href={`/practice/${a.content_id}`}>{titleOf(a)}</Link> <span className="muted small">· {a.question_count} <T k="questions" /></span>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
