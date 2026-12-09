import { ContentRepository, type Registry, type RegistryEntry } from "@aaptakosha/core";
import registryJson from "../data/registry.json";
import { LOADERS } from "./generated/loaders";

export const registry = registryJson as unknown as Registry;

export function loadEntry(entry: RegistryEntry): Promise<unknown> {
  const load = LOADERS[entry.content_id];
  if (!load) return Promise.reject(new Error(`No loader for ${entry.content_id}; run pnpm content:generate`));
  return load();
}

/** Shared repository instance. All content is bundled, so it works fully offline. */
export const content = new ContentRepository(registry, loadEntry);

export { LOADERS };
export { samhitaStructures, chapterLinks } from "./structure";
