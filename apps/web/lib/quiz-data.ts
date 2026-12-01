import "server-only";
import type { PoolQuestion } from "@aaptakosha/core";
import type { VerseHint } from "@/components/quiz";
import { content } from "./content";

/** Short source-verse previews for every ref used by the given questions (shown with explanations). */
export async function hintsFor(questions: PoolQuestion[]): Promise<Record<string, VerseHint>> {
  const out: Record<string, VerseHint> = {};
  const chapterIds = new Set(questions.map((q) => q.chapter_ref).filter((x): x is string => !!x && content.entry(x)?.kind === "samhita_chapter"));
  for (const id of chapterIds) {
    const ch = await content.get(id, "samhita_chapter");
    const want = new Set(questions.filter((q) => q.chapter_ref === id).flatMap((q) => q.refs ?? []));
    for (const v of ch.verses) {
      for (const key of [v.verse_id, v.legacy_id]) {
        if (key && want.has(key)) out[key] = { chapter_id: id, label: v.label, sanskrit: v.sanskrit, anuvad_hi: v.anuvad_hi };
      }
    }
  }
  return out;
}
