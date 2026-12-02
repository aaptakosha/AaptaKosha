import { useEffect, useState } from "react";
import type { ContentByKind, ContentKind } from "@aaptakosha/core";
import { content } from "@aaptakosha/content";

/** Load a bundled content file (all content ships inside the app, so this works offline). */
export function useContent<K extends ContentKind>(id: string | undefined, kind?: K) {
  const [doc, setDoc] = useState<ContentByKind[K] | null>(null);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    let alive = true;
    setDoc(null);
    setError(null);
    if (!id) return;
    content
      .get(id, kind)
      .then((d) => alive && setDoc(d))
      .catch((e: unknown) => alive && setError(String(e)));
    return () => {
      alive = false;
    };
  }, [id, kind]);
  return { doc, error };
}

export function useAsync<T>(fn: () => Promise<T>, deps: unknown[]): T | null {
  const [v, setV] = useState<T | null>(null);
  useEffect(() => {
    let alive = true;
    fn().then((x) => alive && setV(x));
    return () => {
      alive = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  return v;
}
