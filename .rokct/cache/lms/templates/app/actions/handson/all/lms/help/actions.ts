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

import { getPlatformSession } from "@/app/services/base/session";
import { HelpService, type HelpAsk, type HelpAsks } from "@/app/services/all/lms/help";

/** null when it could not be read, or isn't for this person: the server decides. */
export async function fetchHelpAsks(): Promise<HelpAsks | null> {
  if (!(await getPlatformSession())?.user) return null;
  return HelpService.list();
}

/** The ask as it stands now, or null when nothing was saved. */
export async function helpDoneAction(id: string, done: boolean): Promise<HelpAsk | null> {
  if (!(await getPlatformSession())?.user) return null;
  return HelpService.done(String(id), done === true);
}
