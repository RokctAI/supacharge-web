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
import type { LmsNavLink } from "@/app/actions/handson/all/lms/user/actions";

import t from "@/app/lib/i18n";
import { tx } from "@/app/lib/i18n/phrases";

export function QuickLinks({ links }: { links: LmsNavLink[] }) {
  if (links.length === 0) return null;
  return (
    <nav aria-label={t("lms.learning_links")} className="flex flex-wrap gap-3">
      {links.map((link) => (
        <Link
          key={link.href}
          href={link.href}
          className="rounded-lg border px-4 py-3 hover:bg-muted"
        >
          <span className="block font-medium text-foreground">{tx(link.label)}</span>
          <span className="block text-sm text-muted-foreground">
            {tx(link.description)}
          </span>
        </Link>
      ))}
    </nav>
  );
}
