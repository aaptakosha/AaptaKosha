/**
 * Where the signed-in session lives on the device.
 *
 * Until now supabase-js kept it in AsyncStorage, which is plain text on disk.
 * On a phone it now belongs in the platform keystore (expo-secure-store), and
 * this module owns the move:
 *
 * - Existing sessions are moved once, on the first launch after the update:
 *   read the old value, write it to the keystore, read it back to be sure,
 *   then delete the old copy. If the app is killed part-way the old copy is
 *   still there, so the learner stays signed in and the move is retried.
 * - Android refuses a keystore value over 2048 bytes and a session JSON is
 *   bigger than that, so a value is split into chunks with a small manifest
 *   written last. A half-written session therefore never replaces a good one.
 * - Web has no keystore: the same code uses the plain store there.
 * - If the keystore is missing or fails, reads and writes fall back to the
 *   plain store rather than losing the session.
 *
 * The keys are the ones supabase-js itself used, so the library needs no
 * change: it is handed this object as its `storage`.
 */

/** Async key/value store: AsyncStorage, localStorage behind a promise, a test double. */
export type PlainStore = {
  getItem(key: string): string | null | Promise<string | null>;
  setItem(key: string, value: string): void | Promise<void>;
  removeItem(key: string): void | Promise<void>;
  /** Needed to find sessions left by older builds. Without it, only the known keys are tried. */
  getAllKeys?(): readonly string[] | Promise<readonly string[]>;
};

/** The keystore, shaped like expo-secure-store's async API. */
export type SecureStoreLike = {
  getItem(key: string): Promise<string | null>;
  setItem(key: string, value: string): Promise<void>;
  removeItem(key: string): Promise<void>;
};

export type AuthStorageOptions = {
  /** Keystore backend. Null or omitted where there is none, as on web. */
  secure?: SecureStoreLike | null;
  /** Plain backend, which holds the session on installs from before this change. */
  plain: PlainStore;
  /** supabase-js storage key for this project, e.g. `sb-abcdefgh-auth-token`. */
  storageKey: string;
  /** Bytes per keystore value. Android refuses anything over 2048. */
  chunkBytes?: number;
};

export type MigrationReport = {
  status: "moved" | "nothing-to-move" | "already-done" | "no-keystore";
  /** Keys whose value now lives in the keystore and was removed from the plain store. */
  moved: string[];
  /** Keys still only in the plain store, because the keystore would not take them. */
  kept: string[];
};

export type AuthStorage = {
  getItem(key: string): Promise<string | null>;
  setItem(key: string, value: string): Promise<void>;
  removeItem(key: string): Promise<void>;
  /** Run the one-time move from the plain store. Safe to call repeatedly. */
  migrate(): Promise<MigrationReport>;
  /** Resolves once the move has been attempted; reads and writes wait for it. */
  readonly ready: Promise<MigrationReport>;
};

const SECURE_PREFIX = "ak.auth.v1.";
const MIGRATED_KEY = "ak.auth.v1.migrated";
const MANIFEST_VERSION = 1;
/** Android's hard limit is 2048 bytes per value; stay well inside it. */
export const DEFAULT_CHUNK_BYTES = 1024;

/**
 * supabase-js derives its storage key from the project URL: the first label of
 * the host, so `https://abcdefgh.supabase.co` becomes `sb-abcdefgh-auth-token`.
 * Passing the same string to the client and to the migration keeps them in step.
 */
