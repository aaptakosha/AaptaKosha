/**
 * Self-hosted crash reporting for the Android app: errors go to the Supabase
 * table public.app_errors (admins only can read). No third-party service.
 */
import Constants from "expo-constants";
import { pathOnly, stripQueryStrings } from "@aaptakosha/core";
import { supabase } from "./supabase";

const sent = new Set<string>();
const MAX_PER_SESSION = 10;

export function reportError(error: unknown, opts: { fatal?: boolean; page?: string } = {}): void {
  try {
    if (!supabase) return;
    const client = supabase;
    const err = error instanceof Error ? error : new Error(typeof error === "string" ? error : JSON.stringify(error));
    const message = stripQueryStrings(`${err.name}: ${err.message}`).slice(0, 1000) || "Unknown error";
    const key = message + (err.stack?.slice(0, 200) ?? "");
    if (sent.has(key) || sent.size >= MAX_PER_SESSION) return;
    sent.add(key);
    void client.auth.getSession().then(({ data }) =>
      client.from("app_errors").insert({
        user_id: data.session?.user.id ?? null,
        platform: "android",
        app_version: (Constants.expoConfig?.version ?? "").slice(0, 40) || null,
        message,
        stack: err.stack ? stripQueryStrings(err.stack).slice(0, 4000) : null,
        page: opts.page ? pathOnly(opts.page).slice(0, 500) : null,
        fatal: opts.fatal ?? false,
      }),
    );
  } catch {
    // Reporting must never throw.
  }
}

type GlobalHandler = (error: unknown, isFatal?: boolean) => void;
type ErrorUtilsLike = { getGlobalHandler: () => GlobalHandler; setGlobalHandler: (h: GlobalHandler) => void };

let installed = false;
/** Wraps React Native's global JS error handler so uncaught errors are reported first. */
export function installGlobalErrorHandler(): void {
  const eu = (globalThis as { ErrorUtils?: ErrorUtilsLike }).ErrorUtils;
  if (installed || !eu) return;
  installed = true;
  const previous = eu.getGlobalHandler();
  eu.setGlobalHandler((error, isFatal) => {
    reportError(error, { fatal: Boolean(isFatal) });
    previous(error, isFatal);
  });
}
