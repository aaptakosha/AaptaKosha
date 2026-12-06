"use client";
import { useEffect } from "react";
import Link from "next/link";
import { reportError } from "@/lib/report-error";

export default function ErrorPage({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => reportError(error, { fatal: true }), [error]);
  return (
    <section className="stack">
      <h1>कुछ गड़बड़ हुई · Something went wrong</h1>
      <p className="muted">यह त्रुटि हमें अपने-आप भेज दी गई है। · This error has been reported automatically.</p>
      <p>
        <button type="button" className="btn" onClick={reset}>फिर प्रयास करें · Try again</button>{" "}
        <Link href="/">मुख पृष्ठ · Home</Link>
      </p>
    </section>
  );
}
