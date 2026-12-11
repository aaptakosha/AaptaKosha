/**
 * Language, Supabase session and learner data for the mobile app.
 * Learner data lives in AsyncStorage first (works offline), one key per
 * account (see core local-store.ts), and syncs to Supabase whenever the
 * learner is signed in and online.
 */
import AsyncStorage from "@react-native-async-storage/async-storage";
import { unregisterPushToken } from "./notifications";
import type { Session } from "@supabase/supabase-js";
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { AppState } from "react-native";
import {
  DEFAULT_LOCALE,
  clearLocalData,
  deleteMyAccount,
  emptyUserData,
  isLocale,
  mergeUserData,
  openLocalData,
  parseReaderSettings,
  parseSyncCursor,
  READER_KEY,
  saveLocalData,
  setPref,
  syncCursorKey,
  syncUserData,
  t as translate,
  type KeyValueStore,
  type Locale,
  type MessageKey,
  type SupabaseLike,
  type UserData,
} from "@aaptakosha/core";
import { supabase } from "./supabase";

const LOCALE_KEY = "aaptakosha:locale";
const SYNC_DELAY_MS = 4000;
/** While the app is in the foreground, pull what other devices (the website) changed. */
const SYNC_POLL_MS = 60_000;
const store: KeyValueStore = AsyncStorage;

type SyncState = "idle" | "syncing" | "synced" | "error";
type Ctx = {
  locale: Locale;
  setLocale: (l: Locale) => void;
  t: (k: MessageKey) => string;
  data: UserData;
  ready: boolean;
  update: (fn: (d: UserData) => UserData) => void;
  session: Session | null;
  authReady: boolean;
  configured: boolean;
  sync: SyncState;
  syncNow: () => Promise<void>;
  signOut: () => Promise<void>;
  /** Permanently delete the signed-in account on the server, then sign out and clear this device. Throws on failure. */
  deleteAccount: () => Promise<void>;
};

const AppContext = createContext<Ctx | null>(null);

/** Data is always held with the account it belongs to, so it is never saved under another account's key. */
type Owned = { owner: string | null; data: UserData; ready: boolean };

