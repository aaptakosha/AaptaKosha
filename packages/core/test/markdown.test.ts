import { describe, expect, it } from "vitest";
import { parseInline, parseMarkdown, spansToText } from "../src/markdown";

describe("markdown", () => {
  it("parses headings, lists, quotes, tables and keeps Devanagari intact", () => {
    const md = [
      "# पदार्थ विज्ञान",
      "",
      "Intro with **bold** and *italic*.",
      "",
      "1. आयु",
      "2. शरीर",
      "",
      "> **शरीरेन्द्रियसत्त्वात्मसंयोगो धारि जीवितम् |**",
      "",
      "| दोष | महाभूत |",
      "|---|---|",
      "| वात | आकाश + वायु |",
      "",
      "---",
    ].join("\n");
    const b = parseMarkdown(md);
    expect(b.map((x) => x.type)).toEqual(["heading", "paragraph", "list", "quote", "table", "hr"]);
    expect(b[0]).toMatchObject({ level: 1, text: "पदार्थ विज्ञान" });
    const list = b[2] as Extract<(typeof b)[number], { type: "list" }>;
    expect(list.ordered).toBe(true);
    expect(spansToText(list.items[1]!)).toBe("शरीर");
    const table = b[4] as Extract<(typeof b)[number], { type: "table" }>;
    expect(spansToText(table.rows[0]![1]!)).toBe("आकाश + वायु");
  });
  it("splits inline formatting", () => {
    expect(parseInline("a **b** `c` *d*")).toEqual([
      { text: "a " },
      { text: "b", bold: true },
      { text: " " },
      { text: "c", code: true },
      { text: " " },
      { text: "d", italic: true },
    ]);
  });
});
