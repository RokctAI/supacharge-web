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

import { UserService } from "@/app/services/all/lms/user";
import { getCurrentSession } from "@/app/(auth)/actions";
import { getPlatformSession } from "@/app/services/base/session";
import { ConsentService } from "@/app/services/all/lms/consent";
import { verifyLmsRole } from "@/app/lib/roles";
import { revalidatePath } from "next/cache";
import { z } from "zod";

import type { OwnDetails, OwnDetailsInput } from "./types";

export async function fetchUserInfo() {
  if (!(await verifyLmsRole())) return null;
  return await UserService.getUserInfo();
}

export async function fetchStreakInfo() {
  if (!(await verifyLmsRole())) return null;
  return await UserService.getStreakInfo();
}

export async function fetchProfile() {
  if (!(await verifyLmsRole())) return null;
  try {
    return await UserService.getProfile();
  } catch (error) {
    console.error("fetchProfile:", error);
    return null;
  }
}

const OwnDetailsSchema = z.object({
  first_name: z.string().trim().min(1).max(140),
  last_name: z.string().trim().max(140),
  location: z.string().trim().max(140),
});

/** Null when nothing was saved. */
export async function updateProfileAction(
  data: OwnDetailsInput,
): Promise<OwnDetails | null> {
  const details = OwnDetailsSchema.safeParse(data);
  if (!details.success || !(await verifyLmsRole())) return null;
  try {
    const saved = await UserService.updateProfile(details.data);
    revalidatePath("/handson/all/lms", "layout");
    return saved;
  } catch (error) {
    console.error("updateProfileAction:", error);
    return null;
  }
}

/** Roles that see the Instructor link: the instructor page's reads are System Manager on the server. */
const INSTRUCTOR_NAV_ROLES = ["System Manager", "Administrator"];

export interface LmsNavLink {
  href: string;
  label: string;
  description: string;
}

/**
 * The LMS dashboard's quick links, by the one role the sign-in answered.
 * Everybody gets their plan, so that cancelling is easy to find (Ray,
 * 2026-12-23). My Children is a parent's page and Instructor is for staff.
 */
export async function fetchLmsNavLinks(): Promise<LmsNavLink[]> {
  if (!(await verifyLmsRole())) return [];
  const role = (await getPlatformSession())?.user?.roles?.[0] ?? "user";
  const plan: LmsNavLink = {
    href: "/handson/all/lms/plan",
    label: "Your plan",
    description: "The next payment, and cancelling",
  };
  const payments: LmsNavLink = {
    href: "/handson/all/lms/payments",
    label: "Payments",
    description: "Who paid, and giving a payment back when it was our fault",
  };
  // The school's owner signs in as "Business Admin" (core app_roles_for), or as "seller" with a shop: the server says it.
  if (!INSTRUCTOR_NAV_ROLES.includes(role) && role !== "partner") {
    return (await ConsentService.partner())?.runs_school ? [payments, plan] : [plan];
  }
  const links: LmsNavLink[] = [
    plan,
    {
      href: "/handson/all/lms/children",
      label: "My Children",
      description: "Grades R-3 child profiles on your account",
    },
  ];
  if (INSTRUCTOR_NAV_ROLES.includes(role)) {
    links.push(payments, {
      href: "/handson/all/lms/instructor",
      label: "Instructor",
      description: "Your courses, cohorts, live classes and homework",
    });
  }
  return links;
}
