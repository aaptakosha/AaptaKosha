import Link from "next/link";
import { T } from "@/components/providers";

/** 404 in the UI language (English by default, Hindi when the reader switched), with ways back in. */
export default function NotFound() {
  return (
    <div className="card center stack">
      <p className="eyebrow" aria-hidden="true">404</p>
      <h1><T k="not_found_title" /></h1>
      <p className="muted"><T k="not_found_body" /></p>
      <p>
        <Link className="btn" href="/"><T k="not_found_home" /></Link>{" "}
        <Link className="btn btn-ghost" href="/search"><T k="not_found_search" /></Link>{" "}
        <Link className="btn btn-ghost" href="/samhita"><T k="samhita_library" /></Link>
      </p>
    </div>
  );
}
