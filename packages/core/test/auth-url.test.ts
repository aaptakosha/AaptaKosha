import { describe, expect, it } from "vitest";
import { parseCallbackUrl } from "../src";

describe("parseCallbackUrl", () => {
  it("reads a PKCE code from the query", () => {
    expect(parseCallbackUrl("aaptakosha://auth/callback?code=abc-123&sb_flow_id=f1")).toEqual({ code: "abc-123", sb_flow_id: "f1" });
  });
  it("reads implicit tokens from the hash", () => {
    expect(parseCallbackUrl("aaptakosha://auth/callback#access_token=a&refresh_token=r&type=recovery")).toEqual({
      access_token: "a",
      refresh_token: "r",
      type: "recovery",
    });
  });
  it("reads errors and decodes them", () => {
    const p = parseCallbackUrl("aaptakosha://auth/callback?error=access_denied&error_description=Email+link+is+invalid");
    expect(p.error).toBe("access_denied");
    expect(p.error_description).toBe("Email link is invalid");
  });
  it("handles both query and hash, and a bare URL", () => {
    expect(parseCallbackUrl("aaptakosha://auth/callback?code=c#x=1")).toEqual({ code: "c", x: "1" });
    expect(parseCallbackUrl("aaptakosha://auth/callback")).toEqual({});
  });
  it("does not treat a ? inside the hash as a query", () => {
    expect(parseCallbackUrl("aaptakosha://auth/callback#a=1?b")).toEqual({ a: "1?b" });
  });
});
