import { describe, expect, it } from "vitest";
import {
  authStorageKey,
  createAuthStorage,
  DEFAULT_CHUNK_BYTES,
  isSessionKey,
  type AuthStorageOptions,
  type PlainStore,
  type SecureStoreLike,
} from "../src/auth-storage";

const STORAGE_KEY = "sb-abcdefgh-auth-token";
const VERIFIER_KEY = `${STORAGE_KEY}-code-verifier`;

/** Android refuses a keystore value over 2048 bytes; the fake does the same. */
const ANDROID_LIMIT = 2048;

function bytes(text: string): number {
  let total = 0;
  for (const ch of text) {
    const cp = ch.codePointAt(0) ?? 0;
    total += cp < 0x80 ? 1 : cp < 0x800 ? 2 : cp < 0x10000 ? 3 : 4;
  }
  return total;
}

class MemoryPlain implements PlainStore {
  readonly map = new Map<string, string>();
  writes = 0;
  failWrites = false;
  constructor(entries: Record<string, string> = {}) {
    for (const [k, v] of Object.entries(entries)) this.map.set(k, v);
  }
  getItem(key: string): string | null {
    return this.map.get(key) ?? null;
  }
  setItem(key: string, value: string): void {
    this.writes += 1;
    if (this.failWrites) throw new Error("plain store failed");
    this.map.set(key, value);
  }
  removeItem(key: string): void {
    this.map.delete(key);
  }
  getAllKeys(): string[] {
    return [...this.map.keys()];
  }
}

class MemorySecure implements SecureStoreLike {
  readonly map = new Map<string, string>();
  /** Throws once the counter reaches this write, to imitate a killed app. */
  interruptAfter: number | null = null;
  /** Every call fails, as when there is no keystore at all. */
  unavailable = false;
  /** Silently stores something else, to prove the read-back check works. */
  corruptWrites = false;
  writes = 0;
  maxValueBytes = ANDROID_LIMIT;

  private guard(): void {
    if (this.unavailable) throw new Error("keystore unavailable");
  }
  async getItem(key: string): Promise<string | null> {
    this.guard();
    return this.map.get(key) ?? null;
  }
  async setItem(key: string, value: string): Promise<void> {
    this.guard();
    this.writes += 1;
    if (this.interruptAfter != null && this.writes > this.interruptAfter) throw new Error("app killed");
    if (bytes(value) > this.maxValueBytes) throw new Error("value too large for the keystore");
    this.map.set(key, this.corruptWrites ? value.slice(0, 10) : value);
  }
  async removeItem(key: string): Promise<void> {
    this.guard();
    this.map.delete(key);
  }
  keys(): string[] {
    return [...this.map.keys()];
  }
}

/**
 * Shaped like a real Google sign-in session: a long JWT plus the user object and
 * its identity, which together run past Android's 2048-byte keystore limit.
 */
function session(extra = ""): string {
  return JSON.stringify({
    access_token: `eyJhbGciOiJIUzI1NiJ9.${"a".repeat(720)}.c2lnbmF0dXJl`,
    token_type: "bearer",
    expires_in: 3600,
    expires_at: 1_800_000_000,
    refresh_token: `rt_${"r".repeat(43)}`,
    user: {
      id: "5c1f0e6a-0000-4000-8000-000000000000",
      aud: "authenticated",
      role: "authenticated",
      email: "student.name@example.com",
      email_confirmed_at: "2026-12-01T10:00:00Z",
      confirmed_at: "2026-12-01T10:00:00Z",
      last_sign_in_at: "2026-12-23T18:00:00Z",
      app_metadata: { provider: "google", providers: ["google"] },
      user_metadata: {
        iss: "https://accounts.google.com",
        sub: "112233445566778899000",
        name: extra,
        full_name: extra,
        email_verified: true,
        picture: `https://lh3.googleusercontent.com/a/${"B".repeat(120)}`,
        locale: "en",
      },
      identities: [
        {
          identity_id: "9a8b7c6d-0000-4000-8000-000000000000",
          id: "112233445566778899000",
          user_id: "5c1f0e6a-0000-4000-8000-000000000000",
          identity_data: { email: "student.name@example.com", email_verified: true, sub: "112233445566778899000" },
          provider: "google",
          last_sign_in_at: "2026-12-23T18:00:00Z",
          created_at: "2026-12-01T10:00:00Z",
          updated_at: "2026-12-23T18:00:00Z",
        },
      ],
      created_at: "2026-12-01T10:00:00Z",
      updated_at: "2026-12-23T18:00:00Z",
      is_anonymous: false,
    },
  });
}

