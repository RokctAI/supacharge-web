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

import { useState, type ComponentProps } from "react";

import { acceptForChildAction } from "@/app/actions/handson/all/lms/consent/actions";
import type { AcceptInput } from "@/app/actions/handson/all/lms/consent/types";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { LANDING_CONFIG } from "@/components/custom/landing/landing-config";

import { tx } from "@/app/lib/i18n/phrases";

const EMPTY: AcceptInput = { code: "", first_name: "", last_name: "", email: "", password: "" };

/** The numbers, who the parent is, and their yes. */
export function AcceptForm() {
  const [v, setV] = useState<AcceptInput>(EMPTY);
  const [agreed, setAgreed] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [child, setChild] = useState<string | null>(null);

  if (child !== null) {
    return (
      <div className="ps-done space-y-3" role="status">
        <p className="font-semibold">
          {child ? `${tx("Thank you.")} ${child} ${tx("can open their lessons now.")}` : tx("Thank you. Their lessons are open now.")}
        </p>
        <p className="text-sm text-muted-foreground">
          <a href={LANDING_CONFIG.loginUrl} className="underline">
            {tx("Log in")}
          </a>{" "}
          {tx("with your email and password to see their week.")}
        </p>
      </div>
    );
  }

  const field = (
    name: keyof AcceptInput,
    label: string,
    more: ComponentProps<typeof Input> = {},
    hint?: string,
  ) => (
    <div className="ps-field">
      <Label htmlFor={`accept-${name}`}>{tx(label)}</Label>
      <Input
        id={`accept-${name}`}
        required
        maxLength={140}
        value={v[name]}
        onChange={(event) => setV({ ...v, [name]: event.target.value })}
        aria-describedby={hint ? `accept-${name}-hint` : undefined}
        {...more}
      />
      {hint && (
        <p id={`accept-${name}-hint`} className="ps-hint">
          {tx(hint)}
        </p>
      )}
    </div>
  );

  return (
    <form
      className="ps-form"
      onSubmit={async (event) => {
        event.preventDefault();
        setBusy(true);
        setError(null);
        const result = await acceptForChildAction(v, agreed);
        setBusy(false);
        if (result.success) setChild(result.data.child);
        else setError(result.error);
      }}
    >
      {field("code", "The six numbers", { inputMode: "numeric", autoComplete: "one-time-code", maxLength: 9 })}
      {field("first_name", "Your first name", { autoComplete: "given-name" })}
      {field("last_name", "Your surname", { autoComplete: "family-name" })}
      {field("email", "Your email", { type: "email", autoComplete: "email" })}
      {field(
        "password",
        "Password",
        { type: "password", autoComplete: "current-password", minLength: 8 },
        "New here? Choose one of at least 8 characters. Already have a parent account? Use its password.",
      )}
      <label className="ps-opt">
        <input type="checkbox" required checked={agreed} onChange={(event) => setAgreed(event.target.checked)} />
        <span>
          {tx("I am this child's parent or guardian, and I say yes to what is on this page and to the")}{" "}
          <a href="/legal" target="_blank" className="underline">
            {tx("Terms and Privacy Policy")}
          </a>
          .
        </span>
      </label>
      {error && (
        <p role="alert" className="ps-err">
          {tx(error)}
        </p>
      )}
      <Button type="submit" className="ps-submit w-full" disabled={busy}>
        {busy ? tx("One moment...") : tx("Yes, open their lessons")}
      </Button>
    </form>
  );
}
