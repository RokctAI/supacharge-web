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

// Who may open lessons on the website (queue items 663 and 678). Pure: no
// imports, so the node tests run it as is.
//
// The server decides, never this site: api.lms.partner_my_status answers
// "learning" (lms/pulsar/lib/consent.py), the same rule that opens or refuses
// the lesson itself. A parent who takes the permission back ends the link,
// and the lessons close again.

export interface PartnerStatus {
  has_partner?: boolean;
  learning?: string;
  /** The parent or guardian who had said yes unlinked the pupil since. */
  parent_left?: boolean;
  /** The owner or staff of the school; the sign-in calls an owner a plain "user". */
  runs_school?: boolean;
}

export type LearnerState =
  /** Lessons open. */
  | "open"
  /** A parent's own account: their children are their home, not lessons. */
  | "parent"
  /** Under 18, and no parent or guardian has said yes. */
  | "needs_parent"
  /** The account has no date of birth (an older app account): ask it first. */
  | "needs_birth_date"
  /** The server did not answer, so nothing opens on a guess. */
  | "unknown";

const ANSWERS: readonly LearnerState[] = ["open", "needs_parent", "needs_birth_date"];

/** `role` is the one role the sign-in answered (core primary_role_for): "user" for a pupil, "partner" for a parent. */
export function learnerState(role: string | null | undefined, partner: PartnerStatus | null | undefined): LearnerState {
  if (role === "partner") return "parent";
  // Staff and shop roles are not pupils.
  if (role && role !== "user") return "open";
  return ANSWERS.find((answer) => answer === partner?.learning) ?? "unknown";
}

/** What a parent reads when the server refuses their yes. The first match wins. */
const ACCEPT_WORDS: [RegExp, string][] = [
  [
    /wrong password/i,
    "You already have a parent account with this email. Type that account's password.",
  ],
  [
    /address this code was sent to/i,
    "Please use the email address that the six numbers were sent to.",
  ],
  [
    /invalid, expired, or already used/i,
    "These six numbers don't work. They work once, for 48 hours. Your child can send you a new email.",
  ],
  [
    /too many/i,
    "That was tried too often. Please wait ten minutes and try again.",
  ],
  [
    /already (has|linked)|already have/i,
    "A parent or guardian has already said yes for this account.",
  ],
  [
    /registered as a student|email already exists/i,
    "This email belongs to another account that isn't a parent's. Use a different email.",
  ],
  [/sign up is disabled/i, "Sign-up is not open yet."],
];

export function acceptWords(serverError: string | null | undefined): string {
  const said = serverError ?? "";
  for (const [match, words] of ACCEPT_WORDS) if (match.test(said)) return words;
  return "Something went wrong on our side. Please try again in a few minutes.";
}

/** The six digits of a code, however it was typed; null when it isn't six. */
export function sixDigits(typed: string): string | null {
  const digits = typed.replace(/[\s-]/g, "");
  return /^\d{6}$/.test(digits) ? digits : null;
}

/** Two spellings of one email address (capitals and spaces don't count). */
export function sameEmail(a: string | null | undefined, b: string | null | undefined): boolean {
  const clean = (v: string | null | undefined) => (v ?? "").trim().toLowerCase();
  return clean(a) !== "" && clean(a) === clean(b);
}
