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
// ==========================================
// [GENERATED TEMPLATE FILE]
// This file was installed from: lms_sdk
// Feel free to modify and customize this code.
// Note: If you edit this file, the SDK installer will detect your changes
// and automatically skip overwriting it during future upgrades.
// ==========================================

import { getPlatformSession } from "@/app/services/base/session";
import { PlanService } from "@/app/services/all/lms/plan";
import type { PaidPlan, PlanStatus } from "@/app/services/all/lms/plan-rules";

export async function fetchPlans(): Promise<{ own: PlanStatus | null; paidFor: PaidPlan[] }> {
  if (!(await getPlatformSession())?.user) return { own: null, paidFor: [] };
  const [own, paidFor] = await Promise.all([PlanService.own(), PlanService.paidFor()]);
  return { own, paidFor };
}

/** Stops or restarts the next month. Whose plan it is, the server checks. Answers whether it was done. */
export async function setRenewalAction(on: boolean, student?: string): Promise<boolean> {
  if (!(await getPlatformSession())?.user) return false;
  return PlanService.setRenewal(on === true, student ? String(student) : undefined);
}