export function authStorageKey(supabaseUrl: string): string {
  const host = supabaseUrl.replace(/^[a-z]+:\/\//i, "").split("/")[0] ?? "";
  const ref = host.split(".")[0] ?? "";
  return `sb-${ref}-auth-token`;
}

/** Keys supabase-js writes: the session, and the PKCE verifier for a sign-in in progress. */
export function isSessionKey(key: string): boolean {
  return /^sb-.+-auth-token(-code-verifier)?$/.test(key);
}

function utf8Length(text: string): number {
  let bytes = 0;
  for (const ch of text) {
    const cp = ch.codePointAt(0) ?? 0;
    bytes += cp < 0x80 ? 1 : cp < 0x800 ? 2 : cp < 0x10000 ? 3 : 4;
  }
  return bytes;
}

/** Split without cutting a character in half, so a chunk is always valid UTF-8 on its own. */
function chunkValue(value: string, maxBytes: number): string[] {
  const chunks: string[] = [];
  let current = "";
  let bytes = 0;
  for (const ch of value) {
    const size = utf8Length(ch);
    if (bytes + size > maxBytes && current.length > 0) {
      chunks.push(current);
      current = "";
      bytes = 0;
    }
    current += ch;
    bytes += size;
  }
  if (current.length > 0 || chunks.length === 0) chunks.push(current);
  return chunks;
}

/** Keystore keys may only use letters, digits, dot, dash and underscore. */
function secureKey(storageKey: string): string {
  return `${SECURE_PREFIX}${storageKey.replace(/[^A-Za-z0-9._-]/g, "_")}`;
}

function chunkKey(base: string, generation: number, index: number): string {
  return `${base}.${generation}.${index}`;
}

/**
 * Set in the plain store when a keystore write failed. While it is set the plain
 * copy is the real session, so a leftover keystore value cannot win.
 */
function fallbackKey(storageKey: string): string {
  return `${SECURE_PREFIX}plain.${storageKey}`;
}

/** Read a manifest, treating a keystore that throws as "no session". */
async function readManifestQuietly(store: SecureStoreLike | null, base: string): Promise<Manifest | null> {
  if (!store) return null;
  try {
    return parseManifest(await store.getItem(base));
  } catch {
    return null;
  }
}

/** Best-effort write/remove: the plain store may be synchronous (localStorage) and may throw. */
async function quietly(task: () => void | Promise<void>): Promise<void> {
  try {
    await task();
  } catch {
    // Nothing to do: the caller treats both stores as best effort.
  }
}

type Manifest = { v: number; g: number; c: number };

function parseManifest(raw: string | null): Manifest | null {
  if (raw == null) return null;
  try {
    const parsed = JSON.parse(raw) as Partial<Manifest> | null;
    if (!parsed || typeof parsed !== "object") return null;
    const { v, g, c } = parsed;
    if (v !== MANIFEST_VERSION) return null;
    if (typeof g !== "number" || !Number.isInteger(g) || g < 1) return null;
    if (typeof c !== "number" || !Number.isInteger(c) || c < 1 || c > 10_000) return null;
    return { v, g, c };
  } catch {
    return null;
  }
}

export function createAuthStorage(options: AuthStorageOptions): AuthStorage {
  const { plain, storageKey } = options;
  const secure = options.secure ?? null;
  const chunkBytes = options.chunkBytes && options.chunkBytes > 0 ? options.chunkBytes : DEFAULT_CHUNK_BYTES;

  /** Writes for one key run in order, so two overlapping saves cannot interleave generations. */
  const queues = new Map<string, Promise<unknown>>();
  function serialise<T>(key: string, task: () => Promise<T>): Promise<T> {
    const previous = queues.get(key) ?? Promise.resolve();
    const next = previous.then(task, task);
    queues.set(
      key,
      next.catch(() => undefined),
    );
    return next;
  }

  async function readSecure(key: string): Promise<string | null> {
    if (!secure) return null;
    const base = secureKey(key);
    const manifest = await readManifestQuietly(secure, base);
    if (!manifest) return null;
    const parts: string[] = [];
    for (let i = 0; i < manifest.c; i += 1) {
      let part: string | null;
      try {
        part = await secure.getItem(chunkKey(base, manifest.g, i));
      } catch {
        return null;
      }
      if (part == null) return null;
      parts.push(part);
    }
    return parts.join("");
  }

  async function readPlain(key: string): Promise<string | null> {
    try {
      return await plain.getItem(key);
    } catch {
      return null;
    }
  }

  async function writeSecure(key: string, value: string): Promise<void> {
    if (!secure) throw new Error("no keystore");
    const base = secureKey(key);
    const previous = await readManifestQuietly(secure, base);
    const generation = (previous?.g ?? 0) + 1;
    const chunks = chunkValue(value, chunkBytes);
    for (let i = 0; i < chunks.length; i += 1) {
      await secure.setItem(chunkKey(base, generation, i), chunks[i] as string);
    }
    // The manifest goes last: until it points at the new generation, readers keep the old value.
    await secure.setItem(base, JSON.stringify({ v: MANIFEST_VERSION, g: generation, c: chunks.length }));
    if (previous) {
      for (let i = 0; i < previous.c; i += 1) {
        await secure.removeItem(chunkKey(base, previous.g, i)).catch(() => undefined);
      }
    }
  }

  async function removeSecure(key: string): Promise<void> {
    if (!secure) return;
    const base = secureKey(key);
    const manifest = await readManifestQuietly(secure, base);
    // Drop the manifest first so a half-finished delete never looks like a session.
    await secure.removeItem(base);
    if (manifest) {
      for (let i = 0; i < manifest.c; i += 1) {
        await secure.removeItem(chunkKey(base, manifest.g, i)).catch(() => undefined);
      }
    }
  }

  async function legacyKeys(): Promise<string[]> {
    const known = [storageKey, `${storageKey}-code-verifier`];
    let listed: readonly string[] = [];
    try {
      listed = plain.getAllKeys ? await plain.getAllKeys() : [];
    } catch {
      // A store that cannot list its keys still gets the two known ones tried.
    }
    const found = new Set<string>(known);
    for (const key of listed) if (isSessionKey(key)) found.add(key);
    return [...found];
  }

  async function runMigration(): Promise<MigrationReport> {
    if (!secure) return { status: "no-keystore", moved: [], kept: [] };
    let done: string | null;
    try {
      done = await secure.getItem(MIGRATED_KEY);
    } catch {
      // A keystore that cannot even be read is a keystore that cannot be trusted.
      return { status: "no-keystore", moved: [], kept: [] };
    }
    if (done === "1") return { status: "already-done", moved: [], kept: [] };

    const moved: string[] = [];
    const kept: string[] = [];
    for (const key of await legacyKeys()) {
      const value = await readPlain(key);
      if (value == null) continue;
      try {
        await serialise(key, async () => {
          await writeSecure(key, value);
          const written = await readSecure(key);
          if (written !== value) throw new Error("read-back mismatch");
        });
      } catch {
        kept.push(key);
        continue;
      }
      try {
        await plain.removeItem(key);
        await quietly(() => plain.removeItem(fallbackKey(key)));
        moved.push(key);
      } catch {
        // The keystore has it; the plain copy just stays until the next launch.
        kept.push(key);
      }
    }
    if (kept.length === 0) {
      try {
        await secure.setItem(MIGRATED_KEY, "1");
      } catch {
        // Not fatal: the move is idempotent and simply runs again next launch.
      }
    }
    return { status: moved.length > 0 ? "moved" : "nothing-to-move", moved, kept };
  }

  // Never let a failed move take the app down with it: reads fall back to the plain store.
  const ready = runMigration().catch((): MigrationReport => ({ status: "no-keystore", moved: [], kept: [] }));

  return {
    ready,
    migrate: () => ready,
    async getItem(key) {
      await ready;
      const marker = fallbackKey(key);
      if ((await readPlain(marker)) === "1") {
        const plainValue = await readPlain(key);
        if (plainValue != null) return plainValue;
        await quietly(() => plain.removeItem(marker));
      }
      const fromKeystore = await readSecure(key);
      if (fromKeystore != null) return fromKeystore;
      // Nothing in the keystore: an older build may still be holding the session.
      return readPlain(key);
    },
    async setItem(key, value) {
      await ready;
      return serialise(key, async () => {
        const marker = fallbackKey(key);
        try {
          await writeSecure(key, value);
        } catch {
          // Keystore refused (no keystore, locked, or wiped by a restore): keep the
          // session in the plain store rather than signing the learner out, and
          // remember that the plain copy is the live one.
          await removeSecure(key).catch(() => undefined);
          await plain.setItem(key, value);
          await quietly(() => plain.setItem(marker, "1"));
          return;
        }
        // The keystore is healthy again: drop any fallback copy and marker.
        await quietly(() => plain.removeItem(key));
        await quietly(() => plain.removeItem(marker));
      });
    },
    async removeItem(key) {
      await ready;
      return serialise(key, async () => {
        await removeSecure(key).catch(() => undefined);
        await plain.removeItem(key);
        await quietly(() => plain.removeItem(fallbackKey(key)));
      });
    },
  };
}
