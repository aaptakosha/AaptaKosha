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