export function AppProviders({ children }: { children: ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(DEFAULT_LOCALE);
  const [owned, setOwned] = useState<Owned>({ owner: null, data: emptyUserData(), ready: false });
  const [session, setSession] = useState<Session | null>(null);
  const [authReady, setAuthReady] = useState(!supabase);
  const [sync, setSync] = useState<SyncState>("idle");
  const ownedRef = useRef(owned);
  useEffect(() => {
    ownedRef.current = owned;
  }, [owned]);
  const uid = session?.user.id ?? null;

  useEffect(() => {
    void AsyncStorage.getItem(LOCALE_KEY).then((l) => {
      if (isLocale(l)) setLocaleState(l);
    });
  }, []);

  useEffect(() => {
    if (!supabase) return;
    supabase.auth.getSession().then(({ data: s }) => {
      setSession(s.session);
      setAuthReady(true);
    });
    const { data: sub } = supabase.auth.onAuthStateChange((_e, s) => setSession(s));
    return () => sub.subscription.unsubscribe();
  }, []);

  useEffect(() => {
    if (!authReady) return;
    let alive = true;
    void openLocalData(store, uid).then((data) => {
      if (alive) setOwned({ owner: uid, data, ready: true });
    });
    return () => {
      alive = false;
    };
  }, [uid, authReady]);

  useEffect(() => {
    if (owned.ready) void saveLocalData(store, owned.owner, owned.data);
  }, [owned]);

  const inFlight = useRef<Promise<void> | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const syncNow = useCallback(async () => {
    if (!supabase || !uid) return;
    if (inFlight.current) return inFlight.current;
    const client = supabase;
    const run = (async () => {
      const current = ownedRef.current;
      if (!current.ready || current.owner !== uid) return;
      setSync("syncing");
      try {
        const key = syncCursorKey(uid);
        const res = await syncUserData(client as unknown as SupabaseLike, uid, current.data, parseSyncCursor(await AsyncStorage.getItem(key)));
        if (ownedRef.current.owner !== uid) return;
        await AsyncStorage.setItem(key, JSON.stringify(res.cursor));
        setOwned((o) => (o.owner === uid ? { ...o, data: mergeUserData(res.data, o.data) } : o));
        setSync("synced");
      } catch (e) {
        console.warn("sync failed", e);
        setSync("error");
      }
    })();
    inFlight.current = run;
    try {
      await run;
    } finally {
      inFlight.current = null;
    }
  }, [uid]);

  useEffect(() => {
    if (uid && owned.ready && owned.owner === uid) void syncNow();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [uid, owned.ready, owned.owner]);

  // Pick up changes made on other devices: whenever the app comes back to the foreground, and every minute while it is open.
  useEffect(() => {
    if (!uid) return;
    const sub = AppState.addEventListener("change", (state) => {
      if (state === "active") void syncNow();
    });
    const poll = setInterval(() => {
      if (AppState.currentState === "active") void syncNow();
    }, SYNC_POLL_MS);
    return () => {
      sub.remove();
      clearInterval(poll);
    };
  }, [uid, syncNow]);

  const update = useCallback(
    (fn: (d: UserData) => UserData) => {
      setOwned((o) => ({ ...o, data: fn(o.data) }));
      if (timer.current) clearTimeout(timer.current);
      timer.current = setTimeout(() => void syncNow(), SYNC_DELAY_MS);
    },
    [syncNow],
  );

  const setLocale = useCallback(
    (l: Locale) => {
      setLocaleState(l);
      void AsyncStorage.setItem(LOCALE_KEY, l);
      // Also on the learner's other devices once synced.
      update((d) => setPref(d, "locale", l));
    },
    [update],
  );

  // Preferences chosen on another device (synced): language, and reader settings (kept in AsyncStorage for the reader).
  const prefLocale = owned.data.prefs?.locale;
  const prefReader = owned.data.prefs?.reader;
  useEffect(() => {
    const l = prefLocale?.value;
    if (!isLocale(l)) return;
    setLocaleState((cur) => (cur === l ? cur : l));
    void AsyncStorage.setItem(LOCALE_KEY, l);
  }, [prefLocale?.updated_at, prefLocale?.value]);
  useEffect(() => {
    if (prefReader) void AsyncStorage.setItem(READER_KEY, JSON.stringify(parseReaderSettings(prefReader.value))).catch(() => undefined);
  }, [prefReader]);

  const signOut = useCallback(async () => {
    if (timer.current) clearTimeout(timer.current);
    timer.current = null;
    if (uid) await syncNow().catch(() => undefined);
    const prev = ownedRef.current.owner;
    // Remove this device's push token while still signed in (RLS), then stop all local reminders' link to the account.
    await unregisterPushToken();
    // This device only: signing out on the phone must not end the learner's web sessions.
    await supabase?.auth.signOut({ scope: "local" });
    const fresh = await clearLocalData(store, prev);
    setOwned({ owner: null, data: fresh, ready: true });
    setSession(null);
    setSync("idle");
  }, [uid, syncNow]);

  const deleteAccount = useCallback(async () => {
    if (!supabase || !uid) throw new Error("not signed in");
    const client = supabase;
    if (timer.current) clearTimeout(timer.current);
    timer.current = null;
    // No final sync: everything for this account is about to be removed (push tokens cascade with it too).
    await unregisterPushToken();
    await deleteMyAccount(client);
    const prev = ownedRef.current.owner;
    // The server session is gone with the user, so only clear the local one.
    await client.auth.signOut({ scope: "local" }).catch(() => undefined);
    const fresh = await clearLocalData(store, prev);
    setOwned({ owner: null, data: fresh, ready: true });
    setSession(null);
    setSync("idle");
  }, [uid]);

  const value = useMemo<Ctx>(
    () => ({
      locale, setLocale, t: (k) => translate(locale, k), data: owned.data, ready: owned.ready, update, session, authReady,
      configured: !!supabase, sync, syncNow, signOut, deleteAccount,
    }),
    [locale, setLocale, owned, update, session, authReady, sync, syncNow, signOut, deleteAccount],
  );
  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

export function useApp(): Ctx {
  const v = useContext(AppContext);
  if (!v) throw new Error("useApp outside AppProviders");
  return v;
}
