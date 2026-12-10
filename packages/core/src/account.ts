/**
 * Self-service account deletion, shared by the web and Android apps.
 *
 * Deletion runs in the database (public.delete_my_account(), see
 * supabase/migrations/20261205000000_delete_my_account.sql) as the signed-in
 * user, so no service-role key is ever needed in a client.
 */

/** The word the learner types to confirm. Kept in Latin letters so it is the same in Hindi and English. */
export const DELETE_CONFIRM_WORD = "DELETE";

/** Public page explaining how to delete an account (the Play Console "delete account" URL). */
export const ACCOUNT_DELETE_PATH = "/account/delete";

export function isDeleteConfirmed(input: string): boolean {
  return input.trim().toUpperCase() === DELETE_CONFIRM_WORD;
}

export interface RpcClient {
  rpc(fn: "delete_my_account"): PromiseLike<{ error: { message: string } | null }>;
}

/** Delete the signed-in account and all its data on the server. Throws if the server refused. */
export async function deleteMyAccount(client: RpcClient): Promise<void> {
  const { error } = await client.rpc("delete_my_account");
  if (error) throw new Error(error.message);
}

/**
 * The name to greet a signed-in learner with (first word only): the profile's display name, then the
 * Google full name / name from the auth metadata, then the email's local part ("aanand.k@…" → "Aanand").
 * Returns undefined when nothing usable is there (signed out).
 */
export function greetingName(input: { profileName?: string | null; metadata?: Record<string, unknown> | null; email?: string | null }): string | undefined {
  const first = (s: unknown) => (typeof s === "string" ? s.trim().split(/\s+/)[0] ?? "" : "");
  const meta = input.metadata ?? {};
  for (const c of [input.profileName, meta.full_name, meta.name, meta.given_name]) {
    const f = first(c);
    if (f) return f.slice(0, 40);
  }
  const local = (input.email ?? "").split("@")[0]?.split("+")[0] ?? "";
  const part = local.split(/[._-]+/).find((p) => /[a-z]/i.test(p))?.replace(/\d+$/, "");
  if (!part) return undefined;
  return (part.charAt(0).toUpperCase() + part.slice(1)).slice(0, 40);
}
