import type { Metadata } from "next";
import { questionPool } from "@aaptakosha/core";
import { T } from "@/components/providers";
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
      <p className="muted">50 <T k="questions" /> · 60 s / question · spread across all chapters</p>
      <Quiz
        questions={pool}
        hints={await hintsFor(pool)}
        mode="mock"
        subjectIds={[...new Set(assessments.map((a) => a.subject_id))]}
        mock={{ count: 50, secondsPerQuestion: 60 }}
      />
    </div>
  );
}
