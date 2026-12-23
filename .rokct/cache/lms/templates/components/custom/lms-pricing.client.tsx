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

// The landing page's plan cards. The plans come from the page
// (app/landing/page.tsx prefetches them through app/actions/base/landing.ts
// with the query this SDK registers in the host's plans-query seam -
// landing/lms-plans-query.ts, the tenant's own LMS Plan catalog read as a
// guest through the single platform gateway); with none the section renders
// nothing and gives up its floating-nav stop with it (see `meta` below), so
// no price is ever hard-coded here. Labels and the partner note come from
// LMS_LANDING_CONFIG.pricing. Prices show in the row's own currency (the
// learner catalog is priced in ZAR). Each plan is the app's
// plan card as a flip card (landing/lms-plan-card.tsx): price front, the
// row's feature list and the Choose action on the back.
//
// One plan, by the month or the year, and TICKETS: what is bought once
// (a holiday, a single lesson) is never called a plan (Ray, 2026-12-23).
// The switch moves between the two terms of the plan; the tickets stand
// under it, always on a phone's screen and never behind a swipe. The server
// sends a ticket only while somebody can really buy it, so with none there
// is no word about tickets either.

import React, { useMemo, useState } from "react";

import type { LandingPlan } from "@/app/actions/base/landing";
import { LANDING_CONFIG } from "@/components/custom/landing/landing-config";
import { LMS_LANDING_CONFIG } from "@/components/custom/landing/lms-landing-config";
import { LmsPlanCard } from "@/components/custom/landing/lms-plan-card";

import t from "@/app/lib/i18n";
import { tx } from "@/app/lib/i18n/phrases";
const isYearly = (interval?: string) =>
  ["year", "yearly"].includes((interval ?? "").toLowerCase());

const isMonthly = (interval?: string) =>
  ["month", "monthly"].includes((interval ?? "").toLowerCase());

/** Neither a monthly nor a yearly term: a once-off purchase, priced whole. */
const isOneOff = (interval?: string) =>
  !isYearly(interval) && !isMonthly(interval);

/** "Standard (Legacy) Monthly" -> "Standard": the name shared by a plan's monthly and yearly rows. */
function cleanPlanName(name: unknown): string {
  if (typeof name !== "string" || !name) return "Plan";
  return (
    name
      .replace(/\s*\(.*\)\s*/, "")
      .replace(/[._\-\s]+/g, " ")
      .replace(/\s*(Monthly|Yearly)\s*/i, "")
      .trim() || "Plan"
  );
}

function formatPrice(cost: number, currency?: string): string {
  const code = (currency || "ZAR").toUpperCase();
  try {
    return new Intl.NumberFormat("en-ZA", {
      style: "currency",
      currency: code,
      maximumFractionDigits: Number.isInteger(cost) ? 0 : 2,
    }).format(cost);
  } catch {
    return `${code} ${cost}`;
  }
}

export function LmsPricing({
  id,
  plans,
}: {
  id?: string;
  plans: LandingPlan[];
}) {
  const config = LMS_LANDING_CONFIG.pricing;
  const [isAnnual, setIsAnnual] = useState(false);

  const hasYearly = useMemo(
    () => plans.some((plan) => isYearly(plan.billing_interval)),
    [plans],
  );

  const [displayedPlans, tickets] = useMemo(() => {
    const byCost = [...plans].sort((a, b) => (a.cost || 0) - (b.cost || 0));
    return [
      byCost.filter(
        (plan) =>
          !isOneOff(plan.billing_interval) &&
          (!hasYearly || isYearly(plan.billing_interval) === isAnnual),
      ),
      byCost.filter((plan) => isOneOff(plan.billing_interval)),
    ];
  }, [plans, hasYearly, isAnnual]);

  // The same test as showsPricing() in ./lms-pricing.tsx, the pure rule
  // `meta.renders` asks there so the host drops the section and its nav
  // stop together; repeated inline so this client half imports nothing
  // from its entry (the compiler narrows `config` on the test, too).
  if (!config || plans.length === 0) return null;
  const { labels } = config;

  const buttonLabel = (plan: LandingPlan, baseName: string) =>
    plan.is_free_plan || plan.cost === 0
      ? labels.joinFree
      : isOneOff(plan.billing_interval)
        ? labels.buyTicket
        : plan.trial_period_days && plan.trial_period_days > 0
          ? labels.daysFree(plan.trial_period_days)
          : labels.select(baseName);

  /** One card stands in the middle; two or three share the row. */
  const cards = (shown: LandingPlan[]) => (
    <div className="grid grid-cols-1 items-stretch justify-center gap-4 md:grid-cols-[repeat(auto-fit,22rem)]">
      {shown.map((plan, index) => {
        const baseName = cleanPlanName(plan.plan_name);
        const isFree = !!plan.is_free_plan || plan.cost === 0;
        const ticket = isOneOff(plan.billing_interval);
        const period = ticket ? labels.onceOff : isYearly(plan.billing_interval) ? labels.perYear : labels.perMonth;
        // Straight in the grid: the flip card takes its height from its cell.
        return (
          <LmsPlanCard
            key={plan.name ?? plan.plan_name}
            plan={plan}
            baseName={baseName}
            price={isFree ? "Free" : formatPrice(plan.cost, plan.currency)}
            period={isFree ? "" : period}
            ctaLabel={buttonLabel(plan, baseName)}
            href={LANDING_CONFIG.planSignupUrl(plan.plan_name)}
            highlighted={!ticket && shown.length > 1 && index === Math.floor(shown.length / 2)}
            ticket={ticket}
          />
        );
      })}
    </div>
  );
      })}
    </div>
  );

  return (
    <section id={id} className="w-full bg-[var(--sc-surface)] py-16 md:py-24">
      <div className="container mx-auto px-4 xl:px-0 max-w-6xl flex flex-col gap-12">
        <div className="flex flex-col items-center text-center gap-5">
          <h2 className="text-[32px] md:text-[48px] font-extrabold leading-[1.1] tracking-tight text-[var(--sc-ink)] text-balance">
            {tx(config.heading)}
          </h2>
          <p className="text-lg md:text-xl font-medium text-[var(--sc-ink-2)] max-w-2xl">
            {tx(config.blurb)}
          </p>
          {hasYearly && (
            <label className="inline-flex items-center gap-3 text-sm font-medium text-[var(--sc-ink-2)] cursor-pointer">
              <span>{t("lms.monthly")}</span>
              <input
                type="checkbox"
                checked={isAnnual}
                onChange={() => setIsAnnual((v) => !v)}
                className="sr-only peer"
              />
              <span className="relative w-10 h-5 rounded-full bg-[var(--sc-stroke)] peer-checked:bg-[var(--sc-primary)] after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:size-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
              <span>{t("lms.yearly")}</span>
            </label>
          )}
        </div>

        {cards(displayedPlans)}

        <p className="text-center text-sm text-[var(--sc-ink-2)]">{tx(config.partnerNote)}</p>

        {tickets.length > 0 && (
          <div className="flex flex-col items-center gap-3 text-center" data-tickets>
            <h3 className="text-[24px] md:text-[32px] font-extrabold tracking-tight text-[var(--sc-ink)]">{tx(labels.tickets)}</h3>
            <p className="max-w-2xl text-[var(--sc-ink-2)]">{tx(labels.ticketsBlurb)}</p>
            <div className="mt-4 w-full">{cards(tickets)}</div>
          </div>
        )}
      </div>
    </section>
  );
}
