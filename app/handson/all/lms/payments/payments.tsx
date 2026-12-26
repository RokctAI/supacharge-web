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
// ==========================================
// [GENERATED TEMPLATE FILE]
// This file was installed from: lms_sdk
// Feel free to modify and customize this code.
// Note: If you edit this file, the SDK installer will detect your changes
// and automatically skip overwriting it during future upgrades.
// ==========================================

import { useEffect, useState } from "react";
import { toast } from "sonner";

import { fetchPayments, giveBackAction } from "@/app/actions/handson/all/lms/payments/actions";
import { currentLocale } from "@/app/lib/i18n";
import { tx } from "@/app/lib/i18n/phrases";
import type { BackReason, LessonPayment, LessonPayments } from "@/app/services/all/lms/payments";
import { readableDay } from "@/app/services/all/lms/plan-rules";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Skeleton } from "@/components/ui/skeleton";

const REASONS: Record<BackReason, string> = {
  charged_twice: "We charged twice",
  did_not_work: "It didn't work",
};
const rand = (amount: number) => `R${amount.toFixed(2).replace(/\.00$/, "")}`;
const day = (value: string) => readableDay(value.slice(0, 10), currentLocale());

/**
 * Money goes back only by this hand and only for our own fault. There is no
 * button for a parent to ask it back, on purpose (Ray, 2026-12-23: "Yes,
 * like Netflix").
 */
export function Payments() {
  const [found, setFound] = useState<LessonPayments | null | undefined>(undefined);
  const [search, setSearch] = useState("");
  const load = (wanted: string) => {
    setFound(undefined);
    return fetchPayments(wanted).then(setFound, () => setFound(null));
  };
  useEffect(() => {
    void load("");
  }, []);

  return (
    <section className="space-y-4" aria-labelledby="payments">
      <h1 id="payments" className="text-3xl font-bold">
        {tx("Payments")}
      </h1>
      <p className="text-muted-foreground">
        {tx("A payment goes back only when it was our fault. Somebody who cancels keeps the days they paid for instead.")}
      </p>
      <form
        className="flex flex-wrap items-end gap-3"
        onSubmit={(event) => {
          event.preventDefault();
          void load(search);
        }}
      >
        <div className="min-w-60 flex-1 space-y-2">
          <Label htmlFor="payment-search">{tx("Name or email of a parent or pupil")}</Label>
          <Input id="payment-search" maxLength={140} value={search} onChange={(e) => setSearch(e.target.value)} />
        </div>
        <Button type="submit">{tx("Find")}</Button>
      </form>
      {found === undefined && <Skeleton className="h-48 w-full" />}
      {found === null && <p role="alert">{tx("The payments can't be shown. They are only for who runs the school.")}</p>}
      {found?.payments.length === 0 && <p>{tx("No payment found.")}</p>}
      {found?.payments.map((payment) => (
        <PaymentCard
          key={payment.id}
          payment={payment}
          changed={(now) =>
            setFound({ ...found, payments: found.payments.map((p) => (p.id === now.id ? now : p)) })
          }
        />
      ))}
      {found?.more && <p className="text-sm text-muted-foreground">{tx("There are more. Search for a name to find them.")}</p>}
    </section>
  );
}

function PaymentCard({ payment, changed }: { payment: LessonPayment; changed: (now: LessonPayment) => void }) {
  const [asking, setAsking] = useState(false);
  const [reason, setReason] = useState<BackReason | null>(null);
  const [busy, setBusy] = useState(false);

  async function giveBack() {
    if (!reason) return;
    setBusy(true);
    const now = await giveBackAction(payment.id, reason).catch(() => null);
    setBusy(false);
    setAsking(false);
    if (now) changed(now);
    else toast.error(tx("Nothing was given back. Look at the payment again."));
  }

  return (
    <Card>
      <CardHeader className="flex flex-row flex-wrap items-start justify-between gap-2 space-y-0">
        <div>
          <CardTitle>
            {rand(payment.amount)} · {payment.paid_by}
          </CardTitle>
          <p className="break-words text-sm text-muted-foreground">{payment.paid_by_email}</p>
        </div>
        {payment.given_back && <Badge variant="secondary">{tx("Given back")}</Badge>}
      </CardHeader>
      <CardContent className="space-y-4">
        <ul className="space-y-1 text-sm">
          <li>
            {tx("For")} {payment.pupil}, {tx(payment.plan)}
          </li>
          <li>
            {tx("Paid on")} {day(payment.paid_on)}
            {payment.until && `, ${tx("covers until")} ${day(payment.until)}`}
          </li>
          <li>
            {payment.lessons_opened > 0 && payment.last_opened
              ? `${tx("Lessons opened:")} ${payment.lessons_opened}, ${tx("the last on")} ${day(payment.last_opened)}`
              : tx("No lesson opened yet")}
          </li>
          {payment.given_back && (
            <li>
              {rand(payment.given_back.amount)} {tx("went back on")} {day(payment.given_back.on)}:{" "}
              {tx(REASONS[payment.given_back.reason])}
            </li>
          )}
        </ul>
        {!payment.given_back && payment.why_not && (
          <p className="text-sm text-muted-foreground">{tx(payment.why_not)}</p>
        )}
        {!payment.given_back && !payment.why_not && !asking && (
          <Button variant="outline" onClick={() => setAsking(true)}>
            {tx("Give this back")}
          </Button>
        )}
        {asking && (
          <div className="space-y-4 rounded-md border p-4">
            <fieldset className="space-y-2">
              <legend className="text-sm font-medium">{tx("What went wrong?")}</legend>
              {(Object.keys(REASONS) as BackReason[]).map((key) => (
                <label key={key} className="flex items-center gap-2">
                  <input
                    type="radio"
                    name={`reason-${payment.id}`}
                    className="h-4 w-4 accent-primary"
                    checked={reason === key}
                    onChange={() => setReason(key)}
                  />
                  {tx(REASONS[key])}
                </label>
              ))}
            </fieldset>
            <p className="text-sm">
              {tx("The whole payment goes into their Supacharge wallet, and what it paid for ends today. This can't be undone.")}
            </p>
            <div className="flex flex-wrap gap-2">
              <Button disabled={busy || !reason} onClick={() => void giveBack()}>
                {tx("Give back")} {rand(payment.amount)}
              </Button>
              <Button variant="outline" disabled={busy} onClick={() => setAsking(false)}>
                {tx("Leave it")}
              </Button>
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
