import type { Metadata } from "next";
import { MOCK_TEST, mockTestSize, questionPool } from "@aaptakosha/core";
import { Count, T } from "@/components/providers";
import { MockLoader } from "@/components/mock-loader";
import { content } from "@/lib/content";

export const metadata: Metadata = { title: "Timed mock test", description: "Timed BAMS mock test: a fresh mix of MCQs from every AaptaKosha practice set, scored with answers and explanations at the end.", alternates: { canonical: "/mock" } };

export default async function MockPage() {
  const assessments = await content.assessments();
  const pool = questionPool(assessments);
  return (
    <div className="stack">
      <h1><T k="mock_test" /></h1>
      <p className="muted"><Count n={mockTestSize(pool.length)} noun="questions" /> · {MOCK_TEST.secondsPerQuestion} s / question · spread across all chapters</p>
      <MockLoader subjectIds={[...new Set(assessments.map((a) => a.subject_id))]} mock={MOCK_TEST} />
    </div>
  );
}
