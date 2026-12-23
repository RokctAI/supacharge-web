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

import "server-only";

// What becomes of a Supacharge sign-up (queue item 663), the server half of
// components/custom/supacharge-auth/supacharge-register.ts:
//
//   a pupil  -> api.user.register_user with the date of birth. The server
//               emails a code, the register page asks for it, then signs in.
//   a parent -> api.lms.partner_signup, the app's own parent sign-up.
//
// Both agree to the terms the page links under its button, so the acceptance
// is kept with the account: register_user takes it along, and a parent's is
// written with one signed-in call right after. The server makes a pupil's own
// acceptance count only when they were 18 that day; under 18 it takes a
// parent's yes (app/services/all/lms/consent-rules.ts).

import { platformCall } from "@/app/services/base/platform-gateway";
import { gatewayAnswer } from "@/app/services/all/lms/gateway-answer";

import type { RegisterOutcome, RegisterProvisioner, RegisterSubmission } from "./register-provision";
import { registerRefusal, resolveRegisterBaseUrl } from "./register-provision-default";

const NO_ANSWER = "We couldn't reach Supacharge. Please try again in a few minutes.";

async function pupil(submission: RegisterSubmission, baseUrl: string): Promise<RegisterOutcome> {
  const birthDate = submission.values.birth_date ?? "";
  if (!/^\d{4}-\d{2}-\d{2}$/.test(birthDate)) {
    return { status: "invalid_data", error: "Please give your date of birth." };
  }
  const answer = await gatewayAnswer(
    "api.user.register_user",
    {
      email: submission.email,
      password: submission.password,
      first_name: submission.firstName,
      last_name: submission.lastName,
      birth_date: birthDate,
      terms_accepted: 1,
    },
    { baseUrl },
  );
  if (!answer.ok) return { status: "failed", error: NO_ANSWER };
  const refused = registerRefusal(answer.data);
  if (refused) return refused;
  return {
    status: "success",
    siteName: submission.tenantSite,
    signIn: { email: submission.email, password: submission.password, siteName: submission.tenantSite },
    verifyEmail: true,
    message: `We emailed six numbers to ${submission.email}.`,
  };
}

/** Keeps the acceptance the parent gave on the form. A failure is noted, never shown: the account is made. */
async function keepParentsTerms(submission: RegisterSubmission, baseUrl: string): Promise<void> {
  const signedIn = await gatewayAnswer("api.user.login", { usr: submission.email, pwd: submission.password }, { baseUrl });
  const key = signedIn.data?.data?.access_token;
  if (typeof key !== "string" || !key) return console.error("[lms] a parent's terms were not kept: no sign-in");
  const authorization = `token ${key}`;
  const kept = await platformCall("api.user.accept_terms", {}, { baseUrl, session: null, headers: { Authorization: authorization } });
  if (kept === null) console.error("[lms] a parent's terms were not kept");
  await platformCall("api.user.logout", {}, { baseUrl, session: null, headers: { Authorization: authorization } });
}

async function parent(submission: RegisterSubmission, baseUrl: string): Promise<RegisterOutcome> {
  const answer = await gatewayAnswer(
    "api.lms.partner_signup",
    {
      email: submission.email,
      password: submission.password,
      first_name: submission.firstName,
      last_name: submission.lastName,
    },
    { baseUrl },
  );
  if (!answer.ok) {
    if (/already exists/i.test(answer.error ?? "")) return { status: "user_exists" };
    if (/sign up is disabled/i.test(answer.error ?? "")) return { status: "failed", error: "Sign-up is not open yet." };
    return { status: "failed", error: NO_ANSWER };
  }
  await keepParentsTerms(submission, baseUrl);
  return {
    status: "success",
    siteName: submission.tenantSite,
    signIn: { email: submission.email, password: submission.password, siteName: submission.tenantSite },
  };
}

const supachargeProvisioner: RegisterProvisioner = {
  async provision(submission) {
    if (submission.password.length < 8) {
      return { status: "invalid_data", error: "Use at least 8 characters for your password." };
    }
    const target = await resolveRegisterBaseUrl(submission.tenantSite);
    if (!target.baseUrl) return { status: "failed", error: "Sign-up is not open yet." };
    return submission.values.who === "parent" ? parent(submission, target.baseUrl) : pupil(submission, target.baseUrl);
  },
};

export default supachargeProvisioner;
