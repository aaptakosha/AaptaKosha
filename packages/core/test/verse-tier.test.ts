import { describe, expect, it } from "vitest";
import { Verse, verseTierIssues } from "../src";

const base = { verse_id: "sarangadhara.madhyama.01.1", label: "1", kind: "verse" as const, sanskrit: "अथातः स्वरसः" };

describe("verse tier rules", () => {
  it("accepts an important shloka with every layer", () => {
    const v = Verse.parse({
      ...base,
      tier: "important",
      padaccheda_sa: "अथ अतः स्वरसः",
      anvaya_sa: "अथ अतः स्वरसः",
      shabdartha: [{ pada: "स्वरसः", artha_hi: "ताज़ा रस" }],
      bhavartha_hi: "पाँच कषाय कल्पनाएँ।",
      anuvad_hi: "अब स्वरस…",
    });
    expect(verseTierIssues(v)).toEqual([]);
  });
  it("accepts an important shloka without anvaya when the source gives none", () => {
    const v = Verse.parse({
      ...base,
      tier: "important",
      padaccheda_sa: "अथ अतः स्वरसः",
      shabdartha: [{ pada: "स्वरसः", artha_hi: "ताज़ा रस" }],
      anuvad_hi: "अब स्वरस…",
    });
    expect(verseTierIssues(v)).toEqual([]);
  });
  it("flags an important shloka missing layers", () => {
    const v = Verse.parse({ ...base, tier: "important", anuvad_hi: "अब" });
    expect(verseTierIssues(v)).toEqual([
      "important shloka missing padaccheda_sa",
      "important shloka missing shabdartha",
    ]);
  });
  it("flags an important shloka with neither anuvad nor bhavartha", () => {
    const v = Verse.parse({
      ...base,
      tier: "important",
      padaccheda_sa: "अथ अतः स्वरसः",
      shabdartha: [{ pada: "स्वरसः", artha_hi: "ताज़ा रस" }],
    });
    expect(verseTierIssues(v)).toEqual(["important shloka missing anuvad_hi or bhavartha_hi"]);
  });
  it("needs anuvad on an unimportant shloka and a tier on study layers", () => {
    expect(verseTierIssues(Verse.parse({ ...base, tier: "unimportant" }))).toEqual(["unimportant shloka missing anuvad_hi"]);
    expect(verseTierIssues(Verse.parse({ ...base, bhavartha_hi: "x" }))).toEqual(["padaccheda/anvaya/shabdartha/bhavartha need a tier"]);
  });
  it("allows a Latin reading the verse itself retains in its Hindi layers", () => {
    const v = Verse.parse({
      ...base,
      tier: "important",
      sanskrit: "विनष्टं तच्चुक्रमभिधीयते",
      padaccheda_sa: "विनष्टम् | cukram | अभिधीयते",
      shabdartha: [{ pada: "cukra", artha_hi: "शुक्र-भेद" }],
      anuvad_hi: "उसे cukra कहते हैं।",
    });
    expect(verseTierIssues(v)).toEqual([]);
  });
  it("rejects transliteration in Sanskrit layers", () => {
    const v = Verse.parse({ ...base, tier: "unimportant", anuvad_hi: "अब", padaccheda_sa: "atha" });
    expect(verseTierIssues(v)).toContain("transliteration in padaccheda_sa");
  });
  it("rejects an unknown tier", () => {
    expect(Verse.safeParse({ ...base, tier: "major" }).success).toBe(false);
  });
});

describe("study note links", () => {
  it("accepts related samhita / assessment ids", async () => {
    const { StudyNote } = await import("../src");
    const n = StudyNote.parse({
      schema_version: 1, content_id: "note.rb.02-swarasa", kind: "study_note", title: "t", body_md: "# t",
      related: { samhita: "sarangadhara.madhyama.01", assessment: "rb.bhaishajya-kalpana.set-1" },
    });
    expect(n.related?.samhita).toBe("sarangadhara.madhyama.01");
    expect(StudyNote.safeParse({ ...n, related: { samhita: "Bad Id" } }).success).toBe(false);
  });
});