function build(overrides: Partial<AuthStorageOptions> = {}) {
  const plain = (overrides.plain as MemoryPlain | undefined) ?? new MemoryPlain();
  const secure = overrides.secure === undefined ? new MemorySecure() : (overrides.secure as MemorySecure | null);
  const storage = createAuthStorage({ plain, secure, storageKey: STORAGE_KEY, ...overrides, });
  return { plain, secure, storage };
}

describe("authStorageKey", () => {
  it("matches the key supabase-js derives from the project URL", () => {
    expect(authStorageKey("https://abcdefgh.supabase.co")).toBe("sb-abcdefgh-auth-token");
    expect(authStorageKey("https://abcdefgh.supabase.co/")).toBe("sb-abcdefgh-auth-token");
    expect(authStorageKey("http://127.0.0.1:54321")).toBe("sb-127-auth-token");
  });

  it("recognises the keys supabase-js writes", () => {
    expect(isSessionKey(STORAGE_KEY)).toBe(true);
    expect(isSessionKey(VERIFIER_KEY)).toBe(true);
    expect(isSessionKey("aaptakosha:userdata:v2:guest")).toBe(false);
    expect(isSessionKey("sb-abcdefgh-auth-token-extra")).toBe(false);
  });
});

describe("session in the keystore", () => {
  it("round-trips a session", async () => {
    const { storage, plain } = build();
    await storage.setItem(STORAGE_KEY, session());
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    expect(plain.map.size).toBe(0);
  });

  it("returns null for a key that was never stored", async () => {
    const { storage } = build();
    expect(await storage.getItem(STORAGE_KEY)).toBeNull();
  });

  it("keeps only the newest value after a second write", async () => {
    const { storage, secure } = build();
    await storage.setItem(STORAGE_KEY, session("first"));
    await storage.setItem(STORAGE_KEY, session("second"));
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("second"));
    // The first generation's chunks are cleaned up, so old tokens do not linger.
    const chunks = (secure?.keys() ?? []).filter((k) => /^ak\.auth\.v1\.sb-abcdefgh-auth-token\.\d+\.\d+$/.test(k));
    const generations = new Set(chunks.map((k) => k.split(".").at(-2)));
    expect(generations.size).toBe(1);
  });

  it("splits a real session into keystore-sized chunks and rebuilds it exactly", async () => {
    const { storage, secure } = build();
    const value = session("आनंद कुमार शर्मा");
    expect(bytes(value)).toBeGreaterThan(ANDROID_LIMIT);
    await storage.setItem(STORAGE_KEY, value);
    expect(await storage.getItem(STORAGE_KEY)).toBe(value);
    for (const stored of secure?.map.values() ?? []) expect(bytes(stored)).toBeLessThanOrEqual(ANDROID_LIMIT);
    expect(secure?.keys().length).toBeGreaterThan(2);
  });

  it("never cuts a multi-byte character in half", async () => {
    const { storage, secure } = build();
    const value = "क".repeat(2000); // 3 bytes each, so chunks fall inside a character's run
    await storage.setItem(STORAGE_KEY, value);
    expect(await storage.getItem(STORAGE_KEY)).toBe(value);
    for (const stored of secure?.map.values() ?? []) expect(stored).not.toContain("\uFFFD");
    expect(DEFAULT_CHUNK_BYTES).toBeLessThanOrEqual(ANDROID_LIMIT);
  });

  it("removes the manifest and every chunk on sign-out", async () => {
    const { storage, secure } = build();
    await storage.setItem(STORAGE_KEY, session());
    await storage.removeItem(STORAGE_KEY);
    expect(await storage.getItem(STORAGE_KEY)).toBeNull();
    expect(secure?.keys().filter((k) => k.startsWith("ak.auth.v1.sb-"))).toEqual([]);
  });

  it("treats a corrupt manifest as no session instead of throwing", async () => {
    const { storage, secure } = build();
    await storage.setItem(STORAGE_KEY, session());
    secure?.map.set("ak.auth.v1.sb-abcdefgh-auth-token", "{not json");
    expect(await storage.getItem(STORAGE_KEY)).toBeNull();
    await storage.setItem(STORAGE_KEY, session("recovered"));
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("recovered"));
  });

  it("returns null when the manifest points at chunks that are gone", async () => {
    const { storage, secure } = build();
    await storage.setItem(STORAGE_KEY, session());
    for (const key of secure?.keys() ?? []) if (!/^ak\.auth\.v1\.sb-abcdefgh-auth-token$/.test(key)) secure?.map.delete(key);
    expect(await storage.getItem(STORAGE_KEY)).toBeNull();
  });

  it("lets the last of two overlapping writes win", async () => {
    const { storage } = build();
    await Promise.all([storage.setItem(STORAGE_KEY, session("one")), storage.setItem(STORAGE_KEY, session("two"))]);
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("two"));
  });
});

