import { describe, expect, it } from "vitest";
import {
  LEGACY_DATA_KEY,
  clearLocalData,
  hasRecords,
  openLocalData,
  saveLocalData,
  syncCursorKey,
  userDataKey,
  type KeyValueStore,
} from "../src/local-store";
import { emptyUserData, liveBookmarks, liveNotes, setPref, toggleBookmark, upsertNote, type UserData } from "../src/userdata";

/**
 * Local storage is what the app reads before the network answers, and the only
 * copy of the data while signed out. These tests cover the rules that keep two
 * people on one phone apart, and that keep a learner from losing what they
 * wrote on the landing page before they had an account.
 */

const T = (iso: string) => new Date(iso);

function mem(): { map: Map<string, string>; store: KeyValueStore } {
  const map = new Map<string, string>();
  return {
    map,
    store: {
      getItem: (k) => map.get(k) ?? null,
      setItem: (k, v) => void map.set(k, v),
      removeItem: (k) => void map.delete(k),
    },
  };
}

/** AsyncStorage on the phone answers with promises, not values. */
function asyncMem(): { map: Map<string, string>; store: KeyValueStore } {
  const map = new Map<string, string>();
  return {
    map,
    store: {
      getItem: async (k) => map.get(k) ?? null,
      setItem: async (k, v) => void map.set(k, v),
      removeItem: async (k) => void map.delete(k),
    },
  };
}

const bookmark = (contentId: string, at: string): UserData =>
  toggleBookmark(emptyUserData(), contentId, undefined, undefined, T(at));

const stored = (map: Map<string, string>, userId: string | null) => map.get(userDataKey(userId));

describe("keys", () => {
  it("gives the guest and every account its own slot", () => {
    expect(userDataKey(null)).toBe("aaptakosha:userdata:v2:guest");
    expect(userDataKey("")).toBe("aaptakosha:userdata:v2:guest");
    expect(userDataKey("user-a")).toBe("aaptakosha:userdata:v2:user-a");
    expect(userDataKey("user-b")).not.toBe(userDataKey("user-a"));
    expect(syncCursorKey("user-a")).toBe("aaptakosha:sync:v1:user-a");
  });

  it("counts preferences as records but an empty object as nothing", () => {
    expect(hasRecords(emptyUserData())).toBe(false);
    expect(hasRecords(setPref(emptyUserData(), "locale", "hi", T("2026-05-01T10:00:00Z")))).toBe(true);
  });
});

describe("reading and writing", () => {
  it("round-trips each account's data and the guest's", async () => {
    const { map, store } = mem();
    await saveLocalData(store, "user-a", bookmark("c.a", "2026-05-01T10:00:00Z"));
    await saveLocalData(store, "user-b", bookmark("c.b", "2026-05-01T10:00:00Z"));

    expect(liveBookmarks(await openLocalData(store, "user-b")).map((b) => b.content_id)).toEqual(["c.b"]);
    expect(liveBookmarks(await openLocalData(store, "user-a")).map((b) => b.content_id)).toEqual(["c.a"]);
    expect(stored(map, "user-c")).toBeUndefined();

    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T10:00:00Z"));
    expect(liveBookmarks(await openLocalData(store, null)).map((b) => b.content_id)).toEqual(["c.guest"]);
  });

  it("treats a corrupt stored value as empty instead of throwing", async () => {
    const { map, store } = mem();
    map.set(userDataKey("user-a"), "{not json");

    expect(await openLocalData(store, "user-a")).toEqual(emptyUserData());
    // the bad bytes are left alone until the next save overwrites them
    expect(stored(map, "user-a")).toBe("{not json");
  });

  it("works with an async store", async () => {
    const { store } = asyncMem();
    await saveLocalData(store, "user-a", bookmark("c.a", "2026-05-01T10:00:00Z"));
    expect(liveBookmarks(await openLocalData(store, "user-a"))).toHaveLength(1);
    expect(liveBookmarks(await clearLocalData(store, "user-a"))).toHaveLength(0);
  });
});

