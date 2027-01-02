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
"use client";

import { useEffect, useState } from "react";

import { fetchChildWeek } from "@/app/actions/handson/all/lms/children/actions";
import type { ChildWeek } from "@/app/actions/handson/all/lms/children/types";
import { Skeleton } from "@/components/ui/skeleton";

import t from "@/app/lib/i18n";

/** One learner's week: sessions, engagement and streak, from the parent's weekly report. */
export function ChildProgress({ student }: { student: string }) {
  const [week, setWeek] = useState<ChildWeek | null>(null);
  const [error, setError] = useState("");
  useEffect(() => {
    fetchChildWeek(student).then((r) =>
      r.success ? setWeek(r.data) : setError(r.error),
    );
  }, [student]);
  if (error)
    return <p className="text-sm text-muted-foreground">{t("lms.no_report_yet")}</p>;
  if (!week) return <Skeleton className="h-16 w-full" />;
  return (
    <div className="space-y-2 text-sm">
      <div className="flex flex-wrap gap-4 text-muted-foreground">
        <span>
          {week.sessions_attended}/{week.sessions_scheduled} sessions this week
        </span>
        <span>{Math.round(week.engagement_rate_percent ?? 0)}% engaged</span>
        <span>{week.current_streak ?? 0}-day streak</span>
      </div>
      {week.live_sessions?.length ? (
        <ul className="space-y-1">
          {week.live_sessions.map((s, i) => (
            <li key={i} className="truncate">
              {s.title}
              {s.status ? ` · ${s.status}` : ""}
              {s.minutes != null ? ` · ${s.minutes} min` : ""}
            </li>
          ))}
        </ul>
      ) : (
        <p className="text-muted-foreground">{t("lms.no_sessions_this_week_yet")}</p>
      )}
    </div>
  );
}
