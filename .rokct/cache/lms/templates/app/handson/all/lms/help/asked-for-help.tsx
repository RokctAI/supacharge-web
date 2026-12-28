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
import { toast } from "sonner";

import { fetchHelpAsks, helpDoneAction } from "@/app/actions/handson/all/lms/help/actions";
import { currentLocale } from "@/app/lib/i18n";
import { tx } from "@/app/lib/i18n/phrases";
import { storedMoment } from "@/app/lib/stored-time";
import type { HelpAsk, HelpAsks } from "@/app/services/all/lms/help";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";

const when = (value: string) =>
  storedMoment(value).toLocaleString(currentLocale(), { dateStyle: "medium", timeStyle: "short" });

export function AskedForHelp() {
  const [found, setFound] = useState<HelpAsks | null | undefined>(undefined);
  useEffect(() => {
    void fetchHelpAsks().then(setFound, () => setFound(null));
  }, []);

  return (
    <section className="space-y-4" aria-labelledby="asked-for-help">
      <h1 id="asked-for-help" className="text-3xl font-bold">
        {tx("Pupils who asked for help")}
      </h1>
      <p className="text-muted-foreground">
        {tx("A pupil is here when they asked for a person in a lesson's chat, or wrote something that may mean they are not safe.")}
      </p>
      {found === undefined && <Skeleton className="h-48 w-full" />}
      {found === null && <p role="alert">{tx("This can't be shown. It is only for the owner of the school.")}</p>}
      {found?.asks.some((ask) => ask.kind === "danger" && !ask.handled) && (
        <p className="rounded-md border p-4 text-sm">
          {tx("If a child is in danger now, call the police on 10111, or 112 from a cell phone. Childline helps with what to do next: 116, a free call.")}
        </p>
      )}
      {found?.asks.length === 0 && <p>{tx("Nobody has asked.")}</p>}
      {found?.asks.map((ask) => (
        <AskCard
          key={ask.id}
          ask={ask}
          changed={(now) => setFound({ ...found, asks: found.asks.map((a) => (a.id === now.id ? now : a)) })}
        />
      ))}
      {!!found?.asks.length && (
        <p className="text-sm text-muted-foreground">
          {tx("What a pupil wrote is deleted by itself after {{days}} days.").replace("{{days}}", String(found.kept_days))}
        </p>
      )}
    </section>
  );
}

function AskCard({ ask, changed }: { ask: HelpAsk; changed: (now: HelpAsk) => void }) {
  const [busy, setBusy] = useState(false);

  async function mark(done: boolean) {
    setBusy(true);
    const now = await helpDoneAction(ask.id, done).catch(() => null);
    setBusy(false);
    if (now) changed(now);
    else toast.error(tx("That wasn't saved. Try again."));
  }

  return (
    <Card className={ask.handled ? "opacity-70" : undefined}>
      <CardHeader className="flex flex-row flex-wrap items-start justify-between gap-2 space-y-0">
        <div className="min-w-0">
          <CardTitle className="break-words">{ask.pupil ?? tx("A pupil whose account is gone")}</CardTitle>
          {ask.email && <p className="break-words text-sm text-muted-foreground">{ask.email}</p>}
        </div>
        {ask.handled ? (
          <Badge variant="secondary">{tx("Seen to")}</Badge>
        ) : (
          <Badge variant={ask.kind === "danger" ? "destructive" : "outline"}>
            {ask.kind === "danger" ? tx("May be in danger") : tx("Asks for a person")}
          </Badge>
        )}
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm">
          {tx("Lesson:")} {ask.lesson}
        </p>
        <ul className="space-y-3">
          {ask.said.map((said, n) => (
            <li key={n} className="border-l-2 pl-3">
              <p className="whitespace-pre-wrap break-words">{said.text}</p>
              <p className="text-xs text-muted-foreground">{when(said.at)}</p>
            </li>
          ))}
        </ul>
        <Button variant={ask.handled ? "outline" : "default"} disabled={busy} onClick={() => void mark(!ask.handled)}>
          {ask.handled ? tx("Open it again") : tx("I've seen to it")}
        </Button>
      </CardContent>
    </Card>
  );
}
