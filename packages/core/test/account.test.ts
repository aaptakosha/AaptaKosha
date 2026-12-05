import { describe, expect, it } from "vitest";
import { deleteMyAccount, isDeleteConfirmed } from "../src";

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
