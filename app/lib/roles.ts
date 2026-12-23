"use server";

/**
 * Host-owned role gates. Named in lms_sdk's manifest `requires`
 * (`verifyLmsRole`, which every handson lms server action checks first).
 *
 * Mirrors RokctAI/rokctai_frontend's `app/lib/roles.ts` with two changes
 * forced by what this shell composes:
 *
 *   1. The session comes from the host session seam `@/app/lib/session`
 *      (neutral on the bare shell; auth_sdk overwrites it at compose time)
 *      instead of auth_sdk's `@/app/(auth)/auth`, which the bare shell does
 *      not have. On the bare shell every gate therefore answers false.
 *   2. Only the LMS gate is carried: rokctapp's HR / CRM / supply-chain /
 *      finance / lending / employee-separation gates have no consumer here.
 *
 * The gate asks one thing: is somebody signed in. Who may read or change
 * what is the server's answer, on every call, with the person's own
 * credentials. It used to read the person's `Has Role` rows first; the server
 * lets only its administrators read those, so every pupil and parent was
 * taken for a stranger and found each lessons page empty.
 */
import { getCurrentSession } from "@/app/lib/session";

async function sessionEmail(): Promise<string | null> {
  const session = (await getCurrentSession()) as {
    user?: { email?: string | null } | null;
  } | null;
  return session?.user?.email ?? null;
}

/** True when somebody is signed in; the server decides what they may do. */
export async function verifyLmsRole(): Promise<boolean> {
  return (await sessionEmail()) !== null;
}
