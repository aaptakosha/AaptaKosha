import { describe, expect, it } from "vitest";
import { availableLayers, effectiveLayer, parseReaderSettings, READER_DEFAULTS, showsLayer } from "../src/reader-settings";
import { normalizeSearch, rankSearch, searchDocs } from "../src/search";
import { dailyMcqPool, pickDailyMcq } from "../src/today";
import { ROADMAP } from "../src/roadmap";
import type { Assessment } from "../src/schema";

describe("reader settings", () => {
  it("defaults and clamps", () => {
    expect(parseReaderSettings(null)).toEqual(READER_DEFAULTS);
    expect(parseReaderSettings("not json")).toEqual(READER_DEFAULTS);
    const s = parseReaderSettings(JSON.stringify({ layer: "tika", shloka: 99, hindi: 1, lh: 2, tint: "night" }));
    expect(s).toEqual({ layer: "tika", shloka: 30, hindi: 15, lh: 2, tint: "night" });
    expect(parseReaderSettings({ layer: "nope", tint: "pink" })).toMatchObject({ layer: "vyakhya", tint: "patra" });
  });
  it("effective layer falls back to the deepest available", () => {
    const avail = availableLayers({ verses: [{ anuvad_hi: "x" }] });
    expect(avail).toEqual({ shloka: true, anuvad: true, vyakhya: false, tika: false });
    expect(effectiveLayer("tika", avail)).toBe("anuvad");
    expect(effectiveLayer("shloka", avail)).toBe("shloka");
    expect(showsLayer("anuvad", "vyakhya")).toBe(false);
    expect(showsLayer("tika", "anuvad")).toBe(true);
  });
});

describe("search", () => {
  it("normalises IAST and danda", () => {
    expect(normalizeSearch("Āyuṣ — वेद।।")).toBe("ayus वेद");
  });
  it("ranks title matches first and keeps verse links", () => {
    const docs = [
      ...searchDocs({ items: [["note", "Vata notes", "dosha", "/study/x"], ["chapter", "Vata", "Charaka", "/samhita/c.1"]] }),
      ...searchDocs({ chapters: [["c.1", "Charaka · 1"]], verses: [[0, "c.1.001", "1", "vata pitta", "वात"]] }),
    ];
    const r = rankSearch(docs, "vata");
    expect(r.map((d) => d.type)).toEqual(["chapter", "note", "verse"]);
    expect(r[2]).toMatchObject({ chapterId: "c.1", verseId: "c.1.001", href: "/samhita/c.1#c.1.001" });
    expect(rankSearch(docs, "  ")).toEqual([]);
  });
});

describe("today", () => {
  const set = (id: string, n: number) =>
    ({
      content_id: id,
      questions: Array.from({ length: n }, (_, i) => ({ question_id: `${id}.${i}`, prompt_hi: `q${i}`, options: [{ option_id: "a", text_hi: "A" }, { option_id: "b", text_hi: "B" }], correct_option_ids: i % 5 === 0 ? ["a", "b"] : ["a"] })),
    }) as unknown as Assessment;
  it("builds a month pool of single-answer questions and picks one per day", () => {
    const pool = dailyMcqPool([set("s1", 50), set("s2", 50)]);
    expect(pool.length).toBeLessThanOrEqual(31);
    expect(pool.every((q) => q.correct === "a")).toBe(true);
    expect(pickDailyMcq(pool, "2026-12-10")).toBe(pickDailyMcq(pool, "2026-12-10"));
    expect(pickDailyMcq(pool, "2026-12-10")).not.toBe(pickDailyMcq(pool, "2026-12-11"));
    expect(pickDailyMcq([], "2026-12-10")).toBeUndefined();
  });
  it("roadmap items have unique ids", () => {
    expect(new Set(ROADMAP.map((r) => r.id)).size).toBe(ROADMAP.length);
  });
});
