"use client";
/**
 * App-wide client state: UI language, Supabase session, and the learner's
 * data. Learner data is local-first (localStorage, one key per account; see
 * core local-store.ts) and synced to Supabase when signed in.
 */
import { createContext, useCallback, useContext, useEffect, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from "react";
import type { Session } from "@supabase/supabase-js";
import {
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
  countLabel,
  t as translate,
  type CountNoun,
  type KeyValueStore,
  type Locale,
  type MessageKey,
  type SupabaseLike,
  type UserData,
} from "@aaptakosha/core";
import { getSupabase } from "@/lib/supabase";

/** Shared with the inline script in layout.tsx that hides the page until a saved Hindi choice is applied. */
export const LOCALE_KEY = "aaptakosha:locale";
/** The website opens in English for first-time visitors; Hindi only after they switch (saved per device). */
export const WEB_DEFAULT_LOCALE: Locale = "en";
const useIsoLayoutEffect = typeof window === "undefined" ? useEffect : useLayoutEffect;

function readStoredLocale(): Locale | null {
  try {
    const v = localStorage.getItem(LOCALE_KEY);
    return isLocale(v) ? v : null;
  } catch {
    return null;
  }
}
const SYNC_DELAY_MS = 4000;
/** While the tab is visible, pull what other devices (the Android app) changed. */
const SYNC_POLL_MS = 60_000;

const browserStore: KeyValueStore = {
  getItem: (k) => localStorage.getItem(k),
  setItem: (k, v) => localStorage.setItem(k, v),
  removeItem: (k) => localStorage.removeItem(k),
};

type LocaleCtx = { locale: Locale; setLocale: (l: Locale) => void; t: (k: MessageKey) => string };
const LocaleContext = createContext<LocaleCtx | null>(null);

type SyncState = "idle" | "syncing" | "synced" | "error" | "offline";
type DataCtx = {
  data: UserData;
  /** true once the data for the current account (or guest) has been read from the device */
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
const DataContext = createContext<DataCtx | null>(null);

/** Data is always held together with the account it belongs to, so it can never be saved under another key. */
type Owned = { owner: string | null; data: UserData; ready: boolean };

export function Providers({ children }: { children: ReactNode }) {
  // Server HTML is always English; a saved choice is applied before the first paint after hydration.
  const [locale, setLocaleState] = useState<Locale>(WEB_DEFAULT_LOCALE);
  const [localeReady, setLocaleReady] = useState(false);
  const [owned, setOwned] = useState<Owned>({ owner: null, data: emptyUserData(), ready: false });
  const [session, setSession] = useState<Session | null>(null);
  const [authReady, setAuthReady] = useState(false);
  const [sync, setSync] = useState<SyncState>("idle");
  const ownedRef = useRef(owned);
  useEffect(() => {
    ownedRef.current = owned;
  }, [owned]);
  const supabase = getSupabase();
  const uid = session?.user.id ?? null;

  useIsoLayoutEffect(() => {
    const stored = readStoredLocale();
    if (stored) setLocaleState(stored);
    setLocaleReady(true);
  }, []);

  useIsoLayoutEffect(() => {
    if (!localeReady) return;
    document.documentElement.lang = locale;
    document.documentElement.classList.remove("locale-pending");
  }, [locale, localeReady]);

  useEffect(() => {
    if (!supabase) {
      setAuthReady(true);
      return;
    }
    supabase.auth.getSession().then(({ data: s }) => {
      setSession(s.session);
      setAuthReady(true);
    });
    const { data: sub } = supabase.auth.onAuthStateChange((_e, s) => setSession(s));
    return () => sub.subscription.unsubscribe();
  }, [supabase]);

  // Load the current account's data whenever the account changes.
  useEffect(() => {
    if (!authReady) return;
    let alive = true;
    void openLocalData(browserStore, uid).then((data) => {
      if (alive) setOwned({ owner: uid, data, ready: true });
    });
    return () => {
      alive = false;
    };
  }, [uid, authReady]);

  useEffect(() => {
    if (owned.ready) void saveLocalData(browserStore, owned.owner, owned.data);
  }, [owned]);

  const inFlight = useRef<Promise<void> | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const syncNow = useCallback(async () => {
    if (!supabase || !uid) return;
    if (typeof navigator !== "undefined" && !navigator.onLine) {
      setSync("offline");
      return;
    }
    if (inFlight.current) return inFlight.current;
    const run = (async () => {
      const current = ownedRef.current;
      if (!current.ready || current.owner !== uid) return;
      setSync("syncing");
      try {
        const key = syncCursorKey(uid);
        const res = await syncUserData(supabase as unknown as SupabaseLike, uid, current.data, parseSyncCursor(localStorage.getItem(key)));
        // Ignore the result if the account changed while syncing (e.g. signed out).
        if (ownedRef.current.owner !== uid) return;
        localStorage.setItem(key, JSON.stringify(res.cursor));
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
  }, [supabase, uid]);

  // Sync once the signed-in account's data is loaded, then shortly after local changes.
  useEffect(() => {
    if (uid && owned.ready && owned.owner === uid) void syncNow();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [uid, owned.ready, owned.owner]);

  // Pick up changes made on other devices: when the tab comes back, when the network returns, and every minute while visible.
  useEffect(() => {
    if (!uid) return;
    const visible = () => document.visibilityState === "visible";
    const onShow = () => {
      if (visible()) void syncNow();
    };
    document.addEventListener("visibilitychange", onShow);
    window.addEventListener("focus", onShow);
    window.addEventListener("online", onShow);
    const poll = setInterval(onShow, SYNC_POLL_MS);
    return () => {
      document.removeEventListener("visibilitychange", onShow);
      window.removeEventListener("focus", onShow);
      window.removeEventListener("online", onShow);
      clearInterval(poll);
    };
  }, [uid, syncNow]);

  // Preferences chosen on another device (synced): language, and reader settings (cached for the reader's pre-paint script).
  const prefLocale = owned.data.prefs?.locale;
  const prefReader = owned.data.prefs?.reader;
  useEffect(() => {
    const l = prefLocale?.value;
    if (!isLocale(l)) return;
    setLocaleState((cur) => (cur === l ? cur : l));
    try {
      localStorage.setItem(LOCALE_KEY, l);
    } catch {
      /* private mode */
    }
  }, [prefLocale?.updated_at, prefLocale?.value]);
  useEffect(() => {
    if (!prefReader) return;
    try {
      localStorage.setItem(READER_KEY, JSON.stringify(parseReaderSettings(prefReader.value)));
    } catch {
      /* private mode */
    }
  }, [prefReader]);

  const update = useCallback(
    (fn: (d: UserData) => UserData) => {
      setOwned((o) => ({ ...o, data: fn(o.data) }));
      if (timer.current) clearTimeout(timer.current);
      timer.current = setTimeout(() => void syncNow(), SYNC_DELAY_MS);
    },
    [syncNow],
  );

  const signOut = useCallback(async () => {
    if (timer.current) clearTimeout(timer.current);
    timer.current = null;
    // Push anything not yet synced, then remove this account's data from the device.
    if (uid) await syncNow().catch(() => undefined);
    const prev = ownedRef.current.owner;
    // This device only: signing out here must not end the learner's sessions on other devices.
    await supabase?.auth.signOut({ scope: "local" });
    const fresh = await clearLocalData(browserStore, prev);
    setOwned({ owner: null, data: fresh, ready: true });
    setSession(null);
    setSync("idle");
  }, [supabase, uid, syncNow]);

  const deleteAccount = useCallback(async () => {
    if (!supabase || !uid) throw new Error("not signed in");
    if (timer.current) clearTimeout(timer.current);
    timer.current = null;
    // No final sync: everything for this account is about to be removed.
    await deleteMyAccount(supabase);
    const prev = ownedRef.current.owner;
    // The server session is gone with the user, so only clear the local one.
    await supabase.auth.signOut({ scope: "local" }).catch(() => undefined);
    const fresh = await clearLocalData(browserStore, prev);
    setOwned({ owner: null, data: fresh, ready: true });
    setSession(null);
    setSync("idle");
  }, [supabase, uid]);

  const setLocale = useCallback(
    (l: Locale) => {
      setLocaleState(l);
      try {
        localStorage.setItem(LOCALE_KEY, l);
      } catch {
        /* private mode: the choice lasts for this visit only */
      }
      // Also on the learner's other devices once synced.
      update((d) => setPref(d, "locale", l));
    },
    [update],
  );

  const localeValue = useMemo<LocaleCtx>(() => ({ locale, setLocale, t: (k) => translate(locale, k) }), [locale, setLocale]);
  const dataValue = useMemo<DataCtx>(
    () => ({ data: owned.data, ready: owned.ready, update, session, authReady, configured: !!supabase, sync, syncNow, signOut, deleteAccount }),
    [owned, update, session, authReady, supabase, sync, syncNow, signOut, deleteAccount],
  );

  return (
    <LocaleContext.Provider value={localeValue}>
      <DataContext.Provider value={dataValue}>{children}</DataContext.Provider>
    </LocaleContext.Provider>
  );
}

export function useLocale(): LocaleCtx {
  const v = useContext(LocaleContext);
  if (!v) throw new Error("useLocale outside Providers");
  return v;
}

export function useUserData(): DataCtx {
  const v = useContext(DataContext);
  if (!v) throw new Error("useUserData outside Providers");
  return v;
}

/** Translated UI string (usable from server components as a client leaf). */
export function T({ k }: { k: MessageKey }) {
  return <>{useLocale().t(k)}</>;
}

/** "1 chapter" / "12 questions" as a single text node, correctly pluralised, in the UI language. */
export function Count({ n, noun }: { n: number; noun: CountNoun }) {
  return <>{countLabel(useLocale().locale, n, noun)}</>;
}
