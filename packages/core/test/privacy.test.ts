import { describe, expect, it } from "vitest";
import { filledTooFast, pathOnly, stripQueryStrings } from "../src/privacy";

describe("privacy helpers", () => {
  it("strips query strings and hashes from URLs and paths", () => {
    expect(stripQueryStrings("Failed to fetch https://x.supabase.co/rest/v1/notes?select=*&token=abc")).toBe("Failed to fetch https://x.supabase.co/rest/v1/notes");
    expect(stripQueryStrings("at https://aaptakosha.in/_next/a.js?v=1:2:3")).toBe("at https://aaptakosha.in/_next/a.js:2:3");
    expect(stripQueryStrings("TypeError: x is undefined?")).toBe("TypeError: x is undefined?");
    expect(pathOnly("/search?q=vata#top")).toBe("/search");
  });
  it("flags forms sent faster than a person could", () => {
    expect(filledTooFast(1000, 2000)).toBe(true);
    expect(filledTooFast(1000, 9000)).toBe(false);
  });
});
