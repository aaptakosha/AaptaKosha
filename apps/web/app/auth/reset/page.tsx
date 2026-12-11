import type { Metadata } from "next";
import { T } from "@/components/providers";
import { ResetPasswordForm } from "@/components/reset-password-form";

export const metadata: Metadata = { title: "Reset password", description: "Set a new password for your AaptaKosha account.", robots: { index: false }, alternates: { canonical: "/auth/reset" } };

export default function ResetPasswordPage() {
  return (
    <div className="stack narrow">
      <h1><T k="reset_title" /></h1>
      <ResetPasswordForm />
    </div>
  );
}
