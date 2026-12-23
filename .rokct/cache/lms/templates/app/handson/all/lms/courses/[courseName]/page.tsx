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
import { notFound } from "next/navigation";
import { fetchCourseByName } from "@/app/actions/handson/all/lms/courses/actions";
import { fetchClassTalkOpen } from "@/app/actions/handson/all/lms/reviews/actions";
import { fetchUserInfo } from "@/app/actions/handson/all/lms/user/actions";
import { Button } from "@/components/ui/button";
import { Separator } from "@/components/ui/separator";
import { Reviews } from "./_components/reviews";
import { Discussions } from "./learn/[lessonId]/_components/discussions";

import t from "@/app/lib/i18n";
interface PageProps {
  // Next 15+: route params are a Promise; await them before reading.
  params: Promise<{
    courseName: string;
  }>;
}

export default async function CourseDetailPage({ params }: PageProps) {
  const { courseName: rawCourseName } = await params;
  const courseName = decodeURIComponent(rawCourseName);
  const [course, userInfo, classTalk] = await Promise.all([
    fetchCourseByName(courseName),
    fetchUserInfo(),
    fetchClassTalkOpen(courseName),
  ]);

  if (!course) {
    notFound();
  }

  return (
    <div className="container mx-auto py-10 px-4 max-w-5xl">
      <div className="mb-8">
        <Link
          href="/handson/all/lms/courses"
          className="text-sm text-muted-foreground hover:underline mb-4 inline-block"
        >
          &larr; Back to Subjects
        </Link>
        <div className="flex flex-col md:flex-row gap-8 items-start">
          {course.image && (
            <div className="w-full md:w-1/3 rounded-lg overflow-hidden border">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={course.image}
                alt={course.title}
                className="w-full h-auto object-cover"
              />
            </div>
          )}
          <div className="flex-1 space-y-4">
            <h1 className="text-4xl font-bold">{course.title}</h1>
            <p className="text-xl text-muted-foreground">{course.short_introduction}</p>

            <div className="flex items-center gap-4 mt-4">
              <Button size="lg" className="px-8">
                {t("lms.start_learning")}
              </Button>
              {/* Add wishlist or share buttons here if needed */}
            </div>
          </div>
        </div>
      </div>

      <Separator className="my-8" />

      <div className="grid md:grid-cols-3 gap-8">
        <div className="md:col-span-2 space-y-8">
          <section>
            <h2 className="text-2xl font-semibold mb-4">{t("lms.about_this_subject")}</h2>
            <div
              className="prose max-w-none text-foreground dark:prose-invert"
              dangerouslySetInnerHTML={{ __html: course.description }}
            ></div>
          </section>

          {/* Instructors Section */}
          {course.instructors && course.instructors.length > 0 && (
            <section>
              <h2 className="text-2xl font-semibold mb-4">{t("lms.instructors")}</h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {course.instructors.map((inst: any) => (
                  <div
                    key={inst.name}
                    className="flex items-center gap-4 p-4 border rounded-lg"
                  >
                    <div className="h-12 w-12 rounded-full overflow-hidden bg-muted">
                      {/* eslint-disable-next-line @next/next/no-img-element */}
                      {inst.image ? (
                        <img src={inst.image} alt={inst.full_name} />
                      ) : null}
                    </div>
                    <div>
                      <div className="font-semibold">
                        {inst.full_name || inst.instructor_name}
                      </div>
                      <div className="text-sm text-muted-foreground">
                        {inst.designation || "Instructor"}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          {/* What learners write for each other: only once the server opens it. */}
          {classTalk && (
            <>
              <Separator />
              <Reviews
                courseName={courseName}
                currentUser={userInfo?.email || ""}
              />
            </>
          )}

          {/* Course-wide discussion: enrolled learners only (the server checks). */}
          {classTalk && course.is_enrolled && (
            <>
              <Separator />
              <Discussions doctype="LMS Course" docname={courseName} />
            </>
          )}
        </div>

        <div className="space-y-6">
          <div className="bg-muted p-6 rounded-lg border">
            <h3 className="font-semibold text-lg mb-4">{t("lms.subject_features")}</h3>
            <ul className="space-y-2 text-sm">
              <li className="flex justify-between">
                <span className="text-muted-foreground">{t("lms.duration")}</span>
                <span className="font-medium">
                  {course.duration || "Self-paced"}
                </span>
              </li>
              <li className="flex justify-between">
                <span className="text-muted-foreground">{t("lms.lectures")}</span>
                <span className="font-medium">{course.lesson_count || 0}</span>
              </li>
              <li className="flex justify-between">
                <span className="text-muted-foreground">{t("lms.level")}</span>
                <span className="font-medium text-capitalize">
                  {course.level || "All Levels"}
                </span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}
