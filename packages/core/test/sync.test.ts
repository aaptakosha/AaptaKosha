import { afterEach, describe, expect, it, vi } from "vitest";
import { PAGE_SIZE, parseSyncCursor, pullUserData, pushUserData, syncUserData, type QueryLike, type SupabaseLike } from "../src/sync";
import { emptyUserData, setPref, toggleBookmark, upsertNote, type UserData } from "../src/userdata";

/**
 * Sync is the only code path where a mistake costs the learner data, so these
 * tests drive a fake Supabase client that behaves like the real one where it
 * matters: it stamps `synced_at` itself, caps a page at PAGE_SIZE rows, and can
 * reject a select (missing column, missing table, no permission) or an upsert
 * (row-level constraint vs a statement-level error).
 */

// The core tsconfig sets "types": [], so Node and DOM globals are not declared.
// One test spies on console.warn; declare just the shape it uses.
declare const console: { warn: (...args: unknown[]) => void };

type Row = Record<string, unknown>;
type PgError = { message: string; code?: string } | null;

const T = (iso: string) => new Date(iso);
const iso = (i: number) => new Date(Date.UTC(2026, 4, 1) + i * 1000).toISOString();

const CONFLICT: Record<string, string> = {
  bookmarks: "id",
  notes: "id",
  progress: "content_id",
  flashcard_reviews: "card_id",
  quiz_attempts: "id",
  study_days: "day",
  user_prefs: "key",
};

type Options = {
  /** Schema before migration 20261211120000: no synced_at column and no user_prefs table. */
  legacy?: boolean;
  /** Only user_prefs is missing (the migration ran on the other tables). */
  noPrefsTable?: boolean;
  selectError?: (table: string, column: string) => PgError;
  upsertError?: (table: string, rows: Row[]) => PgError;
};

function fakeSupabase(opts: Options = {}) {
  const tables: Record<string, Row[]> = {};
  const selects: { table: string; column?: string; since?: string; from: number; to: number }[] = [];
  const upserts: { table: string; rows: Row[] }[] = [];
  let tick = 0;
  // The database writes synced_at, one tick later per row, whatever updated_at the client sent.
  const serverStamp = () => new Date(Date.UTC(2030, 0, 1) + tick++ * 1000).toISOString();

  const missingColumn = { message: "column bookmarks.synced_at does not exist", code: "42703" };
  const missingTable = { message: "Could not find the table 'public.user_prefs'", code: "PGRST205" };

  function query(table: string): QueryLike {
    let column: string | undefined;
    let since: string | undefined;
    let from = 0;
    let to = PAGE_SIZE - 1;
    const run = () => {
      selects.push({ table, column, since, from, to });
      const error = opts.selectError?.(table, column ?? "");
      if (error) return { data: null, error };
      if (opts.legacy && (column === "synced_at" || table === "user_prefs")) {
        return { data: null, error: table === "user_prefs" ? missingTable : missingColumn };
      }
      if (opts.noPrefsTable && table === "user_prefs") return { data: null, error: missingTable };
      const col = column ?? "updated_at";
      const rows = (tables[table] ?? [])
        .filter((r) => !since || String(r[col] ?? "") > since)
        .sort((a, b) => String(a[col] ?? "").localeCompare(String(b[col] ?? "")));
      return { data: rows.slice(from, to + 1), error: null };
    };
    const q = {
      gt(c: string, v: string) {
        column = c;
        since = v;
        return q;
      },
      order(c: string) {
        column = c;
        return q;
      },
      range(a: number, b: number) {
        from = a;
        to = b;
        return q;
      },
      then(onfulfilled: (v: { data: Row[] | null; error: PgError }) => unknown, onrejected?: (e: unknown) => unknown) {
        return Promise.resolve(run()).then(onfulfilled, onrejected);
      },
    };
    return q as unknown as QueryLike;
  }

  const client: SupabaseLike = {
    from(table: string) {
      return {
        select: () => query(table),
        upsert(rows: Row[]) {
          upserts.push({ table, rows });
          const error = opts.upsertError?.(table, rows);
          if (error) return Promise.resolve({ error });
          if ((opts.legacy || opts.noPrefsTable) && table === "user_prefs") return Promise.resolve({ error: missingTable });
          const key = CONFLICT[table] ?? "id";
          const map = new Map((tables[table] ?? []).map((r) => [String(r[key]), r]));
          for (const r of rows) map.set(String(r[key]), opts.legacy ? r : { ...r, synced_at: serverStamp() });
          tables[table] = [...map.values()];
          return Promise.resolve({ error: null });
        },
      };
    },
  };

  return { client, tables, selects, upserts };
}

