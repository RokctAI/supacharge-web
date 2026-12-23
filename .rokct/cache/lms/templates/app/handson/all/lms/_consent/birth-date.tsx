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
import { useRouter } from "next/navigation";
import { useState } from "react";

import { saveBirthDateAction } from "@/app/actions/handson/all/lms/consent/actions";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

import { tx } from "@/app/lib/i18n/phrases";

/** An account from before the date of birth was asked: ask it once. */
export function BirthDate() {
  const router = useRouter();
  const [date, setDate] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  return (
    <Card className="mx-auto max-w-xl">
      <CardHeader>
        <CardTitle className="text-2xl">{tx("One thing first")}</CardTitle>
      </CardHeader>
      <CardContent>
        <form
          className="space-y-5"
          onSubmit={async (event) => {
            event.preventDefault();
            setBusy(true);
            setError(null);
            const result = await saveBirthDateAction(date);
            setBusy(false);
            if (result.success) router.refresh();
            else setError(result.error);
          }}
        >
          <div className="space-y-2">
            <Label htmlFor="birth-date">{tx("Your date of birth")}</Label>
            <Input
              id="birth-date"
              type="date"
              autoComplete="bday"
              required
              className="max-w-xs"
              max={new Date().toISOString().slice(0, 10)}
              value={date}
              onChange={(event) => setDate(event.target.value)}
            />
            <p className="text-sm text-muted-foreground">
              {tx("Under 18? Then we ask you for a parent's or guardian's email next.")}
            </p>
          </div>
          {error && (
            <p role="alert" className="text-sm text-destructive">
              {tx(error)}
            </p>
          )}
          <Button type="submit" disabled={busy}>
            {busy ? tx("Saving...") : tx("Go on")}
          </Button>
          <p className="text-xs text-muted-foreground">
            {tx("By going on you agree to the")}{" "}
            <Link href="/legal" target="_blank" className="underline">
              {tx("Terms and Privacy Policy")}
            </Link>
            .
          </p>
        </form>
      </CardContent>
    </Card>
  );
}
