import "server-only";
import type { PoolQuestion } from "@aaptakosha/core";
import type { VerseHint } from "@/components/quiz";
import { content, hrefFor, titleOf } from "./content";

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

export type RefLink = { href: string; label: string };

/**
 * Links for every `refs` id the given questions cite (verse ids like `charaka.sutra.02.005`, or whole
 * content ids), labelled "चरकसंहिता 2.5" style, for the answer review. Unknown refs are left out.
 */
export async function refLinksFor(questions: PoolQuestion[]): Promise<Record<string, RefLink>> {
  const out: Record<string, RefLink> = {};
  const refs = new Set(questions.flatMap((q) => q.refs ?? []));
  const byChapter = new Map<string, Set<string>>();
  for (const ref of refs) {
    const e = content.entry(ref);
    if (e) {
      const href = hrefFor(e);
      if (href) out[ref] = { href, label: titleOf(e) };
      continue;
    }
    // verse id = chapter content id + "." + verse label
    const chapterId = ref.slice(0, ref.lastIndexOf("."));
    if (content.entry(chapterId)?.kind !== "samhita_chapter") continue;
    if (!byChapter.has(chapterId)) byChapter.set(chapterId, new Set());
    byChapter.get(chapterId)!.add(ref);
  }
  for (const [chapterId, want] of byChapter) {
    const ch = await content.get(chapterId, "samhita_chapter");
    for (const v of ch.verses) {
      for (const key of [v.verse_id, v.legacy_id]) {
        if (key && want.has(key))
          out[key] = { href: `/samhita/${chapterId}#${v.verse_id}`, label: `${ch.text_title_hi} ${ch.chapter_no}.${v.label} · ${ch.title_hi}` };
      }
    }
  }
  return out;
}
