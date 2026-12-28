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

// /handson/all/lms/help - for the owner of the school: which pupil asked
// for a person, or wrote about danger, in a live lesson's chat, and what
// they wrote. The owner's email (replay/pulsar/lib/lesson_help.py) opens
// it; the server answers nobody else.

import { AskedForHelp } from "./asked-for-help";

export default function HelpPage() {
  return (
    <div className="container max-w-3xl space-y-6 py-10">
      <AskedForHelp />
    </div>
  );
}
