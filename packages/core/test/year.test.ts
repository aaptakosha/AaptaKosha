import { describe, expect, it } from "vitest";
import type { Curriculum } from "../src/schema";
import { emptyUserData, setPref } from "../src/userdata";
import { chosenYear, parseProfYear, subjectYearMap, textYearCounts, yearAsked, yearFirst, yearSubjectIds } from "../src/year";

const curriculum = (year: number, subjectIds: string[]): Curriculum =>
  ({ schema_version: 1, content_id: `curriculum.t.y${year}`, kind: "curriculum", curriculum_id: `t_${year}`, version: "1", year, title_hi: "x", title_en: "x", subjects: subjectIds.map((id) => ({ subject_id: id, name_en: id, name_hi: id, nodes: [] })) }) as unknown as Curriculum;

const curricula = [curriculum(1, ["S1", "S2"]), curriculum(2, ["S3"]), curriculum(3, ["S4", "S5"])];

describe("professional year", () => {
  it("reads only 1, 2 and 3 as a year", () => {
    expect(parseProfYear(1)).toBe(1);
    expect(parseProfYear(3)).toBe(3);
    expect(parseProfYear(0)).toBeNull();
    expect(parseProfYear("2")).toBeNull();
    expect(parseProfYear(undefined)).toBeNull();
  });

  it("knows the difference between not asked and answered with 'not now'", () => {
    expect(yearAsked(emptyUserData())).toBe(false);
    const skipped = setPref(emptyUserData(), "year", 0);
    expect(yearAsked(skipped)).toBe(true);
    expect(chosenYear(skipped)).toBeNull();
    const chosen = setPref(emptyUserData(), "year", 2);
    expect(chosenYear(chosen)).toBe(2);
  });

  it("puts the chosen year first and keeps the others in order", () => {
    const years = [{ year: 1 }, { year: 2 }, { year: 3 }];
    expect(yearFirst(years, 2).map((y) => y.year)).toEqual([2, 1, 3]);
    expect(yearFirst(years, 3).map((y) => y.year)).toEqual([3, 1, 2]);
    expect(yearFirst(years, null).map((y) => y.year)).toEqual([1, 2, 3]);
  });

  it("maps subjects to years from the curriculum, not from a list", () => {
    const map = subjectYearMap(curricula);
    expect(map.get("S1")).toBe(1);
    expect(map.get("S3")).toBe(2);
    expect(map.get("S5")).toBe(3);
    expect([...yearSubjectIds(curricula, 2)]).toEqual(["S3"]);
    expect(yearSubjectIds(curricula, null).size).toBe(0);
  });

  it("counts a text's chapters that belong to the chosen year", () => {
    const chapters = [
      { text_id: "charaka", subject_ids: ["S3"] },
      { text_id: "charaka", subject_ids: ["S1"] },
      { text_id: "sushruta", subject_ids: ["S1"] },
      { text_id: "bhavaprakasha", subject_ids: ["S3"] },
      { text_id: "tarka-sangraha" },
    ];
    const counts = textYearCounts(chapters, subjectYearMap(curricula), 2);
    expect(counts.get("charaka")).toBe(1);
    expect(counts.get("bhavaprakasha")).toBe(1);
    expect(counts.has("sushruta")).toBe(false);
    expect(textYearCounts(chapters, subjectYearMap(curricula), null).size).toBe(0);
  });
});
