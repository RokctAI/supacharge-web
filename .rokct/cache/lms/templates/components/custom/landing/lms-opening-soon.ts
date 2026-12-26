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

// Supacharge's front page until the doors open (agent queue item 662; Ray, 2026-12-23: "Yes" to the pages).
//
// The headline says "Opening soon"; prices, apps, tutors by name, sign-up and log-in are off the page; only the grades that
// open first are named, lessons are described as they will work, and the page says that the tutors are AI. The full page stands
// untouched in lms-landing-config.ts and the files beside it.
//
// ON OPENING DAY: set OPENING_SOON to false, check that the full page is still true, and delete this file with its uses.

import type { LmsLandingConfig } from "@/components/custom/landing/lms-landing-config";

export const OPENING_SOON: boolean = true;

export const SOON_HEADLINE = "Opening soon";

export const SOON_METADATA = {
  title: "supacharge.school — opening soon",
  tagline: "Opening soon.",
  description:
    "Evening lessons for Grades 10 to 12 that follow the CAPS plan, each taught twice by AI tutors. Opening soon.",
};

/** The sections the bar links to while there is little to show: no panel, no apps, no prices. */
export const SOON_ANCHORS = ["sessions", "subjects", "partners", "faq"];

export const SOON_LINKS = [
    { label: "Lessons", href: "/landing#sessions" },
    { label: "Subjects", href: "/landing#subjects" },
    { label: "Parents", href: "/landing#partners" },
    { label: "FAQ", href: "/landing#faq" },
    { label: "About", href: "/about" },
    { label: "Team", href: "/team" },
  ];

/** There is nothing to log in to or sign up for yet, so base's header buttons step back. */
export const SOON_CSS =
  '.sc-landing header a[href="/login"],.sc-landing a[href^="/register"]{display:none}';

/** What stands on the page instead of the full page's sections; null takes a section and its nav stop off. */
export const SOON_SECTIONS: Partial<LmsLandingConfig> = {
  sessions: {
    eyebrow: "How a lesson will work",
    heading: "One lesson. Two teaching styles.",
    blurb:
      "Every topic is taught twice in one evening: first the way examiners mark it, then from first principles. Both tutors are AI.",
    steps: [
      {
        who: "Part 1 - the expert",
        length: "30 minutes",
        text: "The topic in three short parts, with a quick multiple-choice check after each.",
      },
      {
        who: "Break",
        length: "about 5 minutes",
        text: "A session assistant keeps time and hands over to the next tutor.",
      },
      {
        who: "Part 2 - the simplifier",
        length: "30 minutes",
        text: "The same topic again, from real things you can hold, so the formula makes sense before you memorise it.",
      },
    ],
    facts: [
      {
        title: "On a timetable",
        text: "Each subject has its own weekday evening, and the lesson runs three times that evening, so you pick the time that suits you.",
      },
      {
        title: "A parent says yes first",
        text: "Pupils under 18 start once a parent or guardian has agreed.",
      },
    ],
  },
  subjects: {
    eyebrow: "Built for",
    curricula: [{ name: "CAPS" }],
    heading: "We start with Grades 10 to 12.",
    blurb: "Lessons follow the CAPS annual teaching plan, subject by subject and term by term.",
    phases: [
      {
        name: "FET Phase",
        grades: "Grades 10 to 12",
        text: "Mathematics opens first and the other five follow, each on its own weekday evening. Mathematics and Mathematical Literacy share an evening, since no student takes both.",
        subjects: [
          { name: "Mathematics" },
          { name: "Physical Sciences" },
          { name: "Accounting" },
          { name: "Economics" },
          { name: "Geography" },
          { name: "Mathematical Literacy" },
        ],
      },
    ],
    defaultPhase: "FET Phase",
  },
  tutors: null,
  features: null,
  partners: {
    eyebrow: "Parents and guardians",
    heading: "You will see their whole week.",
    blurb: "Every pupil can link a parent or guardian, who gets their own login.",
    who: ["Parent", "Guardian"],
    weeklyHeading: "What you see",
    weekly: ["Lessons planned, attended and skipped", "How much they took part", "Their streak"],
    alertsHeading: "What we tell you",
    alerts: ["When a lesson was skipped"],
    boundary: "You see their week, and they stay in charge of their own learning.",
  },
  pricing: null,
  faq: {
    heading: "Questions, answered.",
    blurb: "What students and parents ask first.",
    items: [
      {
        question: "When does Supacharge open?",
        answer: "When the first lessons are ready. The date will stand on this page.",
      },
      {
        question: "Which subjects and grades?",
        answer:
          "We start with Mathematics in Grades 10 to 12. Physical Sciences, Accounting, Economics, Geography and Mathematical Literacy follow.",
      },
      {
        question: "Are the tutors real people?",
        answer: "No, they are AI. They teach lessons that follow the CAPS plan.",
      },
      {
        question: "What will it cost?",
        answer: "Nothing is for sale yet. The prices will stand here when lessons open.",
      },
      {
        question: "Does this work for IEB?",
        answer:
          "Yes. IEB schools teach the same national curriculum as CAPS schools. We don't include IEB past papers.",
      },
      {
        question: "My child is under 18. What do I have to do?",
        answer: "Say yes before their first lesson. We email you, and it costs nothing.",
      },
    ],
  },
};
