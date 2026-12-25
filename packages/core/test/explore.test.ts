import { describe, expect, it } from "vitest";
import {
  BAMS_YEARS,
  chapterResources,
  DAILY_GOAL_ACTIVITIES,
  EXPLORE_SECTIONS,
  findNode,
  greetingKey,
  pickDailyQuestions,
  samhitaSthanas,
  siblingChapters,
  adjacentChapters,
  sthanaTitle,
  subjectPapers,
  todayActivities,
  unitOverview,
} from "../src/explore";
import { DEFAULT_LOCALE, MESSAGES } from "../src/i18n";
import { emptyUserData, markStudied } from "../src/userdata";
import type { CurriculumNode, RegistryEntry } from "../src/schema";

const ch = (id: string, text: string, section: string, no: number): RegistryEntry => ({
  content_id: id,
  kind: "samhita_chapter",
  path: `${id}.json`,
  text_id: text,
  section_id: section,
  chapter_no: no,
  order: no,
});

describe("explore sections", () => {
  it("has unique ids and routes, with the requested sections", () => {
    const ids = EXPLORE_SECTIONS.map((s) => s.id);
    expect(new Set(ids).size).toBe(ids.length);
    expect(ids).toEqual(expect.arrayContaining(["samhita", "bams", "exams", "daily-shloka", "revise", "dravya", "tools", "saved", "community", "news"]));
    for (const s of EXPLORE_SECTIONS) expect(s.route.startsWith("/")).toBe(true);
  });
  it("has three BAMS professional years; the third is the final one (NCISM)", () => {
    expect(BAMS_YEARS.map((y) => y.year)).toEqual([1, 2, 3]);
    expect(BAMS_YEARS[2]?.title.en).toBe("Third (Final) Professional BAMS");
  });
});

describe("i18n", () => {
  it("defaults to English and has every key in Hindi", () => {
    expect(DEFAULT_LOCALE).toBe("en");
    expect(Object.keys(MESSAGES.hi).sort()).toEqual(Object.keys(MESSAGES.en).sort());
  });
});

describe("BAMS tree", () => {
  const subject = {
    subject_id: "S",
    name_en: "S",
    nodes: [
      { node_id: "p1", node_type: "paper", code: "I", name: "Paper I", status: "x", children: [
        { node_id: "c1", node_type: "chapter", code: "1", name: "One", status: "x", content_ids: ["n1", "q1"], children: [
          { node_id: "c1a", node_type: "topic", code: "1.1", name: "Sub", status: "x", content_ids: ["s1", "n1"] },
        ] },
        { node_id: "c2", node_type: "chapter", code: "2", name: "Two", status: "x", content_ids: ["d1"] },
      ] },
      { node_id: "p2", node_type: "paper", code: "II", name: "Paper II", status: "x", children: [] },
    ] as CurriculumNode[],
  };
  const entries: Record<string, RegistryEntry> = {
    n1: { content_id: "n1", kind: "study_note", path: "n", order: 1 },
    q1: { content_id: "q1", kind: "assessment", path: "q", order: 1 },
    s1: ch("s1", "charaka", "sutrasthana", 1),
    d1: { content_id: "d1", kind: "dravya_set", path: "d", order: 1 },
  };

  it("splits a subject into numbered papers", () => {
    const papers = subjectPapers(subject);
    expect(papers.map((p) => [p.label.en, p.chapters.length])).toEqual([["Paper 1", 2], ["Paper 2", 0]]);
  });
  it("treats a subject without paper nodes as one paper", () => {
    const papers = subjectPapers({ subject_id: "T", name_en: "T", nodes: [{ node_id: "a", node_type: "unit", code: "1", name: "A", status: "x" }] });
    expect(papers).toHaveLength(1);
    expect(papers[0]!.chapters).toHaveLength(1);
  });
  it("collects linked content per chapter, including a dravya set, and marks SAQ/LAQ and video as not available", () => {
    const r = chapterResources(subject.nodes[0]!.children![0]!, (id) => entries[id]);
    expect(r).toMatchObject({ notes: ["n1"], quizzes: ["q1"], samhita: ["s1"] });
    expect(r.dravya).toEqual([]);
    expect(r.chips).toEqual({ notes: true, quiz: true, saq_laq: false, dravya: false, video: false });
    // A chapter whose only link is a dravya set: the set is kept (not dropped) and lights its own chip.
    const dravyaOnly = chapterResources(subject.nodes[0]!.children![1]!, (id) => entries[id]);
    expect(dravyaOnly.dravya).toEqual(["d1"]);
    expect(dravyaOnly.notes).toEqual([]);
    expect(dravyaOnly.chips).toEqual({ notes: false, quiz: false, saq_laq: false, dravya: true, video: false });
  });
  it("groups content_refs into primary and supporting notes, with primary winning duplicates", () => {
    const node: CurriculumNode = {
      node_id: "cx", node_type: "unit", code: "9", name: "X", status: "x",
      content_refs: [
        { id: "n1", role: "primary" },
        { id: "q1", role: "primary" },
        { id: "s1", role: "supporting" },
      ],
      children: [
        { node_id: "cx1", node_type: "topic", code: "9.1", name: "Sub", status: "x", content_refs: [{ id: "n1", role: "supporting" }] },
      ],
    };
    const sup: Record<string, RegistryEntry> = {
      n2: { content_id: "n2", kind: "study_note", path: "n2", order: 2 },
    };
    const r = chapterResources(node, (id) => entries[id] ?? sup[id]);
    expect(r.notes).toEqual(["n1"]);
    expect(r.supportingNotes).toEqual([]);
    expect(r.quizzes).toEqual(["q1"]);
    expect(r.samhita).toEqual(["s1"]);
    const node2: CurriculumNode = { ...node, children: undefined, content_refs: [{ id: "n2", role: "supporting" }, { id: "n1", role: "primary" }] };
    const r2 = chapterResources(node2, (id) => entries[id] ?? sup[id]);
    expect(r2.notes).toEqual(["n1"]);
    expect(r2.supportingNotes).toEqual(["n2"]);
    expect(r2.chips.notes).toBe(true);
  });
  it("finds nested nodes", () => {
    expect(findNode(subject.nodes, "c1a")?.name).toBe("Sub");
    expect(findNode(subject.nodes, "nope")).toBeUndefined();
  });
});

