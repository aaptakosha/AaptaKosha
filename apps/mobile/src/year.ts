/**
 * The reader's professional year: chosen once after the first sign-in, kept in the account's
 * synced preferences (core year.ts), so every device knows it and nobody is asked twice.
 */
import { chosenYear, setPref, yearAsked, type ProfYear } from "@aaptakosha/core";
import { useApp } from "./providers";

export function useYear() {
  const { data, update } = useApp();
  return {
    year: chosenYear(data),
    asked: yearAsked(data),
    /** 1, 2 or 3 to pick a year; 0 for "not now", which is stored so the question is never asked again. */
    choose: (y: ProfYear | 0) => update((d) => setPref(d, "year", y)),
  };
}