const note = (id: string, body: string, updatedAt: string): UserData =>
  upsertNote(emptyUserData(), { id, content_id: "charaka.sutra.01", body }, T(updatedAt)).data;

/** Two rounds: the first pushes, the second pulls back what the first pushed, so the cursor holds stamps. */
async function synced(client: SupabaseLike, local: UserData, at: string) {
  const first = await syncUserData(client, "u", local, undefined, () => T(at));
  return syncUserData(client, "u", first.data, first.cursor, () => T(at));
}

afterEach(() => {
  vi.restoreAllMocks();
});

describe("sync cursor", () => {
  it("parses a stored cursor defensively", () => {
    expect(parseSyncCursor(null)).toEqual({ pulled: {} });
    expect(parseSyncCursor("")).toEqual({ pulled: {} });
    expect(parseSyncCursor("{not json")).toEqual({ pulled: {} });
    expect(parseSyncCursor('{"pulled":null}')).toEqual({ pulled: {} });
    expect(parseSyncCursor("[]")).toEqual({ pulled: {} });
    expect(parseSyncCursor('{"pushed_at":"2026-05-01T10:00:00.000Z"}')).toEqual({ pulled: {} });

    const cursor = { mode: "server" as const, pulled: { notes: iso(0) }, pushed_at: iso(1) };
    expect(parseSyncCursor(JSON.stringify(cursor))).toEqual(cursor);
    expect(parseSyncCursor(JSON.stringify({ mode: "client", pulled: { notes: iso(2) } }))).toEqual({
      mode: "client",
      pulled: { notes: iso(2) },
    });
  });
});

