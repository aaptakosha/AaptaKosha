import type { Metadata } from "next";
import { T } from "@/components/providers";
import { ResetPasswordForm } from "@/components/reset-password-form";

export const metadata: Metadata = { title: "Reset password", robots: { index: false } };

export default function ResetPasswordPage() {
  return (
    <div className="stack narrow">
      <h1><T k="reset_title" /></h1>
      <ResetPasswordForm />
    </div>
  );
}
