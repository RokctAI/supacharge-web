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

import Link from "next/link";
import { RiArrowRightLine } from "@remixicon/react";
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";

import t from "@/app/lib/i18n";
interface MyCoursesProps {
  courses: any[];
}

export function MyCourses({ courses }: MyCoursesProps) {
  return (
    <section>
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-lg font-semibold text-foreground">
          {courses.length > 0 ? "My Subjects" : "Our Popular Subjects"}
        </h2>
        <Link
          href="/handson/all/lms/courses"
          className="text-sm text-muted-foreground hover:text-foreground flex items-center gap-1"
        >
          {t("lms.see_all")} <RiArrowRightLine className="w-3 h-3" />
        </Link>
      </div>
      {courses.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {courses.map((course: any) => (
            <Card
              key={course.name}
              className="hover:shadow-md transition-shadow"
            >
              <Link
                href={`/handson/all/lms/courses/${encodeURIComponent(course.name)}`}
              >
                {course.image && (
                  <div className="w-full h-32 overflow-hidden rounded-t-lg">
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img
                      src={course.image}
                      alt={course.title}
                      className="w-full h-full object-cover"
                    />
                  </div>
                )}
                <CardHeader className="p-4">
                  <CardTitle className="text-base line-clamp-1">
                    {course.title}
                  </CardTitle>
                  <CardDescription className="line-clamp-2 text-xs">
                    {course.short_introduction}
                  </CardDescription>
                </CardHeader>
                <CardContent className="p-4 pt-0 text-xs text-muted-foreground flex justify-between">
                  <span>{course.lesson_count || 0} Lessons</span>
                  <span className="capitalize">
                    {course.level || "Beginner"}
                  </span>
                </CardContent>
              </Link>
            </Card>
          ))}
        </div>
      ) : (
        <div className="bg-muted rounded-lg p-8 text-center text-muted-foreground">
          {t("lms.you_are_not_enrolled_in_any_subjects_yet")}
          <div className="mt-4">
            <Button asChild>
              <Link href="/handson/all/lms/courses">{t("lms.browse_your_subjects")}</Link>
            </Button>
          </div>
        </div>
      )}
    </section>
  );
}
