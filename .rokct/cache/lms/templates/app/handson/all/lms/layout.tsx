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

// Every lessons page sits behind this (queue item 663): a pupil under 18
// gets in once a parent or guardian has said yes. Who that is, is the
// server's answer (app/services/all/lms/consent-rules.ts); nothing opens on
// a guess when it doesn't answer.

import type { ReactNode } from "react";

import { fetchLearnerState, parentLeft } from "@/app/actions/handson/all/lms/consent/actions";

import { AskParent } from "./_consent/ask-parent";
import { BirthDate } from "./_consent/birth-date";
import { NoAnswer } from "./_consent/no-answer";

export const dynamic = "force-dynamic";

export default async function LessonsLayout({ children }: { children: ReactNode }) {
  const state = await fetchLearnerState();
  if (state === "needs_parent") return <AskParent closed={await parentLeft()} />;
  if (state === "needs_birth_date") return <BirthDate />;
  if (state === "unknown") return <NoAnswer />;
  return <>{children}</>;
}
