import type { Metadata } from "next";
import { ExamCountdown } from "@/components/exam-countdown";
import { T } from "@/components/providers";
import { content, registry } from "@/lib/content";

/** Private to the learner (their exam dates and their progress), so it is not in the sitemap. */
export const metadata: Metadata = {
  title: "Exam countdown",
  description: "Set your exam date and see today's target from what is left in your own material.",
  robots: { index: false, follow: false },
};

export default async function ExamPage() {
  const curricula = await content.getMany("curriculum");
  return (
    <div className="stack">
      <h1><T k="exam_title" /></h1>
      <ExamCountdown entries={registry.entries} curricula={curricula} />
    </div>
  );
}
