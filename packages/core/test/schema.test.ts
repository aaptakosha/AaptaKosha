import { describe, expect, it } from "vitest";
import { Assessment, DravyaSet, StudyNote, dravyaCards, isPyqEntry } from "../src";

const pyq = {
  schema_version: 1,
  content_id: "aiapget.2024.ayurveda.01",
  kind: "assessment",
  title_hi: "AIAPGET 2024 Ayurveda PYQ — Set 1",
  subject_id: "AIAPGET",
  mode: "pyq",
  status: "published",
  sources: [{ name: "NTA AIAPGET 2024 Ayurveda question paper", url: "https://exams.nta.ac.in/AIAPGET/" }],
  provenance_note: "NTA AIAPGET 2024 Ayurveda question paper, final answer key",
  questions: [
    {
      question_id: "aiapget.2024.ayurveda.01.q008",
      prompt_hi: "Q",
      options: [
        { option_id: "o1", text_hi: "a" },
        { option_id: "o2", text_hi: "b" },
      ],
      correct_option_ids: ["o1", "o2"],
      tags: ["Prasuti Tantra & Stri Roga", "Sushruta Samhita"],
      points: 1,
    },
  ],
};

describe("study note schema (exam_md)", () => {
  it("accepts a separate exam_md written-practice field", () => {
    expect(
      StudyNote.safeParse({
        schema_version: 1,
        content_id: "note.rs.01-shariropakramaniya",
        kind: "study_note",
        title: "T",
        body_md: "B",
        exam_md: "## Viva\n\n- q?",
        related: { assessment: "rs.shariropakramaniya.set-1" },
      }).success,
    ).toBe(true);
  });
});

describe("assessment schema (PYQ)", () => {
  it("accepts sources, provenance_note and question tags", () => {
    expect(Assessment.safeParse(pyq).success).toBe(true);
  });
  it("rejects an empty tag", () => {
    const bad = { ...pyq, questions: [{ ...pyq.questions[0], tags: [""] }] };
    expect(Assessment.safeParse(bad).success).toBe(false);
  });
  it("detects PYQ registry entries by subject", () => {
    expect(isPyqEntry({ subject_ids: ["AIAPGET"] })).toBe(true);
    expect(isPyqEntry({ subject_ids: ["AyUG-RN"] })).toBe(false);
    expect(isPyqEntry({})).toBe(false);
  });
});


const guduchi = {
  dravya_id: "guduchi",
  name_sa: "गुडूची",
  name_hi: "गिलोय",
  name_en: "Heart-leaved moonseed",
  botanical_name: "Tinospora cordifolia (Willd.) Miers",
  family: "Menispermaceae",
  paryaya: ["अमृता", "छिन्नोद्भवा"],
  rasa: ["तिक्त", "कषाय"],
  guna: ["लघु"],
  virya: "उष्ण",
  vipaka: "मधुर",
  karma: ["रसायन", "ज्वरघ्न"],
  dosha_karma: "त्रिदोषशामक",
  useful_part: ["काण्ड"],
  gana: { charaka: ["वयःस्थापन"], sushruta: ["गुडूच्यादि"] },
  amayika_prayoga: ["Jvara", "Kamala"],
  matra: ["Churna: 3–6 g"],
  kalpa: ["Guduci Sattva"],
  source: "API Part I Vol I — Guduci (stem)",
  review_status: "needs_expert_review",
};
const set = {
  schema_version: 1,
  content_id: "dravya.starter",
  kind: "dravya_set",
  title_en: "Dravya cards",
  title_hi: "द्रव्य कार्ड",
  review_status: "needs_expert_review",
  disclaimer_en: "Academic study only.",
  disclaimer_hi: "केवल शैक्षणिक अध्ययन हेतु।",
  items: [guduchi],
};

describe("dravya schema", () => {
  it("accepts a complete card", () => {
    expect(DravyaSet.safeParse(set).success).toBe(true);
  });
  it("requires names, botanical name and source", () => {
    for (const k of ["name_sa", "name_en", "botanical_name", "source"] as const) {
      const { [k]: _omit, ...rest } = guduchi;
      void _omit;
      expect(DravyaSet.safeParse({ ...set, items: [rest] }).success, k).toBe(false);
    }
  });
  it("lets properties be missing (shown as Coming soon) but never empty", () => {
    for (const k of ["paryaya", "matra", "kalpa", "amayika_prayoga", "dosha_karma", "rasa", "virya"] as const) {
      const { [k]: _omit, ...rest } = guduchi;
      void _omit;
      expect(DravyaSet.safeParse({ ...set, items: [rest] }).success, k).toBe(true);
    }
    expect(DravyaSet.safeParse({ ...set, items: [{ ...guduchi, rasa: [] }] }).success).toBe(false);
  });
  it("only accepts credited photos under /img/dravya", () => {
    const img = { src: "/img/dravya/guduchi/leaf.webp", part: "Leaf", author: "A. Person", licence: "CC BY 4.0", licence_url: "https://creativecommons.org/licenses/by/4.0/", source_url: "https://commons.wikimedia.org/wiki/File:x.jpg", source_name: "Wikimedia Commons" };
    expect(DravyaSet.safeParse({ ...set, items: [{ ...guduchi, images: [img] }] }).success).toBe(true);
    expect(DravyaSet.safeParse({ ...set, items: [{ ...guduchi, images: [{ ...img, src: "https://example.com/a.jpg" }] }] }).success).toBe(false);
    const { author: _a, ...noAuthor } = img;
    void _a;
    expect(DravyaSet.safeParse({ ...set, items: [{ ...guduchi, images: [noAuthor] }] }).success).toBe(false);
  });
  it("makes recall cards for paryaya and dose/kalpa", () => {
    const cards = dravyaCards(DravyaSet.parse(set));
    expect(cards.map((c) => c.card_id)).toContain("deck.dravya.starter.guduchi.paryaya");
    expect(cards.find((c) => c.card_id.endsWith(".matra-kalpa"))?.back).toContain("Guduci Sattva");
  });
  it("skips recall cards whose answer is missing, keeping the other ids", () => {
    const { paryaya: _p, ...rest } = guduchi;
    void _p;
    const cards = dravyaCards(DravyaSet.parse({ ...set, items: [rest] }));
    expect(cards.map((c) => c.card_id)).not.toContain("deck.dravya.starter.guduchi.paryaya");
    expect(cards.map((c) => c.card_id)).toContain("deck.dravya.starter.guduchi.rasa");
  });
});
