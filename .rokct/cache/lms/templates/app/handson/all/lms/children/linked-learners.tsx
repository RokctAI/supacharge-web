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

import Link from "next/link";
import { useEffect, useState } from "react";
import { toast } from "sonner";

import { fetchLinkedLearners, takeBackAction } from "@/app/actions/handson/all/lms/consent/actions";
import type { LinkedLearner } from "@/app/actions/handson/all/lms/consent/types";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";

import { tx } from "@/app/lib/i18n/phrases";
import { ChildProgress } from "./child-progress";

/** The pupils with an account of their own whom this parent said yes for: their week, and the way back. */
export function LinkedLearners() {
  const [learners, setLearners] = useState<LinkedLearner[] | null>(null);
  const load = () => fetchLinkedLearners().then(setLearners, () => setLearners([]));
  useEffect(() => {
    load();
  }, []);

  if (!learners) return <Skeleton className="h-24 w-full" />;
  return (
    <section className="space-y-4" aria-labelledby="linked-learners">
      <h2 id="linked-learners" className="text-xl font-semibold">
        {tx("With their own account")}
      </h2>
      {learners.map((learner) => (
        <Card key={learner.student}>
          <CardHeader className="flex flex-row items-start justify-between gap-4 space-y-0">
            <CardTitle>{learner.student_name}</CardTitle>
            <Badge>{tx("You said yes")}</Badge>
          </CardHeader>
          <CardContent className="space-y-4">
            <ChildProgress student={learner.student} />
            <Button
              size="sm"
              variant="outline"
              onClick={async () => {
                const sure = `${tx("Take back your yes for")} ${learner.student_name}? ${tx("Their lessons and their Library close until a parent or guardian says yes again. Nothing is deleted, you stop paying for them, and the days you already paid for stay.")}`;
                if (!confirm(sure)) return;
                const result = await takeBackAction(learner.student);
                if (!result.success) return void toast.error(tx(result.error));
                load();
              }}
            >
              {tx("Take back my yes")}
            </Button>
          </CardContent>
        </Card>
      ))}
      <p className="text-sm text-muted-foreground">
        {tx("Did a pupil ask you by email?")}{" "}
        <Link href="/partner/accept" className="font-medium underline">
          {tx("Type the six numbers here")}
        </Link>
      </p>
    </section>
  );
}
