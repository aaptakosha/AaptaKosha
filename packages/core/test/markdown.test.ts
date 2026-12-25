import { describe, expect, it } from "vitest";
import { groupSections, imageSources, isShlokaGlossLine, markdownToPlainText, parseInline, parseMarkdown, pngTwin, spansToText, type Block } from "../src/markdown";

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

  it("parses ==highlight== alone and combined with bold/italic/code", () => {
    expect(parseInline("a ==b== c")).toEqual([{ text: "a " }, { text: "b", highlight: true }, { text: " c" }]);
    expect(parseInline("==**वात** दोष==")).toEqual([
      { text: "वात", highlight: true, bold: true },
      { text: " दोष", highlight: true },
    ]);
    expect(parseInline("**x ==y==**")).toEqual([{ text: "x ", bold: true }, { text: "y", bold: true, highlight: true }]);
    expect(parseInline("*==y==*")).toEqual([{ text: "y", italic: true, highlight: true }]);
    expect(parseInline("`a ==b==`")).toEqual([{ text: "a ==b==", code: true }]);
    // not highlights
    expect(parseInline("a == b")).toEqual([{ text: "a == b" }]);
    expect(parseInline("x == y == z")).toEqual([{ text: "x == y == z" }]);
    expect(parseInline("**snake_case_name**")).toEqual([{ text: "snake_case_name", bold: true }]);
  });
  it("highlights inside tables, lists and quotes", () => {
    const b = parseMarkdown(["- ==a==", "", "> ==b==", "", "| h |", "|---|", "| ==c== |"].join("\n"));
    expect(b.map((x) => x.type)).toEqual(["list", "quote", "table"]);
    expect((b[0] as Extract<Block, { type: "list" }>).items[0]).toEqual([{ text: "a", highlight: true }]);
    expect((b[1] as Extract<Block, { type: "quote" }>).lines[0]).toEqual([{ text: "b", highlight: true }]);
    expect((b[2] as Extract<Block, { type: "table" }>).rows[0]![0]).toEqual([{ text: "c", highlight: true }]);
  });
  it("parses callouts with optional title, case-insensitively", () => {
    const b = parseMarkdown(
      ["> [!SHLOKA] च. सू. १/४१", "> हिताहितं सुखं दुःखम्", "> आयुस्तस्य हिताहितम्", "", "> [!key]", "> **Point**", "", "> [!Clinical] ==Case=="].join("\n"),
    );
    expect(b).toEqual([
      {
        type: "callout",
        kind: "shloka",
        title: [{ text: "च. सू. १/४१" }],
        lines: [[{ text: "हिताहितं सुखं दुःखम्" }], [{ text: "आयुस्तस्य हिताहितम्" }]],
      },
      { type: "callout", kind: "key", lines: [[{ text: "Point", bold: true }]] },
      { type: "callout", kind: "clinical", title: [{ text: "Case", highlight: true }], lines: [] },
    ]);
    for (const k of ["MEMORY", "MISTAKE", "EXAM"]) expect(parseMarkdown(`> [!${k}] t\n> x`)[0]).toMatchObject({ type: "callout", kind: k.toLowerCase() });
  });
  it("keeps plain and unknown-type blockquotes as quotes", () => {
    expect(parseMarkdown("> a\n> **b**")).toEqual([{ type: "quote", lines: [[{ text: "a" }], [{ text: "b", bold: true }]] }]);
    expect(parseMarkdown("> [!NOTE] hi\n> x")).toEqual([{ type: "quote", lines: [[{ text: "[!NOTE] hi" }], [{ text: "x" }]] }]);
    expect(parseMarkdown("> text [!KEY] later")[0]!.type).toBe("quote");
  });
  it("plain-text extraction strips == and [!TYPE] markers", () => {
    const txt = markdownToPlainText("# ==शीर्षक==\n\n> [!EXAM] **Q** 2023\n> ==answer==\n\nSee ==this==.");
    expect(txt).toBe("शीर्षक\n\nQ 2023\nanswer\n\nSee this.");
    expect(txt).not.toMatch(/==|\[!/);
  });
  it("parses a line holding only ![caption](/notes/img/x.svg) as an image block", () => {
    const b = parseMarkdown(["Intro text", "![षट्क्रियाकाल — six stages](/notes/img/rn-04-kriyakala.svg)", "After"].join("\n"));
    expect(b).toEqual([
      { type: "paragraph", spans: [{ text: "Intro text" }] },
      { type: "image", src: "/notes/img/rn-04-kriyakala.svg", alt: "षट्क्रियाकाल — six stages" },
      { type: "paragraph", spans: [{ text: "After" }] },
    ]);
    expect(parseMarkdown("  ![](/notes/img/a-b_c.1.svg)  ")).toEqual([{ type: "image", src: "/notes/img/a-b_c.1.svg", alt: "" }]);
  });
  it("leaves other image-like text as paragraphs", () => {
    for (const md of [
      "see ![x](/notes/img/a.svg) inline",
      "![x](https://example.com/a.svg)",
      "![x](/notes/img/../secret.svg)",
      "![x](/notes/img/a.svg) trailing",
    ])
      expect(parseMarkdown(md)[0]!.type).toBe("paragraph");
  });
  it("accepts a raster plate as an image block", () => {
    expect(parseMarkdown("![x](/notes/img/a.png)")).toEqual([{ type: "image", src: "/notes/img/a.png", alt: "x" }]);
    expect(parseMarkdown("![x](/notes/img/a.jpg)")).toEqual([{ type: "image", src: "/notes/img/a.jpg", alt: "x" }]);
  });
  it("plain text uses the image caption; imageSources/pngTwin", () => {
    const md = "# T\n\n![Tridosha zones](/notes/img/ks-03-tridosha-zones.svg)\n\n![](/notes/img/b.svg)";
    expect(markdownToPlainText(md)).toBe("T\n\nTridosha zones");
    expect(imageSources(md)).toEqual(["/notes/img/ks-03-tridosha-zones.svg", "/notes/img/b.svg"]);
    expect(pngTwin("/notes/img/b.svg")).toBe("/notes/img/b.png");
  });
  it("lifts a Must know / Good to know tag off a heading", () => {
    expect(parseMarkdown("## 4. गुण · Must know")[0]).toMatchObject({ type: "heading", level: 2, text: "4. गुण", label: "must" });
    expect(parseMarkdown("### रञ्जक — Good to know")[0]).toMatchObject({ text: "रञ्जक", label: "good" });
    const plain = parseMarkdown("## Must know list")[0]!;
    expect(plain).toMatchObject({ text: "Must know list" });
    expect("label" in plain).toBe(false);
  });
  it("groups ## sections: title/preamble in head, first and 'In one look' open, others closed", () => {
    const md = ["# Title", "> intro", "---", "## 1. In one look · Must know", "a", "---", "## 2. Terms", "b", "## 3. Core · Good to know", "### sub", "c"].join("\n");
    const l = groupSections(parseMarkdown(md));
    expect(l.collapsible).toBe(true);
    expect(l.head.map((b) => b.type)).toEqual(["heading", "quote"]);
    expect(l.sections.map((s) => [s.heading.text, s.heading.label, s.open])).toEqual([
      ["1. In one look", "must", true],
      ["2. Terms", undefined, false],
      ["3. Core", "good", false],
    ]);
    expect(l.sections[0]!.blocks.map((b) => b.type)).toEqual(["paragraph"]);
    expect(l.sections[2]!.blocks.map((b) => b.type)).toEqual(["heading", "paragraph"]);
  });
  it("leaves short notes flat (backwards compatible)", () => {
    const blocks = parseMarkdown("# T\n\n## A\n\nx\n\n## B\n\ny");
    const l = groupSections(blocks);
    expect(l.collapsible).toBe(false);
    expect(l.head).toEqual(blocks);
    expect(groupSections(parseMarkdown("just text")).collapsible).toBe(false);
  });
  it("tells SHLOKA gloss lines from verse lines", () => {
    expect(isShlokaGlossLine(parseInline("वायुः पित्तं कफश्चेति त्रयो दोषाः समासतः।"))).toBe(false);
    expect(isShlokaGlossLine(parseInline("**पदच्छेद:** वायुः पित्तं"))).toBe(true);
    expect(isShlokaGlossLine(parseInline("*English:* In brief"))).toBe(true);
    expect(isShlokaGlossLine(parseInline("(In brief …)"))).toBe(true);
  });

  it("parses tables inside a blockquote (and a callout) as tables, keeping the text lines in order", () => {
    const md = [
      "> 🔑 **KEY** — ऋतु wheel (text version)",
      ">",
      "> | ऋतु | काल | दोष event |",
      "> |---|---|---|",
      "> | शिशिर | आदान | कफ सञ्चय |",
      "> | वसन्त | आदान | कफ प्रकोप |",
      "> after the table",
      "",
      "> [!KEY] Quick table",
      "> | | Modern | आयुर्वेद |",
      "> |---|---|---|",
      "> | Source | marrow | रस धातु |",
    ].join("\n");
    const b = parseMarkdown(md);
    expect(b.map((x) => x.type)).toEqual(["quote", "callout"]);
    const q = b[0] as Extract<Block, { type: "quote" }>;
    expect(q.body?.map((x) => x.type)).toEqual(["paragraph", "table", "paragraph"]);
    const t = q.body![1] as Extract<Block, { type: "table" }>;
    expect(t.header.map(spansToText)).toEqual(["ऋतु", "काल", "दोष event"]);
    expect(t.rows).toHaveLength(2);
    expect(spansToText(t.rows[1]![2]!)).toBe("कफ प्रकोप");
    expect(q.lines.some((l) => spansToText(l).includes("|---"))).toBe(false);
    const c = b[1] as Extract<Block, { type: "callout" }>;
    expect(c.kind).toBe("key");
    expect(c.body?.map((x) => x.type)).toEqual(["table"]);
    expect((c.body![0] as Extract<Block, { type: "table" }>).header.map(spansToText)).toEqual(["", "Modern", "आयुर्वेद"]);
    const plain = markdownToPlainText(md);
    expect(plain).toContain("शिशिर | आदान | कफ सञ्चय");
    expect(plain).not.toContain("|---");
  });

  it("leaves a quote with pipes but no table separator as plain lines", () => {
    const b = parseMarkdown("> **धारि जीवितम् |**\n> नित्यगश्चानुबन्धश्च पर्यायैरायुरुच्यते ||");
    const q = b[0] as Extract<Block, { type: "quote" }>;
    expect(q.body).toBeUndefined();
    expect(q.lines).toHaveLength(2);
  });
});
