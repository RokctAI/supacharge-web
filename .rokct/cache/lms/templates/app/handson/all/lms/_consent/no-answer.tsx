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

import { Button } from "@/components/ui/button";

import { tx } from "@/app/lib/i18n/phrases";

/** The server did not say who this is, so the lessons stay closed for now. */
export function NoAnswer() {
  const router = useRouter();
  return (
    <div className="mx-auto max-w-xl space-y-4 py-16 text-center">
      <h1 className="text-2xl font-bold">{tx("We can't open your lessons right now")}</h1>
      <p className="text-muted-foreground">{tx("Supacharge didn't answer. Please try again in a few minutes.")}</p>
      <Button onClick={() => router.refresh()}>{tx("Try again")}</Button>
    </div>
  );
}
