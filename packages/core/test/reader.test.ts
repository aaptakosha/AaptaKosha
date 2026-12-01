import { describe, expect, it } from "vitest";
import { buildReaderGroups, chapterLayers, readingPercent } from "../src/reader";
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
