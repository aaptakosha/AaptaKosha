/**
 * Language, Supabase session and learner data for the mobile app.
 * Learner data lives in AsyncStorage first (works offline) and syncs to
 * Supabase whenever the learner is signed in and online.
 */
import AsyncStorage from "@react-native-async-storage/async-storage";
import type { Session } from "@supabase/supabase-js";
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import {
  DEFAULT_LOCALE,
  emptyUserData,
  isLocale,
  parseUserData,
  syncUserData,
  t as translate,
  type Locale,
  type MessageKey,
  type SupabaseLike,
  type UserData,
} from "@aaptakosha/core";
import { supabase } from "./supabase";

const LOCALE_KEY = "aaptakosha:locale";
const DATA_KEY = "aaptakosha:userdata:v1";

type SyncState = "idle" | "syncing" | "synced" | "error";
type Ctx = {
  locale: Locale;
  setLocale: (l: Locale) => void;
  t: (k: MessageKey) => string;
  data: UserData;
  update: (fn: (d: UserData) => UserData) => void;
  session: Session | null;
  configured: boolean;
  sync: SyncState;
  syncNow: () => Promise<void>;
  signOut: () => Promise<void>;
};

const AppContext = createContext<Ctx | null>(null);

export function AppProviders({ children }: { children: ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(DEFAULT_LOCALE);
  const [data, setData] = useState<UserData>(emptyUserData);
  const [loaded, setLoaded] = useState(false);
  const [session, setSession] = useState<Session | null>(null);
  const [sync, setSync] = useState<SyncState>("idle");
  const dataRef = useRef(data);
  useEffect(() => {
    dataRef.current = data;
  }, [data]);

  useEffect(() => {
    void (async () => {
      const [l, d] = await Promise.all([AsyncStorage.getItem(LOCALE_KEY), AsyncStorage.getItem(DATA_KEY)]);
      if (isLocale(l)) setLocaleState(l);
      setData(parseUserData(d));
      setLoaded(true);
    })();
  }, []);

  useEffect(() => {
    if (loaded) void AsyncStorage.setItem(DATA_KEY, JSON.stringify(data));
  }, [data, loaded]);

  useEffect(() => {
    if (!supabase) return;
    supabase.auth.getSession().then(({ data: s }) => setSession(s.session));
    const { data: sub } = supabase.auth.onAuthStateChange((_e, s) => setSession(s));
    return () => sub.subscription.unsubscribe();
  }, []);

  const syncNow = useCallback(async () => {
    if (!supabase || !session) return;
    setSync("syncing");
    try {
      const merged = await syncUserData(supabase as unknown as SupabaseLike, session.user.id, dataRef.current);
      setData(merged);
      setSync("synced");
    } catch (e) {
      console.warn("sync failed", e);
      setSync("error");
    }
  }, [session]);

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

  const setLocale = useCallback((l: Locale) => {
    setLocaleState(l);
    void AsyncStorage.setItem(LOCALE_KEY, l);
  }, []);

  const signOut = useCallback(async () => {
    await supabase?.auth.signOut();
    setSession(null);
    setSync("idle");
  }, []);

  const value = useMemo<Ctx>(
    () => ({ locale, setLocale, t: (k) => translate(locale, k), data, update, session, configured: !!supabase, sync, syncNow, signOut }),
    [locale, setLocale, data, update, session, sync, syncNow, signOut],
  );
  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

export function useApp(): Ctx {
  const v = useContext(AppContext);
  if (!v) throw new Error("useApp outside AppProviders");
  return v;
}
