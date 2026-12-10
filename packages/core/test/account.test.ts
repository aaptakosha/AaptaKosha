import { describe, expect, it } from "vitest";
import { deleteMyAccount, greetingName, isDeleteConfirmed } from "../src";

describe("account deletion", () => {
  it("accepts only the confirmation word (any case, trimmed)", () => {
    expect(isDeleteConfirmed("DELETE")).toBe(true);
    expect(isDeleteConfirmed("  delete ")).toBe(true);
    expect(isDeleteConfirmed("")).toBe(false);
    expect(isDeleteConfirmed("DELET")).toBe(false);
    expect(isDeleteConfirmed("yes")).toBe(false);
  });
  it("calls the delete_my_account RPC and surfaces server errors", async () => {
    const calls: string[] = [];
    await deleteMyAccount({ rpc: async (fn) => (calls.push(fn), { error: null }) });
    expect(calls).toEqual(["delete_my_account"]);
    await expect(deleteMyAccount({ rpc: async () => ({ error: { message: "not signed in" } }) })).rejects.toThrow("not signed in");
  });
});

describe("greetingName", () => {
  it("prefers the profile name, then Google names, then the email local part (first word)", () => {
    expect(greetingName({ profileName: "Aanand Kumar", metadata: { full_name: "Other" }, email: "x@y.z" })).toBe("Aanand");
    expect(greetingName({ profileName: "  ", metadata: { full_name: "Aanand Kumar" } })).toBe("Aanand");
    expect(greetingName({ metadata: { name: "Priya" } })).toBe("Priya");
    expect(greetingName({ email: "aanand.k+ak@gmail.com" })).toBe("Aanand");
    expect(greetingName({ email: "rahul123@gmail.com" })).toBe("Rahul");
  });
  it("is undefined when signed out or nothing usable", () => {
    expect(greetingName({})).toBeUndefined();
    expect(greetingName({ email: "1234@x.in" })).toBeUndefined();
  });
});
