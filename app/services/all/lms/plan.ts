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
import type { PaidPlan, PlanStatus } from "./plan-rules";

/** A plan's next month: whether it comes, and stopping it. The same calls the app uses; the server decides whose plan it is. */
export class PlanService {
  static own() {
    return platformCall<PlanStatus>("api.lms.student_renewal_status");
  }

  static async paidFor(): Promise<PaidPlan[]> {
    const answer = await platformCall<{ students?: PaidPlan[] }>("api.lms.partner_renewals");
    return answer?.students ?? [];
  }

  /** `student` when a parent or sponsor asks; without it, it is one's own plan. */
  static async setRenewal(on: boolean, student?: string): Promise<boolean> {
    const answer = student
      ? on
        ? await platformCall("api.lms.partner_resume_subscription", { student })
        : await platformCall("api.lms.partner_cancel_subscription", { student })
      : on
        ? await platformCall("api.lms.student_resume_subscription")
        : await platformCall("api.lms.student_cancel_subscription");
    return answer !== null;
  }
}
