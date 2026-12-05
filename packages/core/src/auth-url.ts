/** Parameters of an auth redirect URL (query string and hash fragment), e.g. aaptakosha://auth/callback?code=… */
export function parseCallbackUrl(url: string): Record<string, string> {
  const out: Record<string, string> = {};
  const q = url.indexOf("?");
  const h = url.indexOf("#");
  const parts: string[] = [];
  if (q >= 0 && (h < 0 || q < h)) parts.push(url.slice(q + 1, h > q ? h : undefined));
  if (h >= 0) parts.push(url.slice(h + 1));
  for (const part of parts) {
    for (const pair of part.split("&")) {
      if (!pair) continue;
      const eq = pair.indexOf("=");
      const k = decode(eq < 0 ? pair : pair.slice(0, eq));
      if (k) out[k] = eq < 0 ? "" : decode(pair.slice(eq + 1));
    }
  }
  return out;
}

function decode(s: string): string {
  try {
    return decodeURIComponent(s.replace(/\+/g, " "));
  } catch {
    return s;
  }
}
