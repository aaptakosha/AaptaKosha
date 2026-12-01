/** Calendar-day helpers. A "day key" is YYYY-MM-DD in the learner's local time. */

const DAY_MS = 24 * 60 * 60 * 1000;

export function dayKey(date: Date = new Date()): string {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, "0");
  const d = String(date.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

/** Parse a day key as a UTC midnight timestamp (used only for day arithmetic). */
export function dayKeyToUtc(key: string): number {
  const [y, m, d] = key.split("-").map(Number);
  if (!y || !m || !d) throw new Error(`invalid day key: ${key}`);
  return Date.UTC(y, m - 1, d);
}

export function addDays(key: string, days: number): string {
  const t = new Date(dayKeyToUtc(key) + days * DAY_MS);
  return t.toISOString().slice(0, 10);
}

export function daysBetween(fromKey: string, toKey: string): number {
  return Math.round((dayKeyToUtc(toKey) - dayKeyToUtc(fromKey)) / DAY_MS);
}

export function addDaysToDate(date: Date, days: number): Date {
  return new Date(date.getTime() + days * DAY_MS);
}