describe("moving an existing session out of the plain store", () => {
  it("moves the session and the PKCE verifier, then deletes the old copies", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session(), [VERIFIER_KEY]: "verifier-123", "aaptakosha:locale": "hi" });
    const { storage, secure } = build({ plain });
    const report = await storage.migrate();
    expect(report.status).toBe("moved");
    expect(report.moved.sort()).toEqual([VERIFIER_KEY, STORAGE_KEY].sort());
    expect(plain.map.has(STORAGE_KEY)).toBe(false);
    expect(plain.map.has(VERIFIER_KEY)).toBe(false);
    expect(plain.map.get("aaptakosha:locale")).toBe("hi");
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    expect(await storage.getItem(VERIFIER_KEY)).toBe("verifier-123");
    expect(secure?.map.get("ak.auth.v1.migrated")).toBe("1");
  });

  it("is a no-op on the second launch", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const secure = new MemorySecure();
    await build({ plain, secure }).storage.migrate();
    const writes = secure.writes;
    const second = build({ plain, secure }).storage;
    expect((await second.migrate()).status).toBe("already-done");
    expect(secure.writes).toBe(writes);
  });

  it("records that there was nothing to move", async () => {
    const { storage, secure } = build();
    const report = await storage.migrate();
    expect(report.status).toBe("nothing-to-move");
    expect(secure?.map.get("ak.auth.v1.migrated")).toBe("1");
  });

  it("keeps the learner signed in when the app is killed mid-move", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const secure = new MemorySecure();
    secure.interruptAfter = 0; // the very first keystore write fails
    const { storage } = build({ plain, secure });
    const report = await storage.migrate();
    expect(report.status).toBe("nothing-to-move");
    expect(report.kept).toEqual([STORAGE_KEY]);
    expect(plain.map.get(STORAGE_KEY)).toBe(session());
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    expect(secure.map.has("ak.auth.v1.migrated")).toBe(false);
  });

  it("finishes the move on the next launch after an interruption", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const secure = new MemorySecure();
    secure.interruptAfter = 0;
    await build({ plain, secure }).storage.migrate();
    secure.interruptAfter = null;
    const storage = build({ plain, secure }).storage;
    expect((await storage.migrate()).status).toBe("moved");
    expect(plain.map.has(STORAGE_KEY)).toBe(false);
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
  });

  it("keeps the old copy when the keystore stores something different", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const secure = new MemorySecure();
    secure.corruptWrites = true;
    const { storage } = build({ plain, secure });
    const report = await storage.migrate();
    expect(report.kept).toEqual([STORAGE_KEY]);
    expect(plain.map.get(STORAGE_KEY)).toBe(session());
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
  });

  it("migrates the known key even when the plain store cannot list its keys", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const listing = {
      getItem: (key: string) => plain.getItem(key),
      setItem: (key: string, value: string) => plain.setItem(key, value),
      removeItem: (key: string) => plain.removeItem(key),
    };
    const { storage } = build({ plain: listing });
    expect((await storage.migrate()).status).toBe("moved");
  });

  it("has the session in the keystore by the time the first read returns", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const { storage } = build({ plain });
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    await storage.ready;
    expect(plain.map.has(STORAGE_KEY)).toBe(false);
  });
});

describe("when the keystore cannot be used", () => {
  it("works entirely from the plain store on web", async () => {
    const plain = new MemoryPlain();
    const storage = createAuthStorage({ plain, secure: null, storageKey: STORAGE_KEY });
    await storage.setItem(STORAGE_KEY, session());
    expect(plain.map.get(STORAGE_KEY)).toBe(session());
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    await storage.removeItem(STORAGE_KEY);
    expect(await storage.getItem(STORAGE_KEY)).toBeNull();
    expect((await storage.ready).status).toBe("no-keystore");
  });

  it("keeps reading and writing the plain store when the keystore is missing", async () => {
    const plain = new MemoryPlain({ [STORAGE_KEY]: session() });
    const secure = new MemorySecure();
    secure.unavailable = true;
    const { storage } = build({ plain, secure });
    expect(await storage.getItem(STORAGE_KEY)).toBe(session());
    await storage.setItem(STORAGE_KEY, session("newer"));
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("newer"));
    expect(plain.map.get(STORAGE_KEY)).toBe(session("newer"));
  });

  it("falls back to the plain store when the keystore fails later", async () => {
    const { storage, plain, secure } = build();
    await storage.setItem(STORAGE_KEY, session("first"));
    if (secure) secure.unavailable = true;
    await storage.setItem(STORAGE_KEY, session("second"));
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("second"));
    expect(plain.map.get(STORAGE_KEY)).toBe(session("second"));
    // The stale keystore copy must not win over the fallback.
    if (secure) secure.unavailable = false;
    expect(await storage.getItem(STORAGE_KEY)).toBe(session("second"));
  });
});
