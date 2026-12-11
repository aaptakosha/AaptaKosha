import type { Metadata } from "next";
import { AdminInbox } from "@/components/admin-inbox";

export const metadata: Metadata = { title: "Admin", description: "AaptaKosha admin inbox: feedback and error reports.", robots: { index: false, follow: false }, alternates: { canonical: "/admin" } };

export default function AdminPage() {
  return <AdminInbox />;
}
