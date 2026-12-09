import type { Metadata } from "next";
import { MOCK_TEST, mockTestSize, questionPool } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { Quiz } from "@/components/quiz";
import { content } from "@/lib/content";
import { hintsFor } from "@/lib/quiz-data";

export const metadata: Metadata = { title: "Timed mock test" };

export default async function MockPage() {
  const assessments = await content.assessments();
  const pool = questionPool(assessments);
  return (
    <div className="stack">
      <h1><T k="mock_test" /></h1>
      <p className="muted"><Count n={mockTestSize(pool.length)} noun="questions" /> · {MOCK_TEST.secondsPerQuestion} s / question · spread across all chapters</p>
      <Quiz
        questions={pool}
        hints={await hintsFor(pool)}
        mode="mock"
        subjectIds={[...new Set(assessments.map((a) => a.subject_id))]}
        mock={MOCK_TEST}
      />
    </div>
  );
}
