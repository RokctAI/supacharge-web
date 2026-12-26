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
// /partner/accept (queue item 663): a parent or guardian says yes for a
// pupil under 18. The pupil asked on the website or in the app, and the
// server emailed the six numbers this page asks for. A public page: most
// parents have no account yet, and this makes theirs. Dressed as
// /partner/signup, whose styles it uses.

import type { Metadata } from "next";

import "../signup/partner-signup.css";

import { Header } from "@/components/custom/header";
import { SiteCredit } from "@/components/custom/site-credit";
import { LANDING_CONFIG } from "@/components/custom/landing/landing-config";
import { LmsTheme } from "@/components/custom/landing/lms-theme";
import { LMS_ROOT_CLASS } from "@/components/custom/landing/lms-theme-classes";
import { AcceptForm } from "./accept-form";

import { tx } from "@/app/lib/i18n/phrases";

export const metadata: Metadata = {
  title: "Say yes for your child",
  description: "A parent or guardian says yes before a pupil under 18 opens lessons.",
  robots: { index: false },
};

/** What the yes covers. Each line is what the server keeps or does today. */
const WHAT_YOU_AGREE_TO = [
  {
    title: "What we keep",
    text: "Your child's name, email address and date of birth, which lessons they open, how long they watch and how they answer.",
  },
  {
    title: "What you see",
    text: "Their week: lessons attended, how much they took part and their streak.",
  },
  {
    title: "What it costs",
    text: "Nothing. Saying yes doesn't start a plan or a payment.",
  },
  {
    title: "How you stop it",
    text: "Take your yes back on your own page at any time. Their lessons on this website then close.",
  },
] as const;

export default function AcceptPage() {
  return (
    <div className={`${LMS_ROOT_CLASS} ps-root flex min-h-screen flex-col`}>
      <LmsTheme />
      <Header />
      <main className="ps">
        <div className="ps-wrap ps-g">
          <section className="ps-intro" aria-labelledby="ps-title">
            <p className="ps-kick">{tx("For parents and guardians")}</p>
            <h1 id="ps-title" className="ps-h">
              {tx("Say yes for your child")}
            </h1>
            <p className="ps-lede">
              {tx("Your child wants to learn with Supacharge. They are under 18, so their lessons open once you say yes.")}
            </p>
            <section className="ps-next" aria-labelledby="ps-next-title">
              <h2 id="ps-next-title">{tx("What you say yes to")}</h2>
              <ol>
                {WHAT_YOU_AGREE_TO.map((line) => (
                  <li key={line.title}>
                    <strong>{tx(line.title)}</strong>
                    <span>{tx(line.text)}</span>
                  </li>
                ))}
              </ol>
            </section>
          </section>
          <section className="ps-card" aria-labelledby="ps-form-title">
            <h2 id="ps-form-title" className="ps-card-h">
              {tx("Your yes")}
            </h2>
            <p className="ps-card-sub">
              {tx("You need the six numbers we emailed you.")}
            </p>
            <AcceptForm />
          </section>
        </div>
      </main>
      <footer className="ps-foot">
        <div className="ps-wrap ps-foot-in">
          <nav aria-label={tx("Footer")} className="ps-foot-nav">
            <a href="/">{tx("Home")}</a>
            <a href={LANDING_CONFIG.loginUrl}>{tx("Log in")}</a>
            <a href={LANDING_CONFIG.signupUrl}>{tx("Sign up")}</a>
          </nav>
          <SiteCredit as="p" siteName="Supacharge" className="ps-credit" />
        </div>
      </footer>
    </div>
  );
}
