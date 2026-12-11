/**
 * On-device storage of the learner's data, scoped per account.
 *
 * - Signed out, data lives under the "guest" key.
 * - Each signed-in account has its own key, so two people sharing a phone
 *   or browser never see (or upload) each other's notes and progress.
 * - On first sign-in the guest data (e.g. the landing-page challenge) is
 *   folded into that account once, then the guest copy is removed.
 * - Signing out removes the account's local copy; the server keeps it.
 *
 * Works with localStorage (sync) and AsyncStorage (async) alike.
 */
import { emptyUserData, mergeUserData, parseUserData, type UserData } from "./userdata";

export const LEGACY_DATA_KEY = "aaptakosha:userdata:v1";
const PREFIX = "aaptakosha:userdata:v2:";
const SYNC_PREFIX = "aaptakosha:sync:v1:";

export type KeyValueStore = {
  getItem(key: string): string | null | Promise<string | null>;
  setItem(key: string, value: string): void | Promise<void>;
  removeItem(key: string): void | Promise<void>;
};

export function userDataKey(userId?: string | null): string {
  return `${PREFIX}${userId || "guest"}`;
}

export function syncCursorKey(userId: string): string {
  return `${SYNC_PREFIX}${userId}`;
}

export function hasRecords(d: UserData): boolean {
  return (
    Object.keys(d.bookmarks).length +
      Object.keys(d.notes).length +
      Object.keys(d.progress).length +
      Object.keys(d.cards).length +
      Object.keys(d.attempts).length +
      Object.keys(d.study_days).length +
      Object.keys(d.prefs ?? {}).length >
    0
  );
}

/** Move the pre-v2 single shared key into the guest slot (once). */
async function migrateLegacy(store: KeyValueStore): Promise<void> {
  const legacy = await store.getItem(LEGACY_DATA_KEY);
  if (legacy == null) return;
  const guest = parseUserData(await store.getItem(userDataKey(null)));
  const merged = mergeUserData(guest, parseUserData(legacy));
  await store.setItem(userDataKey(null), JSON.stringify(merged));
  await store.removeItem(LEGACY_DATA_KEY);
}

/**
 * Load the data that belongs to `userId` (or the guest). For an account,
 * any guest data on this device is adopted once and the guest slot cleared.
 */
export async function openLocalData(store: KeyValueStore, userId: string | null): Promise<UserData> {
  await migrateLegacy(store);
  const own = parseUserData(await store.getItem(userDataKey(userId)));
  if (!userId) return own;
  const guestRaw = await store.getItem(userDataKey(null));
  const guest = parseUserData(guestRaw);
  if (!hasRecords(guest)) {
    if (guestRaw != null) await store.removeItem(userDataKey(null));
    return own;
  }
  const merged = mergeUserData(own, guest);
  await store.setItem(userDataKey(userId), JSON.stringify(merged));
  await store.removeItem(userDataKey(null));
  return merged;
}

export async function saveLocalData(store: KeyValueStore, userId: string | null, data: UserData): Promise<void> {
  await store.setItem(userDataKey(userId), JSON.stringify(data));
}

/** Sign-out: remove this account's local copy and sync cursor, and start the device as an empty guest. */
export async function clearLocalData(store: KeyValueStore, userId: string | null): Promise<UserData> {
  await store.removeItem(userDataKey(userId));
  if (userId) await store.removeItem(syncCursorKey(userId));
  await store.removeItem(userDataKey(null));
  await store.removeItem(LEGACY_DATA_KEY);
  return emptyUserData();
}
