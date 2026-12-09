import { describe, expect, it } from "vitest";
import {
  baseTerms,
  cardChips,
  cardsForDravya,
  compareRows,
  dravyaCards,
  dravyaFacets,
  DravyaSet,
  facetOptions,
  matchesFilter,
  parseDravyaIds,
  type Dravya,
} from "../src";

const base = { name_hi: "x", source: "API Part I", review_status: "needs_expert_review" as const };
const amalaki: Dravya = {
  ...base,
  dravya_id: "amalaki",
  name_sa: "आमलकी",
  name_en: "Indian gooseberry",
  botanical_name: "Phyllanthus emblica L.",
  rasa: ["अम्ल (प्रधान)", "कषाय", "मधुर"],
  guna: ["रूक्ष", "लघु"],
  virya: "शीत",
  vipaka: "मधुर",
  dosha: { vata: "shamaka", pitta: "shamaka", kapha: "shamaka" },
  gana: { charaka: ["ज्वरहर"], sushruta: ["त्रिफला"] },
  useful_part: ["फल"],
  syllabus: "ncism_97",
  paryaya: ["धात्री"],
};
const kokum: Dravya = { ...base, dravya_id: "kokum", name_sa: "वृक्षाम्ल", name_en: "Kokum", botanical_name: "Garcinia indica", syllabus: "supplementary" };
const aragvadha: Dravya = { ...base, dravya_id: "aragvadha", name_sa: "आरग्वध", name_en: "Golden shower", botanical_name: "Cassia fistula L.", virya: "शीत (भावप्रकाश) · उष्ण (API)", rasa: ["मधुर"] };

describe("dravya facets", () => {
  it("strips annotations and splits source variants", () => {
    expect(baseTerms(["अम्ल (प्रधान)", "कषाय"])).toEqual(["अम्ल", "कषाय"]);
    expect(baseTerms("शीत (भावप्रकाश) · उष्ण (API)")).toEqual(["शीत", "उष्ण"]);
  });
  it("exposes dosha, gana, part and syllabus values", () => {
    const f = dravyaFacets(amalaki);
    expect(f.dosha).toEqual(["वातशामक", "पित्तशामक", "कफशामक"]);
    expect(f.gana).toEqual(["च · ज्वरहर", "सु · त्रिफला"]);
    expect(f.part).toEqual(["फल"]);
    expect(f.syllabus).toEqual(["NCISM 97"]);
  });
  it("filters on one value per facet; missing data never matches a chosen value", () => {
    expect(matchesFilter(dravyaFacets(amalaki), { rasa: "अम्ल", virya: "शीत" })).toBe(true);
    expect(matchesFilter(dravyaFacets(amalaki), { virya: "उष्ण" })).toBe(false);
    expect(matchesFilter(dravyaFacets(kokum), { rasa: "अम्ल" })).toBe(false);
    expect(matchesFilter(dravyaFacets(kokum), {})).toBe(true);
    expect(matchesFilter(dravyaFacets(aragvadha), { virya: "उष्ण" })).toBe(true);
  });
  it("orders rasa options classically and counts them", () => {
    const opts = facetOptions([amalaki, kokum, aragvadha]).rasa;
    expect(opts.map((o) => o.value)).toEqual(["मधुर", "अम्ल", "कषाय"]);
    expect(opts[0]?.count).toBe(2);
  });
});

describe("dravya cards and compare", () => {
  it("shows up to three chips and a greyed Coming soon when data is missing", () => {
    expect(cardChips(amalaki, "Coming soon")).toHaveLength(3);
    expect(cardChips(kokum, "Coming soon")).toEqual([{ label: "Coming soon", soon: true }]);
    expect(cardChips(aragvadha, "Coming soon").at(-1)).toEqual({ label: "Coming soon", soon: true });
  });
  it("builds comparison rows with gaps as undefined", () => {
    const rows = compareRows([amalaki, kokum]);
    expect(rows.find((r) => r.key === "virya")?.values).toEqual(["शीत", undefined]);
  });
  it("parses selected ids from a URL", () => {
    expect(parseDravyaIds("amalaki,nope,kokum,amalaki", new Set(["amalaki", "kokum", "x"]), 3)).toEqual(["amalaki", "kokum"]);
  });
  it("narrows flashcards to the selected dravya", () => {
    const set = DravyaSet.parse({ schema_version: 1, content_id: "dravya.starter", kind: "dravya_set", title_en: "t", title_hi: "t", review_status: "needs_expert_review", disclaimer_en: "d", disclaimer_hi: "d", items: [amalaki, aragvadha, kokum] });
    const cards = dravyaCards(set);
    expect(cards.filter((c) => c.card_id.includes(".kokum."))).toHaveLength(0);
    const picked = cardsForDravya(cards, ["aragvadha"]);
    expect(picked.length).toBeGreaterThan(0);
    expect(picked.every((c) => c.card_id.startsWith("deck.dravya.starter.aragvadha."))).toBe(true);
    expect(cardsForDravya(cards, [])).toHaveLength(cards.length);
  });
});
