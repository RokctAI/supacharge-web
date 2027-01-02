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

import { useRouter } from "next/navigation";
import { useEffect, useState, useTransition } from "react";

import { askParentAction } from "@/app/actions/handson/all/lms/consent/actions";
import type { Relationship } from "@/app/actions/handson/all/lms/consent/types";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

import { tx } from "@/app/lib/i18n/phrases";

/** Where the parent types the numbers. */
const ACCEPT_PATH = "/partner/accept";

/**
 * What a pupil under 18 sees until a parent or guardian has said yes.
 * `closed`: they had a yes and the parent unlinked them. Everything then
 * closes, the Library too (Ray, 2026-12-23), and this says why.
 */
export function AskParent({ closed = false }: { closed?: boolean }) {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [relationship, setRelationship] = useState<Relationship>("parent");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [looked, setLooked] = useState(false);
  const [looking, look] = useTransition();
  const [page, setPage] = useState(ACCEPT_PATH);
  useEffect(() => setPage(window.location.host + ACCEPT_PATH), []);

  // The parent usually answers on another phone: look again when this page is looked at again.
  useEffect(() => {
    const back = () => document.visibilityState === "visible" && router.refresh();
    document.addEventListener("visibilitychange", back);
    return () => document.removeEventListener("visibilitychange", back);
  }, [router]);

  if (sentTo) {
    return (
      <Card className="mx-auto max-w-xl">
        <CardHeader>
          <CardTitle className="text-2xl">{tx("Now it's their turn")}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-5">
          <p>
            {tx("We emailed six numbers to")} <strong className="break-words">{sentTo}</strong>.
          </p>
          <ol className="list-decimal space-y-2 pl-5">
            <li>
              {tx("They open")} <strong className="break-words">{page}</strong>
            </li>
            <li>{tx("They type in the six numbers and say yes.")}</li>
            <li>{tx("Your lessons open here.")}</li>
          </ol>
          <p className="text-sm text-muted-foreground">
            {tx("The numbers work once, for 48 hours. No email? Ask them to look in their spam folder.")}
          </p>
          <div className="flex flex-wrap gap-3">
            <Button
              disabled={looking}
              onClick={() => {
                setLooked(true);
                look(() => router.refresh());
              }}
            >
              {looking ? tx("Looking...") : tx("They said yes")}
            </Button>
            <Button
              variant="outline"
              onClick={() => {
                setSentTo(null);
                setLooked(false);
              }}
            >
              {tx("Send it again")}
            </Button>
          </div>
          {looked && !looking && (
            <p role="status" className="text-sm">
              {tx("We don't have their yes yet. Ask them to finish it on that page.")}
            </p>
          )}
        </CardContent>
      </Card>
    );
  }

  return (
    <Card className="mx-auto max-w-xl">
      <CardHeader>
        <CardTitle className="text-2xl">{tx("Ask a parent or guardian")}</CardTitle>
      </CardHeader>
      <CardContent className="space-y-5">
        <p className="text-muted-foreground">
          {closed
            ? tx("Your parent or guardian isn't linked to you any more. You are under 18, so your lessons and your Library are closed until a parent or guardian says yes again. Nothing is lost: everything is still there and opens again with that yes, which costs nothing.")
            : tx("You are under 18, so a parent or guardian has to say yes before your lessons open. Saying yes costs nothing.")}
        </p>
        <form
          className="space-y-5"
          onSubmit={async (event) => {
            event.preventDefault();
            setBusy(true);
            setError(null);
            const result = await askParentAction(email, relationship);
            setBusy(false);
            if (result.success) setSentTo(result.data.email);
            else setError(result.error);
          }}
        >
          <fieldset className="space-y-2">
            <legend className="text-sm font-medium">{tx("Who are they?")}</legend>
            <div className="flex gap-6">
              {(["parent", "guardian"] as const).map((who) => (
                <label key={who} className="flex items-center gap-2">
                  <input
                    type="radio"
                    name="relationship"
                    className="h-4 w-4 accent-primary"
                    checked={relationship === who}
                    onChange={() => setRelationship(who)}
                  />
                  {who === "parent" ? tx("My parent") : tx("My guardian")}
                </label>
              ))}
            </div>
          </fieldset>
          <div className="space-y-2">
            <Label htmlFor="parent-email">{tx("Their email address")}</Label>
            <Input
              id="parent-email"
              type="email"
              autoComplete="off"
              required
              maxLength={140}
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              aria-describedby={error ? "parent-email-error" : undefined}
            />
          </div>
          {error && (
            <p id="parent-email-error" role="alert" className="text-sm text-destructive">
              {tx(error)}
            </p>
          )}
          <Button type="submit" disabled={busy} className="w-full sm:w-auto">
            {busy ? tx("Sending...") : tx("Email them")}
          </Button>
          <p className="text-sm text-muted-foreground">
            {tx("Already asked? They type the six numbers at")} <span className="break-words">{page}</span>
          </p>
        </form>
      </CardContent>
    </Card>
  );
}
