/**
 * The reader's professional year (1st, 2nd or 3rd BAMS).
 *
 * Asked once, right after the first sign-in, and kept in the account's synced preferences
 * (`prefs.year`): 1, 2 or 3, or 0 for "not now", so the question is never asked twice.
 * The year only changes ORDER — every year, subject and text stays reachable. Which subject
 * belongs to which year comes from the curriculum files, and which text carries which subject
 * from the registry, so nothing here lists a subject or a text.
 */
import type { Curriculum } from "./schema";
import type { UserData } from "./userdata";

export type ProfYear = 1 | 2 | 3;

/** The three NCISM professional years, in order. The third is the final one (internship follows). */
export const PROF_YEARS: readonly ProfYear[] = [1, 2, 3];

/** A stored pref value as a year: only 1, 2 and 3 count (0 means "asked and skipped"). */
export function parseProfYear(v: unknown): ProfYear | null {
  return v === 1 || v === 2 || v === 3 ? v : null;
}

/** The year the reader chose, or null when they have not chosen (or chose "not now"). */
export function chosenYear(data: UserData): ProfYear | null {
  return parseProfYear(data.prefs?.year?.value);
}

/** True once the reader has answered, including "not now" — the picker must not ask again. */
export function yearAsked(data: UserData): boolean {
  return data.prefs?.year !== undefined;
}

/** The chosen year's items first, everything else in the order it came in. */
export function yearFirst<T extends { year: number }>(items: readonly T[], year: ProfYear | null): T[] {
  if (!year) return [...items];
  return [...items].sort((a, b) => Number(b.year === year) - Number(a.year === year));
}

/** subject_id → curriculum year, read from the curriculum files. */
export function subjectYearMap(curricula: readonly Curriculum[]): Map<string, number> {
  const map = new Map<string, number>();
  for (const c of curricula) for (const s of c.subjects) if (!map.has(s.subject_id)) map.set(s.subject_id, c.year);
  return map;
}

/** The subject ids the chosen year teaches (empty when no year is chosen). */
export function yearSubjectIds(curricula: readonly Curriculum[], year: ProfYear | null): Set<string> {
  if (!year) return new Set();
  const c = curricula.find((x) => x.year === year);
  return new Set((c?.subjects ?? []).map((s) => s.subject_id));
}

/**
 * How many chapters of each Samhita text belong to the chosen year: the number the library
 * sorts on and the note it shows on a row. Texts with none are absent from the map.
 */
export function textYearCounts(
  chapters: readonly { text_id?: string; subject_ids?: string[] }[],
  subjectYears: ReadonlyMap<string, number>,
  year: ProfYear | null,
): Map<string, number> {
  const counts = new Map<string, number>();
  if (!year) return counts;
  for (const c of chapters) {
    if (!c.text_id) continue;
    if (!(c.subject_ids ?? []).some((s) => subjectYears.get(s) === year)) continue;
    counts.set(c.text_id, (counts.get(c.text_id) ?? 0) + 1);
  }
  return counts;
}
