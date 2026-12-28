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

import { platformCall } from "@/app/services/base/platform-gateway";

/** A pupil who asked for a person, or wrote about danger, in a live lesson's chat (replay/pulsar/lib/lesson_help.py). */
export interface HelpAsk {
  id: string;
  /** null when the account is gone since. */
  pupil: string | null;
  email: string | null;
  lesson: string;
  kind: "danger" | "person";
  asked_at: string;
  said: { at: string; text: string }[];
  handled: boolean;
  handled_at: string | null;
}

export interface HelpAsks {
  asks: HelpAsk[];
  /** What a pupil wrote is deleted after this many days. */
  kept_days: number;
}

/** The server answers only the owner of the school. */
export class HelpService {
  static list() {
    return platformCall<HelpAsks>("api.replay.lesson_help_asks");
  }

  static done(id: string, done: boolean) {
    return platformCall<HelpAsk>("api.replay.lesson_help_done", { id, done: done ? 1 : 0 });
  }
}
