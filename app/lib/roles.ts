"use server";

/**
 * Host-owned role gate. Named in lms_sdk's manifest `requires`
 * (`verifyLmsRole`, which every handson lms server action checks first).
 *
 * It answers one question: is somebody signed in? The session comes from the
 * host session seam `@/app/lib/session` (neutral on the bare shell, where the
 * answer is therefore always no; auth_sdk overwrites it at compose time).
 *
 * Who may see or change what is the server's to decide, on every call the
 * lessons pages make, and who may open lessons yet is lms_sdk's own layout
 * (app/handson/all/lms/layout.tsx). This gate used to look the person's roles
 * up with `frappe.client.get_list`, a call the server does not offer, so it
 * said no to everybody and the lessons pages stayed empty for all.
 */
import { getCurrentSession } from "@/app/lib/session";

export async function verifyLmsRole(): Promise<boolean> {
  const session = (await getCurrentSession()) as {
    user?: { email?: string | null } | null;
  } | null;
  return Boolean(session?.user?.email);
}
