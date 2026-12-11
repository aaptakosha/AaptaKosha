import { describe, expect, it } from "vitest";
import {
  deleteNote,
  emptyUserData,
  isBookmarked,
  liveBookmarks,
  liveNotes,
  mergeUserData,
  parseUserData,
  recordProgress,
  recordReview,
  setPref,
  toggleBookmark,
  upsertNote,
} from "../src/userdata";
import { computeDashboard } from "../src/dashboard";
import { pushUserData, pullUserData, syncUserData, type QueryLike, type SupabaseLike } from "../src/sync";
import { LEGACY_DATA_KEY, clearLocalData, openLocalData, saveLocalData, userDataKey } from "../src/local-store";

const T = (s: string) => new Date(`2026-05-0${s}T10:00:00.000Z`);

describe("user data", () => {
  it("toggles bookmarks with soft delete", () => {
    let d = toggleBookmark(emptyUserData(), "charaka.sutra.01", "charaka.sutra.01.015", undefined, T("1"));
    expect(isBookmarked(d, "charaka.sutra.01", "charaka.sutra.01.015")).toBe(true);
    d = toggleBookmark(d, "charaka.sutra.01", "charaka.sutra.01.015", undefined, T("2"));
    expect(isBookmarked(d, "charaka.sutra.01", "charaka.sutra.01.015")).toBe(false);
    expect(liveBookmarks(d)).toHaveLength(0);
    expect(Object.keys(d.bookmarks)).toHaveLength(1);
  });
  it("creates, edits and deletes notes", () => {
    const { data, note } = upsertNote(emptyUserData(), { content_id: "x", body: "पहला" }, T("1"));
    const edited = upsertNote(data, { id: note.id, content_id: "x", body: "दूसरा" }, T("2")).data;
    expect(liveNotes(edited)[0]!.body).toBe("दूसरा");
    expect(liveNotes(deleteNote(edited, note.id, T("3")))).toHaveLength(0);
  });
  it("progress never goes backwards and marks study days", () => {
    let d = recordProgress(emptyUserData(), "c", 60, "c.10", T("1"));
    d = recordProgress(d, "c", 20, undefined, T("2"));
    expect(d.progress.c).toMatchObject({ percent: 60, last_verse_id: "c.10", status: "started" });
    expect(Object.keys(d.study_days)).toHaveLength(2);
  });
  it("merges by last write wins", () => {
    const a = upsertNote(emptyUserData(), { id: "n1", content_id: "x", body: "old" }, T("1")).data;
    const b = upsertNote(emptyUserData(), { id: "n1", content_id: "x", body: "new" }, T("2")).data;
    expect(mergeUserData(a, b).notes.n1!.body).toBe("new");
    expect(mergeUserData(b, a).notes.n1!.body).toBe("new");
  });
  it("parses stored data defensively", () => {
    expect(parseUserData("not json")).toEqual(emptyUserData());
    expect(parseUserData(null)).toEqual(emptyUserData());
  });
  it("feeds the dashboard", () => {
    let d = recordProgress(emptyUserData(), "c1", 100, undefined, T("1"));
    d = recordReview(d, "card1", 4, T("2"));
    const dash = computeDashboard(
      d,
      [{ content_id: "c1", kind: "samhita_chapter", path: "x", order: 1, text_id: "charaka" }],
      ["card1", "card2"],
      T("3"),
    );
    expect(dash.chapters.completed).toBe(1);
    expect(dash.cards.seen).toBe(1);
    expect(dash.streak.current).toBe(2);
  });
});

