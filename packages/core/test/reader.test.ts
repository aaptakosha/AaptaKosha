import { describe, expect, it } from "vitest";
import { buildReaderGroups, chapterLayers, hasStudyLayers, paginateReader, readerLayerPayload, readingPercent } from "../src/reader";
import { SamhitaChapter } from "../src/schema";

const chapter = SamhitaChapter.parse({
  schema_version: 1,
  content_id: "demo.sutra.01",
  kind: "samhita_chapter",
  text_id: "charaka",
  text_title_hi: "चरकसंहिता",
  section_id: "sutrasthana",
  section_title_hi: "सूत्रस्थान",
  chapter_no: 1,
  title_hi: "दीर्घञ्जीवितीय",
  completeness: "full",
  sources: [],
  units: [
    { unit_id: "demo.sutra.01.unit-01", title_hi: "आरम्भ", verse_ids: ["demo.sutra.01.1", "demo.sutra.01.2"] },
    { unit_id: "demo.sutra.01.unit-02", title_hi: "आगे", verse_ids: ["demo.sutra.01.3"] },
  ],
  verses: [
    { verse_id: "demo.sutra.01.1", label: "1", kind: "verse", sanskrit: "अथातो", anuvad_hi: "अब", vyakhya_hi: "भूमिका" },
    { verse_id: "demo.sutra.01.2", label: "2", kind: "verse", sanskrit: "इति ह", anuvad_hi: "ऐसा" },
    { verse_id: "demo.sutra.01.3", label: "3", kind: "verse", sanskrit: "दीर्घं", tika_block_ids: ["t1"] },
    { verse_id: "demo.sutra.01.4", label: "4", kind: "verse", sanskrit: "जीवितम्" },
  ],
  tika_blocks: [
    { block_id: "t1", entries: [{ commentary_id: "x", label_hi: "टीका", text_hi: "..." }], verse_ids: ["demo.sutra.01.2", "demo.sutra.01.3"] },
    { block_id: "orphan", entries: [], verse_ids: [] },
  ],
});

describe("reader", () => {
  it("keeps verse order, groups by unit and places range commentary after its last verse", () => {
    const groups = buildReaderGroups(chapter);
    expect(groups.map((g) => g.unit?.unit_id)).toEqual(["demo.sutra.01.unit-01", "demo.sutra.01.unit-02", undefined]);
    const second = groups[1]!.items.map((i) => (i.type === "verse" ? i.verse.verse_id : i.block.block_id));
    // verse 4 has no unit, so it stays in reading order inside the previous group
    expect(second).toEqual(["demo.sutra.01.3", "t1", "demo.sutra.01.4"]);
    const flat = groups.flatMap((g) => g.items).filter((i) => i.type === "verse").map((i) => (i.type === "verse" ? i.index : -1));
    expect(flat).toEqual([0, 1, 2, 3]);
    expect(groups[2]!.items[0]).toMatchObject({ type: "tika_block" });
  });
  it("counts layers and progress", () => {
    expect(chapterLayers(chapter)).toEqual({ anuvad: 2, vyakhya: 1, tika: 1, total: 4 });
    expect(readingPercent(chapter, 1)).toBe(50);
    expect(readingPercent({ verses: [] }, 0)).toBe(100);
  });
});

describe("readerLayerPayload", () => {
  it("moves only the on-demand layers, verbatim, keyed by verse and block", () => {
    const ch = SamhitaChapter.parse({
      ...chapter,
      verses: [
        { ...chapter.verses[0], tier: "important", padaccheda_sa: "अथ अतः", anvaya_sa: "अथ अतः", shabdartha: [{ pada: "अथ", artha_hi: "अब" }], bhavartha_hi: "आरम्भ", tika: [{ commentary_id: "c", label_hi: "चक्रपाणि", author: "चक्रपाणिदत्त", text_hi: "टीका पाठ" }] },
        ...chapter.verses.slice(1),
      ],
    });
    const p = readerLayerPayload(ch);
    expect(p.v["demo.sutra.01.1"]).toEqual({ p: "अथ अतः", a: "अथ अतः", s: [["अथ", "अब"]], t: [["चक्रपाणि", "चक्रपाणिदत्त", "टीका पाठ"]] });
    expect(p.v["demo.sutra.01.2"]).toBeUndefined();
    expect(p.b.t1).toEqual([["टीका", "..."]]);
    expect(JSON.stringify(p)).not.toContain("आरम्भ"); // भावार्थ stays in the page
    expect(hasStudyLayers(ch.verses[0]!)).toBe(true);
    expect(hasStudyLayers(ch.verses[1]!)).toBe(false);
  });
});

describe("paginateReader", () => {
  const verse = (n: number) => ({ verse_id: `p.${n}`, label: String(n), kind: "verse" as const, sanskrit: "श्लोक" });
  const big = SamhitaChapter.parse({
    ...chapter,
    units: [
      { unit_id: "p.u1", title_hi: "एक", verse_ids: ["p.1", "p.2", "p.3"] },
      { unit_id: "p.u2", title_hi: "दो", verse_ids: Array.from({ length: 12 }, (_, i) => `p.${i + 4}`) },
      { unit_id: "p.u3", title_hi: "तीन", verse_ids: ["p.16", "p.17"] },
    ],
    verses: Array.from({ length: 17 }, (_, i) => verse(i + 1)),
    tika_blocks: [{ block_id: "tb", entries: [], verse_ids: ["p.9"] }],
  });
  const groups = buildReaderGroups(big);
  const weigh = (i: Parameters<Parameters<typeof paginateReader>[1]>[0]) => (i.type === "verse" ? 10 : 1);

  it("keeps a chapter within budget on one page", () => {
    const pages = paginateReader(groups, weigh, 1000);
    expect(pages).toHaveLength(1);
    expect(pages[0]!.verseIds).toHaveLength(17);
  });

  it("splits in order, keeps every verse exactly once and marks a cut unit as continued", () => {
    const pages = paginateReader(groups, weigh, 80);
    expect(pages.length).toBeGreaterThan(1);
    expect(pages.flatMap((p) => p.verseIds)).toEqual(big.verses.map((v) => v.verse_id));
    const cont = pages.slice(1).flatMap((p) => p.groups).filter((g) => g.continued);
    expect(cont.length).toBeGreaterThan(0);
    expect(cont.every((g) => g.unit?.unit_id === "p.u2")).toBe(true);
    // the range commentary stays right after its verse
    const flat = pages.flatMap((p) => p.groups.flatMap((g) => g.items.map((i) => (i.type === "verse" ? i.verse.verse_id : i.block.block_id))));
    expect(flat[flat.indexOf("p.9") + 1]).toBe("tb");
    for (const p of pages) expect(p.verseIds.length * 10).toBeLessThanOrEqual(80);
  });
});
