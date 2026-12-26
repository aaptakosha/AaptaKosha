import type { Metadata } from "next";
import { deckCards, dravyaCards } from "@aaptakosha/core";
import { DashboardView } from "@/components/dashboard";
import { ExamSummaryCard } from "@/components/exam-countdown";
import { WeeklySummaryCard } from "@/components/weekly-summary";
import { T } from "@/components/providers";
import { YearControl } from "@/components/year-picker";
import { content, registry, titleOf } from "@/lib/content";

export const metadata: Metadata = { title: "Progress", description: "Your AaptaKosha study progress: chapters read, flashcards reviewed, MCQ scores and your study streak.", alternates: { canonical: "/progress" } };

export default async function ProgressPage() {
  const chapters = content.list("samhita_chapter");
  const decks = await content.decks();
  const dravya = await content.getMany("dravya_set");
  const curricula = await content.getMany("curriculum");
  const cardIds = [...decks.flatMap(deckCards), ...dravya.flatMap(dravyaCards)].map((c) => c.card_id);
  const titles = Object.fromEntries(chapters.map((e) => [e.content_id, titleOf(e)]));
  return (
    <div className="stack">
      <h1><T k="progress_title" /></h1>
      <YearControl />
      <WeeklySummaryCard chapterIds={chapters.map((e) => e.content_id)} />
      <ExamSummaryCard entries={registry.entries} curricula={curricula} />
      <DashboardView chapters={chapters} cardIds={cardIds} titles={titles} />
    </div>
  );
}
