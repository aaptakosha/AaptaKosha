import { describe, expect, it } from "vitest";
import {
  chapterState,
  divisionGroups,
  divisionSummary,
  locateChapter,
  readProgress,
  SamhitaStructure,
  samhitaPaths,
  structureIssues,
  textSummary,
  type ProgressRecord,
} from "../src";

const text = SamhitaStructure.parse({
  text_id: "demo",
  order: 1,
  title: { sa: "डेमो", en: "Demo" },
  tagline: { en: "t", hi: "त" },
  review_status: "ai_drafted",
  intro: {
    lineage: [{ sa: "क", en: "Ka", role: { en: "author", hi: "रचयिता" } }],
    period: { en: "p", hi: "प" },
    structure: { en: "s", hi: "स" },
    importance: { en: "i", hi: "इ" },
    commentaries: [],
    exam_points: [],
  },
  divisions: [
    {
      id: "sutra",
      kind: "sthana",
      title: { sa: "सूत्र", en: "Sutra" },
      count: 3,
      groups: [
        { title: { sa: "अ", en: "A" }, gloss: { en: "A", hi: "अ" }, from: 1, to: 2 },
        { title: { sa: "ब", en: "B" }, gloss: { en: "B", hi: "ब" }, from: 3, to: 3 },
      ],
      chapters: [
        { no: 1, label: "1", slug: "1", id: "demo.sutra.01", sa: "प्रथम", iast: "Prathama", notes: ["note.a", "note.missing"] },
        { no: 2, label: "2", slug: "2", id: "demo.sutra.02", sa: "द्वितीय", iast: "Dvitīya" },
        { no: 3, label: "3", slug: "3", id: "demo.sutra.03", sa: "तृतीय", iast: "Tṛtīya" },
      ],
    },
    { id: "uttara", kind: "sthana", title: { sa: "उत्तर", en: "Uttara" }, count: 1, chapters: [{ no: 1, label: "1", slug: "1", id: "demo.uttara.01", sa: "क", iast: "Ka" }] },
  ],
});
const has = (id: string) => ["demo.sutra.01", "note.a"].includes(id);
const links = { "demo.sutra.02": { mcq: 4, sets: ["set"] } };

describe("samhita structure", () => {
  it("validates counts, slugs and groups", () => {
    expect(structureIssues(text)).toEqual([]);
    const bad = { ...text, divisions: [{ ...text.divisions[0]!, count: 4, groups: [{ ...text.divisions[0]!.groups![0]!, from: 2 }] }] };
    const issues = structureIssues(bad);
    expect(issues.some((i) => i.includes("count 4"))).toBe(true);
    expect(issues.some((i) => i.includes("does not continue"))).toBe(true);
  });

  it("marks chapters live when they have text, notes or practice", () => {
    const [c1, c2, c3] = text.divisions[0]!.chapters;
    expect(chapterState(c1!, has, links)).toMatchObject({ written: true, notes: ["note.a"], live: true });
    expect(chapterState(c2!, has, links)).toMatchObject({ written: false, live: true });
    expect(chapterState(c3!, has, links).live).toBe(false);
  });

  it("summarises divisions and texts", () => {
    const d = divisionSummary(text.divisions[0]!, has, links);
    expect(d).toMatchObject({ total: 3, written: 1, notes: 1, mcq: 4, live: true, writtenIds: ["demo.sutra.01"] });
    const t = textSummary(text, has, links);
    expect(t).toMatchObject({ total: 4, written: 1 });
    expect(t.divisions[1]!.live).toBe(false);
  });

  it("locates chapters and builds paths", () => {
    const loc = locateChapter([text], "demo.sutra.02");
    expect(loc?.division.id).toBe("sutra");
    expect(samhitaPaths.hub("demo", "sutra", loc!.chapter.slug)).toBe("/samhita/demo/sutra/2");
    expect(samhitaPaths.read("demo.sutra.01", 2)).toBe("/samhita/demo.sutra.01/2");
    expect(samhitaPaths.read("demo.sutra.01")).toBe("/samhita/demo.sutra.01");
  });

  it("groups chapters", () => {
    const g = divisionGroups(text.divisions[0]!);
    expect(g.map((x) => x.chapters.length)).toEqual([2, 1]);
    expect(divisionGroups(text.divisions[1]!)).toHaveLength(1);
  });

  it("computes reading progress", () => {
    const p: Record<string, ProgressRecord> = {
      a: { content_id: "a", status: "completed", percent: 100, updated_at: "" },
      b: { content_id: "b", status: "started", percent: 50, updated_at: "" },
    };
    expect(readProgress(["a", "b", "c", "d"], p)).toEqual({ read: 38, completed: 1, started: 2, total: 4 });
    expect(readProgress([], p).read).toBe(0);
  });
});
