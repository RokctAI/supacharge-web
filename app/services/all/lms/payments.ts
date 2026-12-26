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
// ==========================================
// [GENERATED TEMPLATE FILE]
// This file was installed from: lms_sdk
// Feel free to modify and customize this code.
// Note: If you edit this file, the SDK installer will detect your changes
// and automatically skip overwriting it during future upgrades.
// ==========================================

import { platformCall } from "@/app/services/base/platform-gateway";

/** One payment for lessons, as whoever runs the school sees it (lms/pulsar/lib/refunds.py). */
export interface LessonPayment {
  id: string;
  pupil: string;
  paid_by: string;
  paid_by_email: string | null;
  plan: string;
  amount: number;
  paid_on: string;
  until: string | null;
  lessons_opened: number;
  last_opened: string | null;
  /** Why this one can't be given back now; null when it can. */
  why_not: string | null;
  given_back: { amount: number; on: string; reason: BackReason } | null;
}

/** Our own fault, and nothing else (Ray, 2026-12-23): a parent who cancels keeps the paid days and gets no money back. */
export type BackReason = "charged_twice" | "did_not_work";

export interface LessonPayments {
  payments: LessonPayment[];
  more: boolean;
}

/** The server answers only the owner and staff of the business. */
export class PaymentService {
  static find(search: string) {
    return platformCall<LessonPayments>("api.lms.lesson_payments", { search });
  }

  static giveBack(payment: string, reason: BackReason) {
    return platformCall<LessonPayment>("api.lms.give_money_back", { payment, reason });
  }
}
