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

export type Relationship = "parent" | "guardian";

export interface AcceptInput {
  code: string;
  first_name: string;
  last_name: string;
  email: string;
  password: string;
}

/** A pupil this parent said yes for (api.lms.partner_my_students). */
export interface LinkedLearner {
  student: string;
  student_name: string;
  relationship: string;
}

export type ActionResult<T = unknown> =
  { success: true; data: T } | { success: false; error: string };
