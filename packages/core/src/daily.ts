/** Deterministic "shloka of the day": every learner sees the same verse on a given day. */
import type { DailyShlokaSet } from "./schema";
import { dayKey, dayKeyToUtc } from "./dates";
import { hashString } from "./random";

export function dailyIndex(length: number, day: string = dayKey()): number {
  if (length <= 0) throw new Error("daily shloka set is empty");
  const dayNumber = Math.floor(dayKeyToUtc(day) / 86_400_000);
  // Walk the list with a stride coprime to its length so consecutive days jump around the texts.
  const stride = pickStride(length);
  const offset = hashString("aaptakosha-daily") % length;
  return (offset + dayNumber * stride) % length;
}

function gcd(a: number, b: number): number {
  return b === 0 ? a : gcd(b, a % b);
}

function pickStride(n: number): number {
  for (let s = Math.max(1, Math.floor(n * 0.38)); s < n; s++) if (gcd(s, n) === 1) return s;
  return 1;
}

export function pickDailyShloka(set: DailyShlokaSet, day: string = dayKey()) {
  return set.items[dailyIndex(set.items.length, day)]!;
}
