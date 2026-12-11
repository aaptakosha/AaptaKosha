/**
 * Privacy and spam helpers shared by the website and the Android app (audit, 11 Dec 2026).
 * Error reports never keep query strings (they can carry search terms, tokens or codes);
 * the database strips them too (supabase/migrations/20261211000000_…).
 */

/** Removes "?query" and "#hash" from every URL or path in a string; a stack frame's :line:col is kept. */
export function stripQueryStrings(text: string): string {
  return text.replace(/((?:https?:\/\/|\/)[^\s?#'"()<>]*)[?#][^\s'"()<>:]*/g, "$1");
}

/** A page path without its query string or hash. */
export function pathOnly(path: string): string {
  return path.split("#")[0]!.split("?")[0]!;
}

/** People take a few seconds to write feedback; a form sent faster than this is treated as a bot. */
export const FEEDBACK_MIN_FILL_MS = 3000;

export function filledTooFast(openedAt: number, now: number = Date.now()): boolean {
  return now - openedAt < FEEDBACK_MIN_FILL_MS;
}