describe("pull", () => {
  it("coerces a partial or malformed remote record instead of throwing", async () => {
    const { client, tables } = fakeSupabase();
    const stamp = iso(0);
    tables.notes = [{ id: "n1", content_id: "c", body: null, created_at: stamp, updated_at: stamp, synced_at: stamp }];
    tables.flashcard_reviews = [
      { card_id: "k1", ease: "2.5", interval_days: "3", repetitions: "2", due_at: stamp, updated_at: stamp, synced_at: stamp },
    ];
    tables.progress = [{ content_id: "p1", status: "halfway", updated_at: stamp, synced_at: stamp }];
    tables.quiz_attempts = [
      {
        id: "a1", mode: "weird", total: 10, correct: 4, score: 4, max_score: 10,
        duration_seconds: 60, started_at: stamp, completed_at: stamp, synced_at: stamp,
      },
    ];
    tables.user_prefs = [
      { key: "not-a-pref", value: 1, updated_at: stamp, synced_at: stamp },
      { key: "locale", value: "hi", updated_at: stamp, synced_at: stamp },
    ];

    const { data } = await pullUserData(client);

    expect(data.notes.n1).toMatchObject({ id: "n1", body: "" });
    expect(data.notes.n1!.verse_id).toBeUndefined();
    expect(data.cards.k1).toMatchObject({ ease: 2.5, interval_days: 3, repetitions: 2, lapses: 0 });
    expect(data.progress.p1).toMatchObject({ status: "started", percent: 0 });
    expect(data.attempts.a1).toMatchObject({ mode: "practice", subject_ids: [], answers: {} });
    expect(Object.keys(data.prefs)).toEqual(["locale"]);
    expect(data.prefs.locale?.value).toBe("hi");
  });

  it("pages through the 1,000-row response cap", async () => {
    const { client, tables, selects } = fakeSupabase();
    tables.flashcard_reviews = Array.from({ length: PAGE_SIZE * 2 + 345 }, (_, i) => ({
      card_id: `c${i}`, ease: 2.5, interval_days: 1, repetitions: 1, lapses: 0,
      due_at: iso(0), updated_at: iso(i), synced_at: iso(i),
    }));

    const { data } = await pullUserData(client);

    expect(Object.keys(data.cards)).toHaveLength(PAGE_SIZE * 2 + 345);
    const pages = selects.filter((s) => s.table === "flashcard_reviews");
    expect(pages.map((p) => [p.from, p.to])).toEqual([
      [0, PAGE_SIZE - 1],
      [PAGE_SIZE, PAGE_SIZE * 2 - 1],
      [PAGE_SIZE * 2, PAGE_SIZE * 3 - 1],
    ]);
  });

  it("re-asks for the two minutes before the cursor so a late upload is not missed", async () => {
    const { client, selects } = fakeSupabase();
    const { data, cursor } = await synced(client, note("n1", "a", iso(0)), iso(0));
    selects.length = 0;

    await syncUserData(client, "u", data, cursor, () => T(iso(5)));

    const pulled = cursor.pulled.notes!;
    const notes = selects.filter((s) => s.table === "notes" && s.column === "synced_at");
    expect(notes[0]?.since).toBe(new Date(Date.parse(pulled) - 2 * 60 * 1000).toISOString());
  });

  it("fetches a row the server stamped just before the cursor but committed later", async () => {
    const { client, tables } = fakeSupabase();
    const { cursor } = await synced(client, note("n1", "a", iso(0)), iso(0));
    const stamp = cursor.pulled.notes!;
    // The phone's row reached the table after the browser had already seen a later-stamped row.
    tables.notes!.push({
      id: "n-phone", content_id: "c", body: "phone", created_at: stamp, updated_at: stamp,
      synced_at: new Date(Date.parse(stamp) - 30 * 1000).toISOString(),
    });

    const { data } = await pullUserData(client, cursor);

    expect(data.notes["n-phone"]?.body).toBe("phone");
  });

  it("falls back to client stamps and skips preferences while the migration is missing", async () => {
    const { client, selects } = fakeSupabase({ legacy: true });
    const { data, cursor } = await synced(client, note("n1", "a", iso(0)), iso(0));

    expect(cursor.mode).toBe("client");
    expect(cursor.prefs_pending).toBe(true);

    selects.length = 0;
    await syncUserData(client, "u", data, cursor, () => T(iso(5)));
    const pulled = cursor.pulled.notes!;
    const notes = selects.filter((s) => s.table === "notes");
    expect(notes[0]?.column).toBe("updated_at");
    expect(notes[0]?.since).toBe(new Date(Date.parse(pulled) - 24 * 60 * 60 * 1000).toISOString());
  });

  it("keeps the server cursor when only the preferences table is missing", async () => {
    const { client } = fakeSupabase({ noPrefsTable: true });
    const local = setPref(note("n1", "a", iso(0)), "locale", "hi", T(iso(0)));

    const res = await syncUserData(client, "u", local, undefined, () => T(iso(0)));

    expect(res.cursor.mode).toBe("server");
    expect(res.cursor.prefs_pending).toBe(true);
    expect(res.data.prefs.locale?.value).toBe("hi");
  });
});

