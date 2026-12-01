"use client";
/**
 * App-wide client state: UI language, Supabase session, and the learner's
 * data (local-first in localStorage, synced to Supabase when signed in).
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import type { Session } from "@supabase/supabase-js";
import {
  DEFAULT_LOCALE,
  isLocale,
  parseUserData,
  syncUserData,
  t as translate,
  type Locale,
  type MessageKey,
  type SupabaseLike,
  type UserData,
} from "@aaptakosha/core";
import { getSupabase } from "@/lib/supabase";

const LOCALE_KEY = "aaptakosha:locale";
const DATA_KEY = "aaptakosha:userdata:v1";

type LocaleCtx = { locale: Locale; setLocale: (l: Locale) => void; t: (k: MessageKey) => string };
const LocaleContext = createContext<LocaleCtx | null>(null);

type SyncState = "idle" | "syncing" | "synced" | "error" | "offline";
type DataCtx = {
  data: UserData;
  update: (fn: (d: UserData) => UserData) => void;
  session: Session | null;
  authReady: boolean;
  configured: boolean;
  sync: SyncState;
  syncNow: () => Promise<void>;
  signOut: () => Promise<void>;
};
const DataContext = createContext<DataCtx | null>(null);

export function Providers({ children }: { children: ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(DEFAULT_LOCALE);
  const [data, setData] = useState<UserData>(() => parseUserData(null));
  const [loaded, setLoaded] = useState(false);
  const [session, setSession] = useState<Session | null>(null);
  const [authReady, setAuthReady] = useState(false);
  const [sync, setSync] = useState<SyncState>("idle");
  const dataRef = useRef(data);
  useEffect(() => {
    dataRef.current = data;
  }, [data]);
  const supabase = getSupabase();

  useEffect(() => {
    const stored = localStorage.getItem(LOCALE_KEY);
    if (isLocale(stored)) setLocaleState(stored);
    setData(parseUserData(localStorage.getItem(DATA_KEY)));
    setLoaded(true);
  }, []);

  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  useEffect(() => {
    if (loaded) localStorage.setItem(DATA_KEY, JSON.stringify(data));
  }, [data, loaded]);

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

  const syncNow = useCallback(async () => {
    if (!supabase || !session) return;
    if (typeof navigator !== "undefined" && !navigator.onLine) {
      setSync("offline");
      return;
    }
    setSync("syncing");
    try {
      const merged = await syncUserData(supabase as unknown as SupabaseLike, session.user.id, dataRef.current);
      setData(merged);
      setSync("synced");
    } catch (e) {
      console.warn("sync failed", e);
      setSync("error");
    }
  }, [supabase, session]);

  // Sync on sign-in, then shortly after local changes.
  useEffect(() => {
    if (session && loaded) void syncNow();
  }, [session, loaded, syncNow]);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const update = useCallback(
    (fn: (d: UserData) => UserData) => {
      setData((d) => fn(d));
      if (timer.current) clearTimeout(timer.current);
      timer.current = setTimeout(() => void syncNow(), 4000);
    },
    [syncNow],
  );

  const signOut = useCallback(async () => {
    await supabase?.auth.signOut();
    setSession(null);
    setSync("idle");
  }, [supabase]);

  const setLocale = useCallback((l: Locale) => {
    setLocaleState(l);
    localStorage.setItem(LOCALE_KEY, l);
  }, []);

  const localeValue = useMemo<LocaleCtx>(() => ({ locale, setLocale, t: (k) => translate(locale, k) }), [locale, setLocale]);
  const dataValue = useMemo<DataCtx>(
    () => ({ data, update, session, authReady, configured: !!supabase, sync, syncNow, signOut }),
    [data, update, session, authReady, supabase, sync, syncNow, signOut],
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