describe("guest data", () => {
  it("is adopted by the first account that signs in, once", async () => {
    const { map, store } = mem();
    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T10:00:00Z"));

    expect(liveBookmarks(await openLocalData(store, "user-a"))).toHaveLength(1);
    expect(map.has(userDataKey(null))).toBe(false);
    expect(liveBookmarks(await openLocalData(store, "user-b"))).toHaveLength(0);
  });

  it("is merged into the account rather than replacing it", async () => {
    const { store } = mem();
    await saveLocalData(store, "user-a", upsertNote(emptyUserData(), { id: "n1", content_id: "c", body: "mine" }, T("2026-05-01T10:00:00Z")).data);
    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T11:00:00Z"));

    const opened = await openLocalData(store, "user-a");

    expect(liveNotes(opened)).toHaveLength(1);
    expect(liveBookmarks(opened).map((b) => b.content_id)).toEqual(["c.guest"]);
  });

  it("keeps the newer copy when the guest and the account hold the same note", async () => {
    const { store } = mem();
    const guestNote = upsertNote(emptyUserData(), { id: "n1", content_id: "c", body: "written before signing in" }, T("2026-05-01T10:05:00Z")).data;
    const accountNote = upsertNote(emptyUserData(), { id: "n1", content_id: "c", body: "written on the other phone" }, T("2026-05-01T10:00:00Z")).data;
    await saveLocalData(store, "user-a", accountNote);
    await saveLocalData(store, null, guestNote);

    expect(liveNotes(await openLocalData(store, "user-a"))[0]!.body).toBe("written before signing in");
  });

  it("leaves the guest slot alone while signed out", async () => {
    const { map, store } = mem();
    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T10:00:00Z"));

    await openLocalData(store, null);

    expect(map.has(userDataKey(null))).toBe(true);
  });

  it("clears a guest slot that holds nothing", async () => {
    const { map, store } = mem();
    map.set(userDataKey(null), JSON.stringify(emptyUserData()));

    await openLocalData(store, "user-a");

    expect(map.has(userDataKey(null))).toBe(false);
  });
});

describe("legacy key", () => {
  it("moves the old shared key into the guest slot once, keeping guest data", async () => {
    const { map, store } = mem();
    map.set(LEGACY_DATA_KEY, JSON.stringify(bookmark("c.old", "2026-05-01T10:00:00Z")));
    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T09:00:00Z"));

    const opened = await openLocalData(store, null);

    expect(liveBookmarks(opened).map((b) => b.content_id).sort()).toEqual(["c.guest", "c.old"]);
    expect(map.has(LEGACY_DATA_KEY)).toBe(false);
    expect(liveBookmarks(JSON.parse(stored(map, null)!)).map((b) => b.content_id)).toHaveLength(2);
  });

  it("removes a corrupt legacy value without losing the guest copy", async () => {
    const { map, store } = mem();
    map.set(LEGACY_DATA_KEY, "{not json");
    await saveLocalData(store, null, bookmark("c.guest", "2026-05-01T10:00:00Z"));

    expect(liveBookmarks(await openLocalData(store, null))).toHaveLength(1);
    expect(map.has(LEGACY_DATA_KEY)).toBe(false);
  });
});

describe("signing out", () => {
  it("removes this account's data and sync cursor but not another account's", async () => {
    const { map, store } = mem();
    await saveLocalData(store, "user-a", bookmark("c.a", "2026-05-01T10:00:00Z"));
    await saveLocalData(store, "user-b", bookmark("c.b", "2026-05-01T10:00:00Z"));
    map.set(syncCursorKey("user-a"), JSON.stringify({ pulled: {} }));
    map.set(syncCursorKey("user-b"), JSON.stringify({ pulled: {} }));

    const after = await clearLocalData(store, "user-a");

    expect(hasRecords(after)).toBe(false);
    expect(map.has(userDataKey("user-a"))).toBe(false);
    expect(map.has(syncCursorKey("user-a"))).toBe(false);
    expect(map.has(userDataKey("user-b"))).toBe(true);
    expect(map.has(syncCursorKey("user-b"))).toBe(true);
    expect(liveBookmarks(await openLocalData(store, "user-b")).map((b) => b.content_id)).toEqual(["c.b"]);
  });
});