describe("push", () => {
  it("chunks rows, stamps the user id and drops local-only fields", async () => {
    const { client, upserts } = fakeSupabase();
    const data = emptyUserData();
    for (let i = 0; i < 1200; i++) {
      data.notes[`n${i}`] = { id: `n${i}`, content_id: "c", body: "b", created_at: iso(i), updated_at: iso(i) };
    }
    data.cards.k1 = {
      card_id: "k1", ease: 2.5, interval_days: 1, repetitions: 1, lapses: 0,
      due_at: iso(0), updated_at: iso(0), introduced_at: iso(0),
    };

    const sent = await pushUserData(client, "user-9", data);

    expect(sent).toBe(1201);
    expect(upserts.filter((u) => u.table === "notes").map((u) => u.rows.length)).toEqual([500, 500, 200]);
    expect(upserts.find((u) => u.table === "notes")!.rows[0]).toMatchObject({ user_id: "user-9", content_id: "c" });
    const card = upserts.find((u) => u.table === "flashcard_reviews")!.rows[0]!;
    expect(card).toMatchObject({ user_id: "user-9", card_id: "k1" });
    expect(card).not.toHaveProperty("introduced_at");
  });

  it("sends only records stamped after the last push, by the column each table stamps", async () => {
    const { client, upserts } = fakeSupabase();
    const data = emptyUserData();
    data.notes.n1 = { id: "n1", content_id: "c", body: "old", created_at: iso(0), updated_at: iso(0) };
    data.notes.n2 = { id: "n2", content_id: "c", body: "new", created_at: iso(3), updated_at: iso(3) };
    data.attempts.a1 = {
      id: "a1", mode: "practice", subject_ids: [], total: 1, correct: 1, score: 1, max_score: 1,
      duration_seconds: 10, answers: {}, started_at: iso(0), completed_at: iso(4),
    };

    await pushUserData(client, "u", data, iso(2));

    expect(upserts.find((u) => u.table === "notes")!.rows.map((r) => r.id)).toEqual(["n2"]);
    expect(upserts.find((u) => u.table === "quiz_attempts")!.rows.map((r) => r.id)).toEqual(["a1"]);
  });

  it("leaves preferences out when the server has no table for them", async () => {
    const { client, upserts } = fakeSupabase({ noPrefsTable: true });
    const data = setPref(emptyUserData(), "locale", "hi", T(iso(0)));

    const sent = await pushUserData(client, "u", data, undefined, { prefs: false });

    expect(sent).toBe(0);
    expect(upserts).toHaveLength(0);
  });

  it("skips only the row the server rejects and warns once", async () => {
    const warn = vi.spyOn(console, "warn").mockImplementation(() => {});
    const { client, tables } = fakeSupabase({
      upsertError: (_table, rows) =>
        rows.some((r) => typeof r.body === "string" && r.body.length > 20000)
          ? { message: "violates check constraint", code: "23514" }
          : null,
    });
    let data = upsertNote(emptyUserData(), { content_id: "c", body: "x".repeat(20001) }, T(iso(0))).data;
    data = upsertNote(data, { content_id: "c", body: "ok" }, T(iso(1))).data;
    data = toggleBookmark(data, "c", "c.1", undefined, T(iso(2)));

    await pushUserData(client, "u", data);

    expect(tables.notes!.map((r) => r.body)).toEqual(["ok"]);
    expect(tables.bookmarks).toHaveLength(1);
    expect(warn).toHaveBeenCalledTimes(1);
  });

  it("stops on a statement-level error instead of dropping every row", async () => {
    const { client, upserts } = fakeSupabase({
      upsertError: (table) => (table === "notes" ? { message: "permission denied for table notes", code: "42501" } : null),
    });
    const data = note("n1", "a", iso(0));

    await expect(pushUserData(client, "u", data)).rejects.toThrow("notes: permission denied for table notes");

    // one attempt, not a row-by-row retry: the row was never the problem
    expect(upserts.filter((u) => u.table === "notes")).toHaveLength(1);
  });
});

