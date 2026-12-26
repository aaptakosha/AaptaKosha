"use client";
/**
 * The reader's professional year on the website.
 *
 * The choice lives in the account's synced preferences (`prefs.year`, core year.ts), the same row
 * the Android app writes, so one answer holds on every device. 1, 2 or 3 is the year; 0 is
 * "not now", recorded so the question is asked once and stays changeable.
 */
import { chosenYear, setPref, yearAsked, type ProfYear } from "@aaptakosha/core";
import { useUserData } from "./providers";

export function useYear() {
  const { data, update, session, ready } = useUserData();
  return {
    /** The chosen year, or null when the reader has not chosen (or chose "not now"). */
    year: chosenYear(data),
    /** True once they have answered, including "not now": the picker must not ask again. */
    asked: yearAsked(data),
    /** True once this account's (or guest's) data has been read from the device. */
    ready,
    signedIn: !!session,
    /** 1, 2 or 3 to pick a year; 0 for "not now". */
    choose: (y: ProfYear | 0) => update((d) => setPref(d, "year", y)),
  };
}
