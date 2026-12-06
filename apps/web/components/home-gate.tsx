"use client";
import type { ReactNode } from "react";
import { useUserData } from "./providers";

/** "/" shows the public landing page to visitors and the "Today" view to signed-in learners. */
export function HomeGate({ landing, today }: { landing: ReactNode; today: ReactNode }) {
  const { session } = useUserData();
  return <>{session ? today : landing}</>;
}
