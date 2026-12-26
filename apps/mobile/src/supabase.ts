import "react-native-url-polyfill/auto";
import AsyncStorage from "@react-native-async-storage/async-storage";
import * as SecureStore from "expo-secure-store";
import { createClient, type SupabaseClient } from "@supabase/supabase-js";
import { AppState, Platform } from "react-native";
import { authStorageKey, createAuthStorage, type SecureStoreLike } from "@aaptakosha/core";

const url = process.env.EXPO_PUBLIC_SUPABASE_URL;
const anonKey = process.env.EXPO_PUBLIC_SUPABASE_ANON_KEY;

/**
 * On the phone the session lives in the platform keystore rather than in plain
 * AsyncStorage. Web has no keystore, so the same adapter falls back to
 * AsyncStorage (localStorage) there. See core auth-storage.ts for the one-time
 * move of sessions saved by older builds.
 */
const keystore: SecureStoreLike | null =
  Platform.OS === "web"
    ? null
    : {
        getItem: (key) => SecureStore.getItemAsync(key),
        setItem: (key, value) => SecureStore.setItemAsync(key, value),
        removeItem: (key) => SecureStore.deleteItemAsync(key),
      };

const storageKey = authStorageKey(url ?? "https://supabase.co");

export const authStorage = createAuthStorage({ secure: keystore, plain: AsyncStorage, storageKey });

/** null when the build has no Supabase config — the app then works fully offline without sign-in. */
export const supabase: SupabaseClient | null =
  url && anonKey
    ? createClient(url, anonKey, {
        auth: { storage: authStorage, storageKey, autoRefreshToken: true, persistSession: true, detectSessionInUrl: false, flowType: "pkce" },
      })
    : null;

if (supabase) {
  // Only refresh tokens while the app is in the foreground (Supabase's recommended RN setup).
  AppState.addEventListener("change", (state) => {
    if (state === "active") supabase.auth.startAutoRefresh();
    else supabase.auth.stopAutoRefresh();
  });
}
