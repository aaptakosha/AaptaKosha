/** First name to greet the signed-in learner with (profile display name → Google name → email); undefined when signed out. */
import { useEffect, useState } from "react";
import { greetingName } from "@aaptakosha/core";
import { useApp } from "./providers";
import { supabase } from "./supabase";

export function useGreetingName(): string | undefined {
  const { session } = useApp();
  const user = session?.user;
  const [profileName, setProfileName] = useState<string | null>(null);
  useEffect(() => {
    setProfileName(null);
    if (!user || !supabase) return;
    let alive = true;
    void supabase
      .from("profiles")
      .select("display_name")
      .eq("id", user.id)
      .maybeSingle()
      .then(({ data }) => {
        if (alive) setProfileName((data as { display_name?: string | null } | null)?.display_name ?? null);
      }, () => undefined);
    return () => {
      alive = false;
    };
  }, [user?.id]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!user) return undefined;
  return greetingName({ profileName, metadata: user.user_metadata, email: user.email });
}
