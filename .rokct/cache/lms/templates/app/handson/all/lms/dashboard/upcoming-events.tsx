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

import { RiCalendarLine, RiTimeLine, RiVideoLine, RiGraduationCapLine } from "@remixicon/react";
import { Button } from "@/components/ui/button";

import t from "@/app/lib/i18n";
interface UpcomingEventsProps {
  liveClasses: any[];
  evals: any[];
}

export function UpcomingEvents({ liveClasses, evals }: UpcomingEventsProps) {
  return (
    <section className="grid md:grid-cols-2 gap-8">
      {/* Upcoming Live Classes */}
      <div>
        <h2 className="text-lg font-semibold text-foreground mb-4">
          {t("lms.upcoming_live_classes")}
        </h2>
        {liveClasses && liveClasses.length > 0 ? (
          <div className="space-y-4">
            {liveClasses.map((cls: any) => (
              <div
                key={cls.name}
                className="border rounded-lg p-4 bg-card shadow-sm"
              >
                <h3 className="font-medium text-foreground mb-2">{cls.title}</h3>
                <p className="text-sm text-muted-foreground mb-4 line-clamp-2">
                  {cls.description}
                </p>
                <div className="space-y-2 text-xs text-muted-foreground">
                  <div className="flex items-center gap-2">
                    <RiCalendarLine className="w-4 h-4" />
                    {cls.date}
                  </div>
                  <div className="flex items-center gap-2">
                    <RiTimeLine className="w-4 h-4" />
                    {cls.time} - {cls.duration} min
                  </div>
                </div>
                <div className="mt-4 flex gap-2">
                  {cls.join_url && (
                    <Button
                      size="sm"
                      asChild
                      variant="default"
                      className="w-full"
                    >
                      <a
                        href={cls.join_url}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        <RiVideoLine className="w-4 h-4 mr-2" /> {t("lms.join")}
                      </a>
                    </Button>
                  )}
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="text-sm text-muted-foreground italic">
            {t("lms.no_upcoming_live_classes")}
          </div>
        )}
      </div>

      {/* Upcoming Evaluations */}
      <div>
        <h2 className="text-lg font-semibold text-foreground mb-4">
          {t("lms.evaluations")}
        </h2>
        {evals && evals.length > 0 ? (
          <div className="space-y-4">
            {evals.map((ev: any) => (
              <div
                key={ev.name}
                className="border rounded-lg p-4 bg-card shadow-sm"
              >
                <h3 className="font-medium text-foreground mb-2">
                  {ev.course_title}
                </h3>
                <div className="space-y-2 text-xs text-muted-foreground">
                  <div className="flex items-center gap-2">
                    <RiCalendarLine className="w-4 h-4" />
                    {ev.date}
                  </div>
                  {ev.start_time && (
                    <div className="flex items-center gap-2">
                      <RiTimeLine className="w-4 h-4" />
                      {ev.start_time}
                    </div>
                  )}
                  <div className="flex items-center gap-2">
                    <RiGraduationCapLine className="w-4 h-4" />
                    {ev.evaluator_name
                      ? `Evaluator: ${ev.evaluator_name}`
                      : ev.status}
                  </div>
                </div>
                {ev.google_meet_link && (
                  <div className="mt-4">
                    <Button
                      size="sm"
                      variant="outline"
                      className="w-full"
                      asChild
                    >
                      <a
                        href={ev.google_meet_link}
                        target="_blank"
                        rel="noreferrer"
                      >
                        {t("lms.join_call")}
                      </a>
                    </Button>
                  </div>
                )}
              </div>
            ))}
          </div>
        ) : (
          <div className="text-sm text-muted-foreground italic">
            Nothing waiting on a tutor. Ask a homework question in the app and
            it shows here while a tutor evaluates it.
          </div>
        )}
      </div>
    </section>
  );
}