describe("sync", () => {
  function fakeClient(opts: { legacy?: boolean } = {}) {
    // the server clock: every write gets a later synced_at, whatever updated_at the client sent
    let tick = 0;
    const server = { next: () => `2030-01-01T00:00:${String(++tick).padStart(2, "0")}.000Z` };
    const tables: Record<string, Record<string, unknown>[]> = {};
    const calls: { table: string; since?: string; from: number }[] = [];
    const upserts: { table: string; n: number }[] = [];
    const client: SupabaseLike = {
      from(table) {
        return {
          select: () => {
            let since: string | undefined;
            let col = "updated_at";
            const q: QueryLike = {
              gt(c, v) { col = c; since = v; return q; },
              order(c) { col = c; return q; },
              range(from, to) {
                calls.push({ table, since, from });
                if (opts.legacy && (col === "synced_at" || table === "user_prefs")) {
                  const error = table === "user_prefs" ? { message: "Could not find the table 'public.user_prefs'", code: "PGRST205" } : { message: "column bookmarks.synced_at does not exist", code: "42703" };
                  return { ...q, then: (res: (v: { data: null; error: typeof error }) => unknown) => Promise.resolve({ data: null, error }).then(res) } as unknown as QueryLike;
                }
                const all = (tables[table] ?? []).filter((r) => !since || String(r[col]) > since).sort((a, b) => String(a[col]).localeCompare(String(b[col])));
                const page = all.slice(from, to + 1);
                return { ...q, then: (res: (v: { data: Record<string, unknown>[]; error: null }) => unknown) => Promise.resolve({ data: page, error: null }).then(res) } as QueryLike;
              },
              then: (res) => Promise.resolve({ data: tables[table] ?? [], error: null }).then(res),
            };
            return q;
          },
          upsert: (rows) => {
            upserts.push({ table, n: rows.length });
            if (opts.legacy && table === "user_prefs") return Promise.resolve({ error: { message: "Could not find the table 'public.user_prefs'", code: "PGRST205" } });
            const bad = rows.find((r) => typeof r.body === "string" && r.body.length > 20000);
            if (bad) return Promise.resolve({ error: { message: "violates check constraint", code: "23514" } });
            const key = (r: Record<string, unknown>) => String(r.id ?? r.card_id ?? r.content_id ?? r.day ?? r.key);
            const map = new Map((tables[table] ?? []).map((r) => [key(r), r]));
            for (const r of rows) map.set(key(r), opts.legacy ? r : { ...r, synced_at: server.next() });
            tables[table] = [...map.values()];
            return Promise.resolve({ error: null });
          },
        };
      },
    };
    return { client, tables, calls, upserts };
  }
  it("round-trips user data through the tables with the user id attached", async () => {
    const { client, tables } = fakeClient();
    let d = toggleBookmark(emptyUserData(), "c", "c.1", undefined, T("1"));
    d = recordReview(d, "card", 5, T("1"));
    await pushUserData(client, "user-1", d);
    expect(tables.bookmarks![0]).toMatchObject({ user_id: "user-1", content_id: "c" });
    const { data: pulled } = await pullUserData(client);
    expect(Object.values(pulled.bookmarks)[0]!.verse_id).toBe("c.1");
    expect(pulled.cards.card!.repetitions).toBe(1);
  });
  it("pages past the 1,000-row cap", async () => {
    const { client, tables } = fakeClient();
    tables.flashcard_reviews = Array.from({ length: 2345 }, (_, i) => ({
      card_id: `c${i}`, ease: 2.5, interval_days: 1, repetitions: 1, lapses: 0,
      due_at: "2026-05-02T00:00:00.000Z", updated_at: `2026-05-01T00:00:${String(i % 60).padStart(2, "0")}.${String(i).padStart(4, "0")}Z`,
    }));
    const { data } = await pullUserData(client);
    expect(Object.keys(data.cards)).toHaveLength(2345);
  });
  it("pushes only what changed and pulls only what is new", async () => {
    const { client, upserts, calls } = fakeClient();
    let local = toggleBookmark(emptyUserData(), "c", "c.1", undefined, T("1"));
    local = recordReview(local, "card", 5, T("1"));
    const first = await syncUserData(client, "u", local, undefined, () => T("2"));
    expect(first.pushed).toBe(3); // bookmark, card, study day
    upserts.length = 0;
    calls.length = 0;
    const second = await syncUserData(client, "u", first.data, first.cursor, () => T("3"));
    expect(second.pushed).toBe(0);
    const later = toggleBookmark(second.data, "c", "c.2", undefined, T("4"));
    calls.length = 0;
    const third = await syncUserData(client, "u", later, second.cursor, () => T("4"));
    expect(third.pushed).toBe(1);
    // once rows have been seen, pulls ask only for newer ones
    for (const t of ["bookmarks", "flashcard_reviews", "study_days"]) expect(calls.find((c) => c.table === t)?.since).toBeDefined();
  });
  it("pulls a change uploaded late with an older edit time (phone ↔ website)", async () => {
    const { client } = fakeClient();
    // the website syncs a bookmark edited at 10:02
    const web0 = await syncUserData(client, "u", toggleBookmark(emptyUserData(), "c", "c.web", undefined, T("3")), undefined, () => T("3"));
    const web1 = await syncUserData(client, "u", web0.data, web0.cursor, () => T("3")); // has now seen its own row
    // the phone bookmarked a verse earlier but only uploads it later
    const phone = toggleBookmark(emptyUserData(), "c", "c.phone", undefined, T("2"));
    await syncUserData(client, "u", phone, undefined, () => T("4"));
    // the website's next pull must still see it, although its edit time is older than anything the website had seen
    const web2 = await syncUserData(client, "u", web1.data, web1.cursor, () => T("5"));
    expect(liveBookmarks(web2.data).map((b) => b.verse_id).sort()).toEqual(["c.phone", "c.web"]);
  });
  it("syncs preferences (reader settings, language) last-write-wins", async () => {
    const { client } = fakeClient();
    const phone = setPref(emptyUserData(), "reader", { layer: "tika", shloka: 26, hindi: 18, lh: 1.9, tint: "night" }, T("3"));
    await syncUserData(client, "u", phone, undefined, () => T("3"));
    const web = setPref(emptyUserData(), "reader", { layer: "shloka" }, T("2"));
    const res = await syncUserData(client, "u", web, undefined, () => T("4"));
    expect(res.data.prefs.reader?.value).toMatchObject({ layer: "tika", tint: "night" });
  });
  it("skips a row the server rejects instead of blocking every later sync", async () => {
    const { client, tables } = fakeClient();
    let d = upsertNote(emptyUserData(), { content_id: "c", body: "x".repeat(20001) }, T("1")).data;
    d = upsertNote(d, { content_id: "c", body: "ok" }, T("2")).data;
    d = toggleBookmark(d, "c", "c.1", undefined, T("3"));
    await syncUserData(client, "u", d, undefined, () => T("4"));
    expect(tables.notes!.map((r) => r.body)).toEqual(["ok"]);
    expect(tables.bookmarks).toHaveLength(1);
  });
  it("falls back to the old cursor while the server migration is not applied", async () => {
    const { client, tables } = fakeClient({ legacy: true });
    let d = toggleBookmark(emptyUserData(), "c", "c.1", undefined, T("1"));
    d = setPref(d, "locale", "hi", T("1"));
    const first = await syncUserData(client, "u", d, undefined, () => T("2"));
    expect(first.cursor.mode).toBe("client");
    expect(first.cursor.prefs_pending).toBe(true);
    expect(tables.bookmarks).toHaveLength(1);
    expect(tables.user_prefs).toBeUndefined();
  });
});

