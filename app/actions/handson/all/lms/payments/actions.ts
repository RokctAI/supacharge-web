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
import {
  PaymentService,
  type BackReason,
  type LessonPayment,
  type LessonPayments,
} from "@/app/services/all/lms/payments";

/** null when it could not be read, or isn't for this person: the server decides. */
export async function fetchPayments(search: string): Promise<LessonPayments | null> {
  if (!(await getPlatformSession())?.user) return null;
  return PaymentService.find(String(search ?? "").slice(0, 140));
}

/** The payment as it stands after it was given back, or null when nothing was. */
export async function giveBackAction(payment: string, reason: BackReason): Promise<LessonPayment | null> {
  if (!(await getPlatformSession())?.user) return null;
  if (reason !== "charged_twice" && reason !== "did_not_work") return null;
  return PaymentService.giveBack(String(payment), reason);
}
