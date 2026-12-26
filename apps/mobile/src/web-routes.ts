/** Map a website path (from shared data: search index, quick links) to the app's own screen. */
import type { Href } from "expo-router";

export function appHref(webPath: string): Href | undefined {
  const [pathAndQuery, hash] = webPath.split("#");
  const [path, query] = (pathAndQuery ?? "").split("?");
  const seg = (path ?? "").split("/").filter(Boolean).map(decodeURIComponent);
  const qs = new URLSearchParams(query ?? "");
  switch (seg[0]) {
    case undefined:
      return "/";
    case "samhita":
      if (seg.length === 1) return "/samhita";
      if (seg.length === 2) return { pathname: "/samhita/[id]", params: hash ? { id: seg[1]!, verse: hash } : { id: seg[1]! } };
      if (seg.length === 3 && /^\d+$/.test(seg[2]!)) return { pathname: "/samhita/[id]", params: hash ? { id: seg[1]!, verse: hash } : { id: seg[1]! } };
      if (seg.length === 3) return { pathname: "/library/[text]/[sthana]", params: { text: seg[1]!, sthana: seg[2]! } };
      return { pathname: "/library/[text]/[sthana]/[chapter]", params: { text: seg[1]!, sthana: seg[2]!, chapter: seg[3]! } };
    case "curriculum":
      if (seg.length === 1) return "/bams";
      if (seg.length === 2) return { pathname: "/bams/[year]", params: { year: seg[1]! } };
      if (seg.length === 3) return { pathname: "/bams/[year]/[subject]", params: { year: seg[1]!, subject: seg[2]! } };
      return { pathname: "/bams/[year]/[subject]/[node]", params: { year: seg[1]!, subject: seg[2]!, node: seg[3]! } };
    case "study":
      return seg[1] ? { pathname: "/study/[id]", params: { id: seg[1] } } : undefined;
    case "dravya":
      if (seg[1] === "compare") return "/dravya/compare";
      return seg[1] ? { pathname: "/dravya/[id]", params: { id: seg[1] } } : "/dravya";
    case "notes":
      if (hash === "mine") return "/notes";
      return seg[1] ? { pathname: "/notes-library/[subject]", params: { subject: seg[1] } } : "/notes-library";
    case "flashcards":
      return qs.get("deck") ? { pathname: "/flashcards", params: { deck: qs.get("deck")! } } : "/flashcards";
    case "practice":
      if (seg.length === 1) return "/practice";
      if (seg[1] === "subject" && seg[2]) return { pathname: "/practice/subject/[subject]", params: { subject: seg[2] } };
      if (seg[1] === "samhita" && seg[2]) return { pathname: "/practice/samhita/[text]", params: { text: seg[2] } };
      if (seg[1] === "aiapget") return seg[2] ? { pathname: "/practice/aiapget/[year]", params: { year: seg[2] } } : "/exams/aiapget";
      if (seg[1] === "paper" && seg[2]) return { pathname: "/practice/paper/[key]", params: { key: seg[2] } };
      if (seg[1] === "subjects" || seg[1] === "samhita") return "/practice";
      return { pathname: "/practice/[id]", params: { id: seg[1]! } };
    case "mock":
      return "/mock";
    case "bookmarks":
      return "/bookmarks";
    case "progress":
      return "/profile";
    case "search":
      return qs.get("q") ? { pathname: "/search", params: { q: qs.get("q")! } } : "/search";
    case "roadmap":
      return "/roadmap";
    case "exam":
      return "/exam-countdown";
    case "sign-in":
      return "/sign-in";
    default:
      return undefined;
  }
}
