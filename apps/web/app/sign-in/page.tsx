import type { Metadata } from "next";
import { T } from "@/components/providers";
import { SignInForm } from "@/components/sign-in-form";

export const metadata: Metadata = { title: "Sign in", description: "Sign in to AaptaKosha to sync bookmarks, notes, flashcard reviews and progress across web and Android.", robots: { index: false }, alternates: { canonical: "/sign-in" } };

export default function SignInPage() {
  return (
    <div className="stack narrow">
      <h1><T k="sign_in" /></h1>
      <SignInForm />
    </div>
  );
}