describe("Samhita sthanas", () => {
  const chapters = [ch("c.su.2", "charaka", "sutrasthana", 2), ch("c.su.1", "charaka", "sutrasthana", 1), ch("x", "charaka", "extra", 1)];
  it("lists canonical sthanas in order, with empty ones as soon, and keeps unknown sections", () => {
    const s = samhitaSthanas("charaka", chapters);
    expect(s[0]).toMatchObject({ section_id: "sutrasthana", status: "live" });
    expect(s[0]!.chapters.map((c) => c.content_id)).toEqual(["c.su.1", "c.su.2"]);
    expect(s[1]).toMatchObject({ section_id: "nidanasthana", status: "soon" });
    expect(s.at(-1)).toMatchObject({ section_id: "extra", status: "live" });
    expect(s).toHaveLength(9);
  });
  it("finds previous and next chapters in the same sthana", () => {
    expect(siblingChapters("c.su.1", chapters)).toEqual({ prev: undefined, next: chapters[0] });
    expect(siblingChapters("c.su.2", chapters).prev?.content_id).toBe("c.su.1");
  });
  it("walks chapters across khandas within the same text, in order", () => {
    const sg = [ch("s.m.1", "sarangadhara", "madhyama", 1), ch("s.p.7", "sarangadhara", "purva", 7), ch("s.p.6", "sarangadhara", "purva", 6), ch("c", "charaka", "sutrasthana", 1)];
    expect(adjacentChapters("s.p.7", sg)).toEqual({ prev: sg[2], next: sg[0] });
    expect(adjacentChapters("s.m.1", sg).next).toBeUndefined();
    expect(adjacentChapters("s.p.6", sg).prev).toBeUndefined();
    expect(adjacentChapters("missing", sg)).toEqual({});
    expect(sthanaTitle("sarangadhara", "madhyama")?.en).toBe("Madhyama Khanda");
  });
});

