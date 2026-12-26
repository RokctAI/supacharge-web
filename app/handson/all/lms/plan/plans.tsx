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

import { fetchPlans, setRenewalAction } from "@/app/actions/handson/all/lms/plan/actions";
import { currentLocale } from "@/app/lib/i18n";
import { tx } from "@/app/lib/i18n/phrases";
import {
  lastPaidDay,
  planCard,
  readableDay,
  type PaidPlan,
  type PlanStatus,
} from "@/app/services/all/lms/plan-rules";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";

/**
 * The plans of whoever is signed in: their own, and those they pay for. This
 * is where a plan is cancelled on the website. No refund is offered, on
 * purpose: see plan-rules.ts.
 */
export function Plans() {
  const [plans, setPlans] = useState<{ own: PlanStatus | null; paidFor: PaidPlan[] } | null>(null);
  const load = () => fetchPlans().then(setPlans, () => setPlans({ own: null, paidFor: [] }));
  useEffect(() => {
    void load();
  }, []);

  if (!plans) return <Skeleton className="h-32 w-full" />;
  const own = planCard(plans.own, false) === "none" ? null : plans.own;
  return (
    <section className="space-y-4" aria-labelledby="your-plan">
      <h1 id="your-plan" className="text-3xl font-bold">
        {tx("Your plan")}
      </h1>
      {!own && plans.paidFor.length === 0 && <p>{tx("No plan yet. You choose one in the app.")}</p>}
      {own && <PlanCard plan={own} reload={load} />}
      {plans.paidFor.map((plan) => (
        <PlanCard key={plan.student} plan={plan} paid={plan} reload={load} />
      ))}
    </section>
  );
}

function PlanCard({ plan, paid, reload }: { plan: PlanStatus; paid?: PaidPlan; reload: () => Promise<void> }) {
  const [asking, setAsking] = useState(false);
  const [busy, setBusy] = useState(false);
  const kind = planCard(plan, !!paid);
  const next = plan.renewal_date ? readableDay(plan.renewal_date, currentLocale()) : "";
  const last = plan.renewal_date ? readableDay(lastPaidDay(plan.renewal_date), currentLocale()) : "";

  async function set(on: boolean) {
    setBusy(true);
    const done = await setRenewalAction(on, paid?.student).catch(() => false);
    if (done) await reload();
    else toast.error(tx("That didn't work. Please try again."));
    setAsking(false);
    setBusy(false);
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>{paid ? paid.student_name : tx(plan.plan_title ?? "Your plan")}</CardTitle>
        {paid && plan.plan_title && <p className="text-sm text-muted-foreground">{tx(plan.plan_title)}</p>}
      </CardHeader>
      <CardContent className="space-y-4">
        {kind === "none" && <p>{tx("No plan yet. You choose one in the app.")}</p>}
        {kind === "somebody-pays" && (
          <p>
            {plan.partner_first_name} {tx("pays for your plan and can cancel it any time.")}
          </p>
        )}
        {kind === "renews" && (
          <p>
            {tx("The next month starts on")} {next}
            {paid?.amount ? ` (R${paid.amount})` : ""}.
          </p>
        )}
        {kind === "cancelled" && (
          <p>
            {tx("Cancelled. Nothing more is taken, and everything stays open until")} {last}.
          </p>
        )}
        {kind === "runs-out" && (
          <p>
            {tx("Paid until")} {last}. {tx("It ends by itself.")}
          </p>
        )}
        {kind === "ended" && (
          <p>
            {tx("This plan ended on")} {last}.{" "}
            {tx("The lessons in the Library stay open for good. You choose a plan again in the app.")}
          </p>
        )}

        {kind === "renews" && !asking && (
          <>
            <Button variant="outline" onClick={() => setAsking(true)}>
              {tx("Cancel this plan")}
            </Button>
            <p className="text-sm text-muted-foreground">
              {tx("Cancel any time. A month already paid isn't refunded: you use it to its last day.")}
            </p>
          </>
        )}
        {kind === "renews" && asking && (
          <div className="space-y-3 rounded-md border p-4" role="group" aria-label={tx("Cancel this plan")}>
            <p>
              {tx("Nothing more is taken after you cancel. Everything stays open until")} {last},{" "}
              {tx("and the Library stays open for good. The days already paid aren't refunded.")}
            </p>
            <div className="flex flex-wrap gap-2">
              <Button disabled={busy} onClick={() => void set(false)}>
                {tx("Yes, cancel it")}
              </Button>
              <Button variant="outline" disabled={busy} onClick={() => setAsking(false)}>
                {tx("Keep the plan")}
              </Button>
            </div>
          </div>
        )}
        {kind === "cancelled" && (
          <Button variant="outline" disabled={busy} onClick={() => void set(true)}>
            {tx("Carry on with this plan")}
          </Button>
        )}
      </CardContent>
    </Card>
  );
}
