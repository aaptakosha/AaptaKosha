import type { WrittenBlock } from "@aaptakosha/core";

const KIND_LABEL: Record<string, string> = { saq: "SAQ", laq: "LAQ", viva: "Viva" };

/**
 * SAQ / LAQ / viva practice carried by an assessment set (`assessment.written`).
 * The answer key (`explanation_hi`, `answer_points`) stays collapsed so the question can be
 * attempted first; a question still waiting for its answer shows the question alone.
 */
export function WrittenQuestions({ blocks }: { blocks: WrittenBlock[] }) {
  return (
    <div className="stack">
      {blocks.map((block, i) => (
        <section key={`${block.heading}-${i}`} className="card">
          <h3 className="section-title">{block.heading}</h3>
          <ol className="written-list">
            {block.questions.map((q) => (
              <li key={q.question_id} className="written-question">
                <p className="written-prompt">
                  <span className="pill small">{KIND_LABEL[q.kind] ?? q.kind}</span> {q.prompt_hi}
                </p>
                {q.explanation_hi || q.answer_points ? (
                  <details>
                    <summary className="muted small">Answer</summary>
                    {q.answer_points ? <p>{q.answer_points}</p> : null}
                    {q.explanation_hi ? <p className="muted small">{q.explanation_hi}</p> : null}
                  </details>
                ) : null}
              </li>
            ))}
          </ol>
        </section>
      ))}
    </div>
  );
}
