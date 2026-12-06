"use client";
import { useEffect } from "react";
import { reportError } from "@/lib/report-error";

export default function GlobalError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => reportError(error, { fatal: true }), [error]);
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui, sans-serif", padding: 24 }}>
        <h1>कुछ गड़बड़ हुई · Something went wrong</h1>
        <p>This error has been reported automatically.</p>
        <button type="button" onClick={reset}>Try again</button>
      </body>
    </html>
  );
}