describe("one sync round", () => {
  it("keeps the newer copy of a record both sides changed, and does not push the stale one back", async () => {
    const { client, tables, upserts } = fakeSupabase();
    tables.notes = [
      { id: "n1", content_id: "c", body: "from the website", created_at: iso(0), updated_at: iso(300), synced_at: iso(0) },
    ];
    const local = note("n1", "from the phone", iso(60));

    const res = await syncUserData(client, "u", local, undefined, () => T(iso(600)));

    expect(res.data.notes.n1!.body).toBe("from the website");
    expect(upserts.filter((u) => u.table === "notes")).toHaveLength(0);
    expect(tables.notes).toHaveLength(1);
  });

  it("pushes a local edit that is newer than the remote copy", async () => {
    const { client, tables, upserts } = fakeSupabase();
    tables.notes = [
      { id: "n1", content_id: "c", body: "from the website", created_at: iso(0), updated_at: iso(60), synced_at: iso(0) },
    ];
    const local = note("n1", "from the phone", iso(300));

    const res = await syncUserData(client, "u", local, undefined, () => T(iso(600)));

    expect(res.data.notes.n1!.body).toBe("from the phone");
    expect(upserts.find((u) => u.table === "notes")!.rows[0]).toMatchObject({ id: "n1", body: "from the phone" });
    expect(tables.notes![0]!.body).toBe("from the phone");
  });

  it("keeps both sides' records when each device wrote a different one", async () => {
    const { client, tables } = fakeSupabase();
    tables.bookmarks = [
      {
        id: "b-web", content_id: "c", verse_id: "c.web", created_at: iso(0), updated_at: iso(120), synced_at: iso(0),
      },
    ];
    const local = toggleBookmark(emptyUserData(), "c", "c.phone", undefined, T(iso(60)));

    const res = await syncUserData(client, "u", local, undefined, () => T(iso(600)));

    expect(Object.values(res.data.bookmarks).map((b) => b.verse_id).sort()).toEqual(["c.phone", "c.web"]);
    expect(tables.bookmarks).toHaveLength(2);
  });

  it("pushes the merged study day rather than the local copy", async () => {
    const { client, tables, upserts } = fakeSupabase();
    tables.study_days = [
      { day: "2026-05-01", minutes: 3, activities: 6, updated_at: iso(300), synced_at: iso(0) },
    ];
    const local: UserData = {
      ...emptyUserData(),
      study_days: { "2026-05-01": { day: "2026-05-01", minutes: 10, activities: 2, updated_at: iso(60) } },
    };

    await syncUserData(client, "u", local, undefined, () => T(iso(600)));

    expect(upserts.find((u) => u.table === "study_days")!.rows[0]).toMatchObject({
      day: "2026-05-01", minutes: 10, activities: 6,
    });
  });

  it("leaves the caller's cursor alone when the push fails, so the next round retries it", async () => {
    const { client } = fakeSupabase({ upsertError: () => ({ message: "connection reset", code: undefined }) });
    const cursor = parseSyncCursor(null);

    await expect(syncUserData(client, "u", note("n1", "a", iso(0)), cursor, () => T(iso(0)))).rejects.toThrow(
      "connection reset",
    );

    expect(cursor).toEqual({ pulled: {} });
  });

  it("pushes preferences in full once the table exists", async () => {
    const opts: Options = { noPrefsTable: true };
    const { client, tables } = fakeSupabase(opts);
    const local = setPref(note("n1", "a", iso(0)), "locale", "hi", T(iso(0)));

    const first = await syncUserData(client, "u", local, undefined, () => T(iso(0)));
    expect(first.cursor.prefs_pending).toBe(true);
    expect(tables.user_prefs).toBeUndefined();

    opts.noPrefsTable = false;
    const second = await syncUserData(client, "u", first.data, first.cursor, () => T(iso(600)));

    expect(tables.user_prefs).toEqual([expect.objectContaining({ key: "locale", value: "hi", user_id: "u" })]);
    expect(second.cursor.prefs_pending).toBeUndefined();
  });

  it("writes nothing when neither side changed", async () => {
    const { client, upserts } = fakeSupabase();
    const first = await syncUserData(client, "u", note("n1", "a", iso(0)), undefined, () => T(iso(0)));
    upserts.length = 0;

    const second = await syncUserData(client, "u", first.data, first.cursor, () => T(iso(600)));

    expect(second.pushed).toBe(0);
    expect(upserts).toHaveLength(0);
    expect(second.data.notes.n1!.body).toBe("a");
  });
});
