/**
 * Supabase sign-in for the Android app. Every flow (Google OAuth, magic link,
 * sign-up confirmation, password reset) returns to the app through the
 * aaptakosha://auth/callback deep link (allowed in Supabase Auth redirect URLs)
 * and is finished with a PKCE code exchange on this device.
 */
import * as WebBrowser from "expo-web-browser";
import { parseCallbackUrl } from "@aaptakosha/core";
import { supabase } from "./supabase";

export const AUTH_REDIRECT = "aaptakosha://auth/callback";

export type AuthOutcome = { ok: true; recovery: boolean } | { ok: false; error: string };

/** One exchange per code: the deep-link route and the in-app browser result can both deliver the same URL. */
const exchanges = new Map<string, Promise<AuthOutcome>>();

/** Finish sign-in from callback parameters (deep link or in-app browser result). */
export function completeAuth(params: Record<string, string | undefined>): Promise<AuthOutcome> {
  const client = supabase;
  if (!client) return Promise.resolve({ ok: false, error: "not_configured" });
  const err = params.error_description ?? params.error;
  if (err) return Promise.resolve({ ok: false, error: err.replace(/\+/g, " ") });
  const code = params.code;
  if (code) {
    let p = exchanges.get(code);
    if (!p) {
      const flowId = params.sb_flow_id;
      p = client.auth.exchangeCodeForSession(code, flowId ? { flowId } : undefined).then(async ({ data, error }) => {
        if (error) {
          // A duplicate delivery of an already-exchanged code fails, but the session is there.
          const { data: s } = await client.auth.getSession();
          if (s.session) return { ok: true as const, recovery: false };
          return { ok: false as const, error: error.message };
        }
        // redirectType is returned at runtime (auth-js 2.120) but is missing from its public type.
        return { ok: true as const, recovery: (data as { redirectType?: string | null }).redirectType === "recovery" };
      });
      exchanges.set(code, p);
    }
    return p;
  }
  // Implicit-flow fallback (tokens in the hash).
  if (params.access_token && params.refresh_token) {
    return client.auth
      .setSession({ access_token: params.access_token, refresh_token: params.refresh_token })
      .then(({ error }) => (error ? { ok: false as const, error: error.message } : { ok: true as const, recovery: params.type === "recovery" }));
  }
  return Promise.resolve({ ok: false, error: "missing_code" });
}

/** Google via Supabase OAuth in an in-app browser tab, returning to aaptakosha://auth/callback. */
export async function signInWithGoogle(): Promise<AuthOutcome | null> {
  if (!supabase) return { ok: false, error: "not_configured" };
  const { data, error } = await supabase.auth.signInWithOAuth({
    provider: "google",
    options: { redirectTo: AUTH_REDIRECT, skipBrowserRedirect: true },
  });
  if (error || !data.url) return { ok: false, error: error?.message ?? "no_url" };
  const res = await WebBrowser.openAuthSessionAsync(data.url, AUTH_REDIRECT);
  if (res.type !== "success") return null; // cancelled / dismissed
  return completeAuth(parseCallbackUrl(res.url));
}
