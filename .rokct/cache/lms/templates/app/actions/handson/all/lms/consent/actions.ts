/*
 * Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published
 * by the Free Software Foundation, version 3.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <https://www.gnu.org/licenses/>.
 */
"use server";

import { z } from "zod";
import { getPlatformSession } from "@/app/services/base/session";
import { ConsentService } from "@/app/services/all/lms/consent";
import {
  acceptWords,
  learnerState,
  sameEmail,
  sixDigits,
  type LearnerState,
} from "@/app/services/all/lms/consent-rules";
import type {
  AcceptInput,
  ActionResult,
  LinkedLearner,
  Relationship,
} from "./types";

function fail(error: string): { success: false; error: string } {
  return { success: false, error };
}

/** Whether the signed-in person may open lessons, or what has to happen first. */
export async function fetchLearnerState(): Promise<LearnerState> {
  const user = (await getPlatformSession())?.user;
  if (!user) return "unknown";
  const role = user.roles?.[0];
  if (role && role !== "user") return learnerState(role, null);
  return learnerState(role, await ConsentService.partner());
}

/** Whether lessons were open until a parent took their yes back: the page then says why they closed. */
export async function parentLeft(): Promise<boolean> {
  if (!(await getPlatformSession())?.user) return false;
  return (await ConsentService.partner())?.parent_left === true;
}

const AskSchema = z.object({
  email: z.string().trim().email("Please enter your parent's or guardian's email address."),
  relationship: z.enum(["parent", "guardian"]),
});

/** The pupil asks. Answers only that the email went out, never the numbers in it. */
export async function askParentAction(email: string, relationship: Relationship): Promise<ActionResult<{ email: string }>> {
  const valid = AskSchema.safeParse({ email, relationship });
  if (!valid.success) return fail(valid.error.issues[0]?.message ?? "Please check the email address.");
  const user = (await getPlatformSession())?.user;
  if (!user) return fail("Please log in again.");
  if (sameEmail(valid.data.email, String(user.email ?? ""))) {
    return fail("That is your own email address. It has to be your parent's or guardian's.");
  }
  if (!(await ConsentService.ask(valid.data.email, valid.data.relationship))) {
    return fail("We couldn't send the email. Check the address and try again.");
  }
  return { success: true, data: { email: valid.data.email } };
}

export async function saveBirthDateAction(birthDate: string): Promise<ActionResult<null>> {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(birthDate)) return fail("Please give your date of birth.");
  if (!(await getPlatformSession())?.user) return fail("Please log in again.");
  if (!(await ConsentService.birthDate(birthDate))) return fail("We couldn't save that date. Check it and try again.");
  return { success: true, data: null };
}

const AcceptSchema = z.object({
  first_name: z.string().trim().min(1, "Please enter your first name.").max(140),
  last_name: z.string().trim().min(1, "Please enter your surname.").max(140),
  email: z.string().trim().email("Please enter a valid email address."),
  password: z.string().min(8, "Use at least 8 characters for your password."),
});

/** The parent says yes. No role gate: they have no account yet, or prove it with its password. */
export async function acceptForChildAction(
  input: AcceptInput,
  agreed: boolean,
): Promise<ActionResult<{ child: string }>> {
  const code = sixDigits(input.code);
  if (!code) return fail("Type the six numbers from the email.");
  const valid = AcceptSchema.safeParse(input);
  if (!valid.success) return fail(valid.error.issues[0]?.message ?? "Please check the form.");
  if (agreed !== true) return fail("Please tick the box if you are their parent or guardian and agree.");
  const answer = await ConsentService.accept({ ...valid.data, code });
  if (!answer.ok) return fail(acceptWords(answer.error));
  return { success: true, data: { child: String(answer.data?.student_first_name ?? "").trim() } };
}

export async function fetchLinkedLearners(): Promise<LinkedLearner[]> {
  if (!(await getPlatformSession())?.user) return [];
  return ConsentService.learners();
}

/** The parent takes the permission back; the server checks that the pupil is theirs. */
export async function takeBackAction(student: string): Promise<ActionResult<null>> {
  if (!(await getPlatformSession())?.user) return fail("Please log in again.");
  if (!(await ConsentService.takeBack(student))) return fail("That didn't work. Please try again.");
  return { success: true, data: null };
}
