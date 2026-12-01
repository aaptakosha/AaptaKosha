import Link from "next/link";

export default function NotFound() {
  return (
    <div className="card center">
      <h1>404</h1>
      <p>यह पृष्ठ उपलब्ध नहीं है · Page not found</p>
      <Link className="btn" href="/">AaptaKosha</Link>
    </div>
  );
}