describe("home helpers", () => {
  it("greets by time of day", () => {
    expect([greetingKey(6), greetingKey(13), greetingKey(20)]).toEqual(["greeting_morning", "greeting_afternoon", "greeting_evening"]);
  });
  it("counts today's activities toward the goal", () => {
    const now = new Date("2026-12-07T10:00:00");
    const d = markStudied(markStudied(emptyUserData(), 0, now), 0, now);
    expect(todayActivities(d, "2026-12-07")).toBe(2);
    expect(DAILY_GOAL_ACTIVITIES).toBeGreaterThan(0);
  });
  it("picks the same daily questions for a day and different ones on another day", () => {
    const pool = Array.from({ length: 50 }, (_, i) => i);
    const a = pickDailyQuestions(pool, "2026-12-07");
    expect(a).toHaveLength(10);
    expect(pickDailyQuestions(pool, "2026-12-07")).toEqual(a);
    expect(pickDailyQuestions(pool, "2026-12-08")).not.toEqual(a);
    expect(new Set(a).size).toBe(10);
  });
});

describe("unitOverview", () => {
  it("condenses a KEY box, objectives and a terms table from a revised-style note", () => {
    const body = [
      "# T", "",
      "> NCISM Paper I · Unit 1 · Term 1 · 6 marks", "",
      "## 1. In one look · Must know", "",
      "> [!KEY] Key points",
      "> ==शरीर== = seat of consciousness.",
      "> Second key fact.", "",
      "> [!SHLOKA] च. शा. ६/४",
      "> तत्र शरीरं नाम …", "",
      "## 2. Learning objectives · Good to know", "",
      "- Define शरीर.", "- Explain षडङ्ग.", "",
      "## 3. Key Sanskrit terms · Must know", "",
      "| Term | Simple meaning |", "|---|---|",
      "| शरीर | body |", "| षडङ्ग | six parts |",
    ].join("\n");
    const o = unitOverview(body);
    expect(o?.summary).toEqual(["शरीर = seat of consciousness.", "Second key fact."]);
    expect(o?.objectives).toEqual(["Define शरीर.", "Explain षडङ्ग."]);
    expect(o?.terms).toEqual(["शरीर — body", "षडङ्ग — six parts"]);
  });

  it("uses prose lines when there is no KEY box, and skips exam-pattern preamble lines", () => {
    const body = [
      "# T", "",
      "**PYQ:** something", "",
      "## 1. At a glance", "",
      "First prose fact about **भेल**.", "Second prose fact.", "",
      "## 2. Learning objectives", "", "1. Place भेल.", "2. Describe the plan.",
    ].join("\n");
    const o = unitOverview(body);
    expect(o?.summary).toEqual(["First prose fact about भेल.", "Second prose fact."]);
    expect(o?.objectives).toEqual(["Place भेल.", "Describe the plan."]);
  });

  it("parses level-2 headings by scan: extra spaces/tabs, CR line endings, and level-3 ignored", () => {
    const body = [
      "# T", "",
      "##    1. At a glance", "",
      "Spaced heading fact.", "",
      "##\t2. Learning objectives", "", "- Objective one.", "",
      "### Not a level-2 section", "", "Trailing prose under a level-3 heading.", "",
    ].join("\r\n");
    const o = unitOverview(body);
    expect(o?.summary).toEqual(["Spaced heading fact."]);
    // Level-3 is not a level-2 heading: trailing prose stays in the same
    // section and is not collected as an objective bullet.
    expect(o?.objectives).toEqual(["Objective one."]);
    expect(unitOverview("##" + " ".repeat(5000))).toBeUndefined();
  });

  it("falls back to opening prose / first section, and returns undefined when nothing usable exists", () => {
    expect(unitOverview(undefined)).toBeUndefined();
    expect(unitOverview("# Only a title\n\n> [!SHLOKA] x\n> verse")).toBeUndefined();
    const o = unitOverview("# T\n\nOpening sentence of the note.\n\n## 1. पर्याय\n\nA पर्याय is a synonym.");
    expect(o?.summary).toEqual(["Opening sentence of the note."]);
  });

  it("strips ==highlight== that contains '=' and skips metadata lines", () => {
    const body = [
      "# T", "", "**Teaching allocation:** Lecture 4 hours", "",
      "## 1. At a glance", "", "Purpose: ==प्रत्यक्ष + शास्त्र = विशारद== — expert.",
    ].join("\n");
    const o = unitOverview(body);
    expect(o?.summary).toEqual(["Purpose: प्रत्यक्ष + शास्त्र = विशारद — expert."]);
  });
});
