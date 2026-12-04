import type { Metadata } from "next";
import { AdminInbox } from "@/components/admin-inbox";

export const metadata: Metadata = { title: "Admin", robots: { index: false, follow: false } };

export default function AdminPage() {
  return <AdminInbox />;
}