describe("per-account local storage", () => {
  const mem = () => {
    const m = new Map<string, string>();
    return { m, store: { getItem: (k: string) => m.get(k) ?? null, setItem: (k: string, v: string) => void m.set(k, v), removeItem: (k: string) => void m.delete(k) } };
  };
  it("keeps accounts apart and clears on sign-out", async () => {
    const { m, store } = mem();
    const a = toggleBookmark(await openLocalData(store, "user-a"), "c", "c.1", undefined, T("1"));
    await saveLocalData(store, "user-a", a);
    const b = await openLocalData(store, "user-b");
    expect(liveBookmarks(b)).toHaveLength(0);
    const guest = await clearLocalData(store, "user-a");
    expect(liveBookmarks(guest)).toHaveLength(0);
    expect(m.has(userDataKey("user-a"))).toBe(false);
    expect(liveBookmarks(await openLocalData(store, "user-b"))).toHaveLength(0);
  });
  it("adopts guest data into the first account that signs in, once", async () => {
    const { m, store } = mem();
    await saveLocalData(store, null, toggleBookmark(emptyUserData(), "g", undefined, undefined, T("1")));
    expect(liveBookmarks(await openLocalData(store, "user-a"))).toHaveLength(1);
    expect(m.has(userDataKey(null))).toBe(false);
    expect(liveBookmarks(await openLocalData(store, "user-b"))).toHaveLength(0);
  });
  it("migrates the old shared key into the guest slot", async () => {
    const { m, store } = mem();
    m.set(LEGACY_DATA_KEY, JSON.stringify(toggleBookmark(emptyUserData(), "old", undefined, undefined, T("1"))));
    expect(liveBookmarks(await openLocalData(store, null))).toHaveLength(1);
    expect(m.has(LEGACY_DATA_KEY)).toBe(false);
  });
  it("merges study days by max so two devices do not lose activity", () => {
    const x = { ...emptyUserData(), study_days: { "2026-05-01": { day: "2026-05-01", minutes: 10, activities: 2, updated_at: "2026-05-01T10:00:00Z" } } };
    const y = { ...emptyUserData(), study_days: { "2026-05-01": { day: "2026-05-01", minutes: 3, activities: 6, updated_at: "2026-05-01T11:00:00Z" } } };
    expect(mergeUserData(x, y).study_days["2026-05-01"]).toMatchObject({ minutes: 10, activities: 6 });
  });
});
