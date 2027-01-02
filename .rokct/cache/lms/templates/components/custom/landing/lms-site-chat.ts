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

// The chat on supacharge.school, registered with base_sdk (components/custom/landing/site-chat.ts, docs/site-chat.md there).
// Ray 2026-12-26: "Chat is needed for my businesses. Sticks, cortex, Polaris and supacharge", "Yes, build it".
//
// What the Stick knows is what the page says today: LMS_LANDING_CONFIG, which holds the "Opening soon" words until
// OPENING_SOON is set to false (lms-opening-soon.ts), so the chat changes with the page. Many visitors are pupils: `pupils`
// makes the form ask for a parent or guardian and keeps the pupil's own details out.

import { type SiteChatConfig, type SiteChatFacts, wordsOf } from "@/components/custom/landing/site-chat";
import { LMS_LANDING_CONFIG as PAGE } from "./lms-landing-config";
import LMS_SITE_METADATA from "./lms-site-metadata";
import { OPENING_SOON } from "./lms-opening-soon";

export function supachargeFacts(): SiteChatFacts {
  const { sessions, subjects, partners, faq, features } = PAGE;
  return {
    facts: [
      "Supacharge, supacharge.school.",
      LMS_SITE_METADATA.description,
      ...(OPENING_SOON ? ["It isn't open yet. Nobody can sign up or log in, there is no app to download, and nothing is for sale."] : []),
      "",
      "THE LESSONS",
      ...wordsOf(sessions),
      "",
      "SUBJECTS AND GRADES",
      ...wordsOf(subjects),
      ...(features ? ["", "WHAT ELSE IT DOES", ...wordsOf(features)] : []),
      "",
      "PARENTS AND GUARDIANS",
      ...wordsOf(partners),
      "",
      "QUESTIONS",
      ...(faq?.items ?? []).map((q) => `${q.question} ${q.answer}`),
    ].join("\n"),
    rules: [
      "The tutors are AI. Never say that a real teacher gives the lessons.",
      "Never promise marks, a pass or a place, and never give an opening date or a price that the website doesn't name.",
      ...(OPENING_SOON ? ["Supacharge isn't open yet: say so first to whoever wants to join, sign up, pay, log in or get the app. Nobody can do that now, a parent neither."] : []),
      "Joining, paying or agreeing for a child will be for a parent or guardian. Offer a person.",
      "A pupil who is worried, hurt or unsafe comes before any question about lessons.",
    ],
  };
}

const LMS_SITE_CHAT: SiteChatConfig = {
  site: "supacharge.school",
  business: "Supacharge",
  greeting: "Hi, I'm {name}, an AI. Ask me about lessons, subjects and grades.",
  note: "Don't type a pupil's name, number or school.",
  pupils: true,
  look: {
    button: "#FF6600",
    onButton: "#101010",
    panel: "#F9F9FB",
    ground: "#ECECEF",
    accent: "#FF6600",
    onAccent: "#101010",
    theirs: "#E4E4E9",
    ink: "#1B1B20",
    soft: "#5B5B62",
    line: "#CFCFD6",
    font: "var(--sc-font-inter, lmsSans), ui-sans-serif, system-ui, sans-serif",
  },
  darkLook: {
    button: "#FF6600",
    onButton: "#101010",
    panel: "#181818",
    ground: "#101010",
    accent: "#FF6600",
    onAccent: "#101010",
    theirs: "#282828",
    ink: "#FFFFFF",
    soft: "#A6A6A6",
    line: "#333333",
  },
  facts: supachargeFacts,
};

export default LMS_SITE_CHAT;
