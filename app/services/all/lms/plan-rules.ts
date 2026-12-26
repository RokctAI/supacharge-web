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

/**
 * What a plan's card says. Decided by Ray, 2026-12-23 ("Yes, like Netflix"):
 * cancel any time, the days already paid for stay, and nothing goes back for
 * them. So there is no "ask for your money back" here on purpose. The server
 * holds the same rule (lms/pulsar/lib/renewals.py).
 */
// ==========================================
// [GENERATED TEMPLATE FILE]
// This file was installed from: lms_sdk
// Feel free to modify and customize this code.
// Note: If you edit this file, the SDK installer will detect your changes
// and automatically skip overwriting it during future upgrades.
// ==========================================

export interface PlanStatus {
  state: "active" | "renew" | "waiting_for_partner";
  partner_first_name: string | null;
  /** The day the next month would start: the day after the last paid one. */
  renewal_date: string | null;
  cancelled: boolean;
  /** Whether this plan can go on month by month at all. */
  renews: boolean;
  plan_title: string | null;
}

/** A plan that the signed-in parent or sponsor pays for. */
export interface PaidPlan extends PlanStatus {
  student: string;
  student_name: string;
  amount: number | null;
}

export type PlanCard = "none" | "somebody-pays" | "renews" | "cancelled" | "runs-out" | "ended";

/** `payer` is true on the card of the one who pays, whoever learns. */
export function planCard(plan: PlanStatus | null, payer: boolean): PlanCard {
  if (!plan?.renewal_date) return "none";
  if (!payer && plan.partner_first_name) return "somebody-pays";
  if (plan.state !== "active") return "ended";
  if (!plan.renews) return "runs-out";
  return plan.cancelled ? "cancelled" : "renews";
}

/** The last day that is paid for: the day before the next month would start. */
export function lastPaidDay(renewalDate: string): string {
  const day = new Date(`${renewalDate}T00:00:00Z`);
  day.setUTCDate(day.getUTCDate() - 1);
  return day.toISOString().slice(0, 10);
}

/** "2027-01-14" as people read it, the same wherever the visitor is. */
export function readableDay(day: string, language: string): string {
  return new Date(`${day}T00:00:00Z`).toLocaleDateString(language === "af" ? "af-ZA" : "en-ZA", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  });
}
