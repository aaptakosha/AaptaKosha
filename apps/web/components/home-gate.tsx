"use client";
import { useEffect, type ReactNode } from "react";
import { useUserData } from "./providers";

/**
 * "/" shows the public landing page to visitors and the "Today" view to signed-in learners.
 * The session is only known in the browser, so the static HTML is the landing page. When the
 * device holds a saved session, layout.tsx's boot script marks <html class="auth-hint"> and CSS
 * keeps the landing invisible until auth resolves, so signed-in learners don't see it flash.
 */
export function HomeGate({ landing, today }: { landing: ReactNode; today: ReactNode }) {
  const { session, authReady } = useUserData();
  useEffect(() => {
    if (authReady) document.documentElement.classList.remove("auth-hint");
  }, [authReady]);
  return <>{session ? today : landing}</>;
}
