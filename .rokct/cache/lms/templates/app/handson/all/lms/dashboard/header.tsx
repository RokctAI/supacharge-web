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

import { RiFireLine } from "@remixicon/react";

import t from "@/app/lib/i18n";
interface DashboardHeaderProps {
  fullName?: string;
  streak: { current_streak: number } | null;
}

export function DashboardHeader({ fullName, streak }: DashboardHeaderProps) {
  return (
    <div className="flex items-center justify-between">
      <div>
        <h1 className="text-2xl font-bold text-foreground">
          Hey,{" "}
          <a href="/handson/all/lms/me/profile" className="hover:underline">
            {fullName || "Student"}
          </a>{" "}
          👋
        </h1>
        <p className="text-muted-foreground mt-1">{t("lms.resume_where_you_left_off")}</p>
      </div>
      {streak && (
        <div className="bg-orange-100 flex items-center gap-2 px-3 py-1.5 rounded-full text-orange-700 font-medium">
          <RiFireLine className="w-4 h-4" />
          {streak.current_streak || 0} Day Streak
        </div>
      )}
    </div>
  );
}
