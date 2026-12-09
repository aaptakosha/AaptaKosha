import Link from "next/link";
import { Duo, Bi } from "@/components/bi";
import type { Metadata } from "next";
import { assemblePapers, isPyqEntry, MOCK_TEST, mockTestSize, subjectName } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { content, titleOf } from "@/lib/content";

export const metadata: Metadata = { title: "MCQ practice" };

export default async function PracticePage() {
  const papers = assemblePapers(await content.getMany("assessment", isPyqEntry));
  const assessments = content.list("assessment");
  const subjects = content.practiceSubjects();
  const pyq = assessments.filter(isPyqEntry);
  const chapterTests = assessments.filter((a) => !isPyqEntry(a));
  // Whole bank (every assessment) vs the size of one mock test drawn from it.
  const bankSize = assessments.reduce((a, e) => a + (e.question_count ?? 0), 0);
  const mockSize = mockTestSize(bankSize);
  return (
    <div className="stack">
      <h1><T k="practice_title" /></h1>
      <section className="grid-2">
        <Link href="/mock" className="card tile-big">
          <span className="tile-icon" aria-hidden>⏱</span>
          <b><T k="mock_test" /></b>
          <span className="muted small"><Count n={mockSize} noun="questions" /> · {MOCK_TEST.secondsPerQuestion} s <T k="per_question" /></span>
          <span className="muted small"><T k="question_bank" />: <Count n={bankSize} noun="questions" /></span>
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
          {papers.length > 0 && (
            <>
              <h3><Bi hi="पूरा प्रश्नपत्र (समयबद्ध, +4 / −1)" en="Full paper (timed, +4 / −1)" /></h3>
              <ul className="list">
                {papers.map((p) => (
                  <li key={p.key}>
                    <Link href={`/practice/paper/${p.key}`}>{`${p.paper.exam} ${p.paper.year} ${p.paper.stream} (official NTA paper)`}</Link>{" "}
                    <span className="muted small">· {p.questions.length}/<Count n={p.paper.total_questions} noun="questions" /> · {p.paper.duration_minutes} min{p.paper.answer_key === "none" ? " · no official key" : ""}</span>
                  </li>
                ))}
              </ul>
              <h3><Bi hi="भागवार अभ्यास" en="Practice by part" /></h3>
            </>
          )}
          <ul className="list">
            {pyq.map((a) => (
              <li key={a.content_id}>
                <Link href={`/practice/${a.content_id}`}>{titleOf(a)}</Link> <span className="muted small">· <Count n={a.question_count ?? 0} noun="questions" /></span>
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
              <Link href={`/practice/${a.content_id}`}>{titleOf(a)}</Link> <span className="muted small">· <Count n={a.question_count ?? 0} noun="questions" /></span>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
