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

// Which lessons the front page offers when the doors open (Ray, 2026-12-23: "Yes, Maths first"): Mathematics in Grades 10 to 12.
// Everything else on the page is marked as on its way, so nobody pays for a subject that has no lessons yet.
//
// WHEN THE OTHER SUBJECTS HAVE LESSONS: delete this file and its use in lms-landing-config.ts; the full page stands there
// unchanged. It says nothing while the page still says "Opening soon" (lms-opening-soon.ts).

import type { LmsLandingConfig } from "@/components/custom/landing/lms-landing-config";

export const FIRST_SUBJECT = "Mathematics";
export const FIRST_PHASE = "FET Phase";

export const MATHS_FIRST_WORDS = {
  heading: "We start with Mathematics.",
  blurb: "Grades 10 to 12, term by term on the CAPS annual teaching plan. The other subjects follow.",
  phase: "Mathematics has its own weekday evening, aired three times so you keep the time you normally attend. The other subjects are on the way.",
  later: "On the way after Grades 10 to 12, with the same tutor duos who take you through to matric.",
  tutors: "Two tutors teach Mathematics: one the way the exam is marked, the other from the ground up. Same topic, same example, two ways in. Both are AI.",
  feature: "Mathematics, Grades 10 to 12",
  library: "Rewatch past lessons whenever you like.",
  price: "One price for everything we teach. New subjects join your plan at no extra cost. Cancel any time. A month already paid isn't refunded: you use it to its last day.",
  subjectsQuestion: "Which subjects and grades?",
  subjectsAnswer: "Mathematics in Grades 10 to 12. Physical Sciences, Accounting, Economics, Geography and Mathematical Literacy are on the way, and so are Grades 4 to 9. Grades R to 3 have a kids mode of their own in the app.",
};

/** Questions that the page must answer once people can sign up. */
export const MATHS_FIRST_QUESTIONS = [
  {
    question: "Are the tutors real people?",
    answer: "No, they are AI. They teach lessons that follow the CAPS plan.",
  },
  {
    question: "My child is under 18. What do I have to do?",
    answer: "Say yes before their first lesson. We email you, and it costs nothing.",
  },
];

/** The full page, with only the first lessons offered. */
export function mathsFirst(full: LmsLandingConfig): Partial<LmsLandingConfig> {
  const { subjects, tutors, features, pricing, faq } = full;
  const words = MATHS_FIRST_WORDS;
  return {
    subjects: subjects && {
      ...subjects,
      heading: words.heading,
      blurb: words.blurb,
      defaultPhase: FIRST_PHASE,
      phases: subjects.phases.map((phase) => {
        if (phase.name === FIRST_PHASE)
          return {
            ...phase,
            text: words.phase,
            subjects: phase.subjects.map((s) => (s.name === FIRST_SUBJECT ? s : { name: s.name, badge: "soon" })),
          };
        // Kids mode says of each subject itself whether it is there (lms-r3-availability.ts).
        return phase.badge || phase.kidsMode ? phase : { ...phase, badge: "soon", pending: undefined, text: words.later };
      }),
    },
    tutors: tutors && {
      ...tutors,
      blurb: words.tutors,
      tutors: tutors.tutors
        .filter((t) => t.subject === FIRST_SUBJECT && t.grades?.includes(12))
        .map((t) => ({ ...t, grades: t.grades?.filter((g) => g >= 10) })),
      assistants: tutors.assistants.filter((a) => (a.grade ?? 0) >= 10),
      gradeFilters: tutors.gradeFilters.filter((f) => f.name === FIRST_PHASE),
      defaultGradeFilter: FIRST_PHASE,
    },
    features: features && {
      ...features,
      // Practice and the knowledge bites have no questions of these lessons yet: an empty page is no feature.
      items: features.items
        .filter((item) => item.name !== "Practice")
        .map((item) => (item.lines ? { ...item, lines: [words.feature] } : item.name === "Library" ? { ...item, text: words.library } : item)),
    },
    pricing: pricing && { ...pricing, blurb: words.price },
    faq: faq && {
      ...faq,
      items: [
        ...faq.items.map((item) =>
          item.question === words.subjectsQuestion ? { ...item, answer: words.subjectsAnswer } : item,
        ),
        ...MATHS_FIRST_QUESTIONS,
      ],
    },
  };
}
