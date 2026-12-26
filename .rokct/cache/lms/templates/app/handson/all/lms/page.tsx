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

import { redirect } from "next/navigation";

import { fetchLearnerState } from "@/app/actions/handson/all/lms/consent/actions";
import {
  fetchUserInfo,
  fetchStreakInfo,
  fetchLmsNavLinks,
} from "@/app/actions/handson/all/lms/user/actions";
import { fetchMyCourses } from "@/app/actions/handson/all/lms/courses/actions";
import { fetchMyBatches } from "@/app/actions/handson/all/lms/batches/actions";
import {
  fetchMyLiveClasses,
  fetchUpcomingEvaluations,
} from "@/app/actions/handson/all/lms/events/actions";
import { DashboardHeader } from "./dashboard/header";
import { MyCourses } from "./dashboard/my-courses";
import { UpcomingEvents } from "./dashboard/upcoming-events";
import { QuickLinks } from "./dashboard/quick-links";

export default async function LmsDashboardPage() {
  // A parent has no lessons of their own: their children are their home.
  if ((await fetchLearnerState()) === "parent") redirect("/handson/all/lms/children");
  const [user, courses, batches, liveClasses, evals, streak, navLinks] =
    await Promise.all([
      fetchUserInfo(),
      fetchMyCourses(),
      fetchMyBatches(),
      fetchMyLiveClasses(),
      fetchUpcomingEvaluations(),
      fetchStreakInfo(),
      fetchLmsNavLinks(),
    ]);

  return (
    <div className="container mx-auto py-8 px-4 space-y-8">
      <DashboardHeader fullName={user?.full_name} streak={streak} />

      <QuickLinks links={navLinks} />

      <MyCourses courses={courses} />

      <UpcomingEvents liveClasses={liveClasses} evals={evals} />
    </div>
  );
}
