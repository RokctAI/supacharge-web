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

// Supacharge's own sign-up (queue item 663): what the register page asks
// after a name, email and password. auth_sdk owns the page and the flow
// (components/custom/auth/register-registry.ts); what happens to the answers
// is app/(auth)/supacharge-register-provision.ts.
//
// Two kinds of people sign up: a pupil, and a parent or guardian. Only the
// pupil is asked a date of birth, because the server decides by it who needs
// a parent's yes before lessons open.
//
// Client-safe: data only.

import type { RegisterConfig } from "@/components/custom/auth/register-registry";
import { OPENING_SOON } from "@/components/custom/landing/lms-opening-soon";

const SUPACHARGE_REGISTER: RegisterConfig = {
  // Nobody signs up until the doors open; /register goes to the log-in.
  enabled: !OPENING_SOON,
  copy: {
    title: "Create your account",
    subtitle: "For pupils, and for parents and guardians.",
    cta: "Create my account",
    signInPrompt: "Already have an account?",
    signInLabel: "Log in",
    terms: {
      text: "By creating an account you agree to the",
      label: "Terms and Privacy Policy",
      href: "/legal",
    },
  },
  fields: [
    {
      name: "who",
      label: "Who is this account for?",
      type: "cards",
      defaultValue: "pupil",
      fromQuery: "for",
      required: true,
      options: [
        { value: "pupil", label: "Me, a pupil", description: "I want to learn" },
        { value: "parent", label: "A parent or guardian", description: "I want to follow my child's week" },
      ],
      span: 2,
    },
    {
      name: "birth_date",
      label: "Your date of birth",
      type: "date",
      pastOnly: true,
      required: true,
      autoComplete: "bday",
      hint: "Under 18? A parent or guardian has to say yes before your lessons open. We ask you for their email next.",
      hiddenWhen: { field: "who", equals: "parent" },
      span: 2,
    },
  ],
};

export default SUPACHARGE_REGISTER;
