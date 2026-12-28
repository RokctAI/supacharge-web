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

// Supacharge's sign-up page. Nobody signs up until the doors open: /register goes to the log-in page, which then offers no
// "Create account" either.

import type { RegisterConfig } from "@/components/custom/auth/register-registry";
import { OPENING_SOON } from "@/components/custom/landing/lms-opening-soon";

const SUPACHARGE_REGISTER: RegisterConfig = { enabled: !OPENING_SOON };

export default SUPACHARGE_REGISTER;
