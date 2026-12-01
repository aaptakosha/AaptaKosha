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
  toggleBookmark,
  upsertNote,
} from "../src/userdata";
import { computeDashboard } from "../src/dashboard";
import { pushUserData, pullUserData, type SupabaseLike } from "../src/sync";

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
  function fakeClient() {
    const tables: Record<string, Record<string, unknown>[]> = {};
    const client: SupabaseLike = {
      from(table) {
        return {
          select: () => Promise.resolve({ data: tables[table] ?? [], error: null }),
          upsert: (rows) => {
            tables[table] = [...(tables[table] ?? []), ...rows];
            return Promise.resolve({ error: null });
          },
        };
      },
    };
    return { client, tables };
  }
  it("round-trips user data through the tables with the user id attached", async () => {
    const { client, tables } = fakeClient();
    let d = toggleBookmark(emptyUserData(), "c", "c.1", undefined, T("1"));
    d = recordReview(d, "card", 5, T("1"));
    await pushUserData(client, "user-1", d);
    expect(tables.bookmarks![0]).toMatchObject({ user_id: "user-1", content_id: "c" });
    const pulled = await pullUserData(client);
    expect(Object.values(pulled.bookmarks)[0]!.verse_id).toBe("c.1");
    expect(pulled.cards.card!.repetitions).toBe(1);
  });
});
