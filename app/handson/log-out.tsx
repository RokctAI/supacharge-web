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

import { signOut } from "next-auth/react";
import { RiLogoutBoxRLine } from "@remixicon/react";

import t from "@/app/lib/i18n";
import { Button } from "@/components/ui/button";

/** The way out, at the foot of the menu on every signed-in page. */
export function LogOut() {
  return (
    <Button
      type="button"
      variant="ghost"
      className="w-full justify-start gap-3 px-3 text-muted-foreground"
      onClick={() => signOut({ redirectTo: "/login" })}
    >
      <RiLogoutBoxRLine className="h-4 w-4" />
      {t("base.log_out")}
    </Button>
  );
}
