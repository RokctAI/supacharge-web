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

// The email code step, shown by the register page once an account is made
// and by the login when a right password meets an account whose code was
// never entered (somebody closed the page, or the code ran out), so a
// sign-up can always be finished.

import { useState, type FormEvent } from "react";

import { resendRegistrationCode, verifyRegistrationEmail } from "@/app/(auth)/actions";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

import t from "@/app/lib/i18n";
/**
 * The email code step: the site emailed a 6-digit code on sign-up and will
 * not sign the account in until it is entered (api.user.login answers 403
 * "Account not verified"). Checks the code, signs in, then hands back.
 */
export function VerifyEmailStep({
  email,
  password,
  siteName,
  message,
  bare = false,
  onVerified,
}: {
  email: string;
  password: string;
  siteName: string | null;
  message?: string;
  /** Without a card of its own, for a page that already draws one. */
  bare?: boolean;
  onVerified: () => void;
}) {
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setBusy(true);
    setError(null);
    setNotice(null);
    const result = await verifyRegistrationEmail({ email, password, code, siteName });
    setBusy(false);
    if (result.status === "success") onVerified();
    else setError(result.error ?? "Could not verify the code.");
  };

  const resend = async () => {
    setBusy(true);
    setError(null);
    setNotice(null);
    const result = await resendRegistrationCode({ email, siteName });
    setBusy(false);
    if (result.status === "success") setNotice("A new code is on its way.");
    else setError(result.error ?? "Could not send a new code.");
  };

  return (
    <form
      onSubmit={submit}
      className={
        bare ? "space-y-4" : "bg-card border border-border backdrop-blur-sm rounded-2xl shadow-xl p-8 space-y-4"
      }
    >
      <p className="text-sm text-muted-foreground text-center">
        {message ?? `We emailed a verification code to ${email}.`} Enter it
        below to finish creating your account. A code works for 10 minutes.
      </p>
      <div className="grid gap-2">
        <Label htmlFor="verification_code">{t("auth.verification_code")}</Label>
        <Input
          id="verification_code"
          name="verification_code"
          inputMode="numeric"
          autoComplete="one-time-code"
          placeholder="123456"
          value={code}
          onChange={(e) => setCode(e.target.value)}
          required
        />
      </div>
      <button
        type="submit"
        disabled={busy || !code.trim()}
        className="w-full bg-primary hover:bg-primary/90 text-primary-foreground font-semibold py-2.5 rounded-lg shadow-md disabled:opacity-60"
      >
        {t("auth.verify_email")}
      </button>
      {error && <p className="text-red-500 text-sm text-center">{error}</p>}
      {notice && <p className="text-muted-foreground text-sm text-center">{notice}</p>}
      <div className="text-center text-sm">
        <button
          type="button"
          onClick={resend}
          disabled={busy}
          className="font-semibold text-primary hover:text-primary/80 disabled:opacity-60"
        >
          {t("auth.resend_code")}
        </button>
      </div>
    </form>
  );
}
