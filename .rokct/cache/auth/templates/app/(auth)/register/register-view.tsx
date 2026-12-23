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
// The host shell's middleware, installed by auth_sdk (NextAuth-gated).
"use client";

// The register page's client half (auth_sdk 1.7.0): the account form with
// the home SDK's words and extra fields, then - once the account exists -
// the home SDK's post-account STEPS, run one after another with a progress
// line and a Skip for every step that allows one (the Dart
// RegistrationStepsPage). The server page (./page.tsx) hands the copy and
// the fields down already resolved; the fields' option loaders and the
// steps themselves, being functions, are read here from the same registry.

import {
  Suspense,
  useCallback,
  useEffect,
  useRef,
  useState,
  type ComponentType,
} from "react";
import Link from "next/link";
import { useActionState } from "react";
import { useRouter } from "next/navigation";

import {
  register,
  type ActionState,
} from "@/app/(auth)/actions";
import { withReturnPath } from "@/app/(auth)/return-to";
import { AuthForm } from "@/components/custom/auth-form";
import {
  loadRegisterConfig,
  type RegisterField,
  type RegisterStep,
  type RegisterStepProps,
  type ResolvedRegisterCopy,
} from "@/components/custom/auth/register-registry";
import { SiteShell, SiteShellLogo } from "@/components/custom/site-shell";
import { SubmitButton } from "@/components/custom/submit-button";
import { VerifyEmailStep } from "@/components/custom/verify-email-step";

import t from "@/app/lib/i18n";
export interface RegisterViewProps {
  copy: ResolvedRegisterCopy;
  /** The config's fields without their option loaders (a server component cannot pass functions). */
  fields: RegisterField[];
  /** Whether the config declares post-account steps; they are loaded here when reached. */
  hasSteps: boolean;
  /** Values for `fromQuery` fields, read from the URL by the server page. */
  prefilled: Record<string, string | null>;
  /** The same-site path to land on once the account exists (auth_sdk 1.9.0). */
  next?: string | null;
}

/** Card-shaped placeholder matching the form's box, so the page does not jump. */
function RegisterSkeleton() {
  return (
    <div className="flex flex-col min-h-screen">
      <div className="flex-1 flex flex-col items-center justify-center bg-background p-4">
        <div className="w-full max-w-md space-y-8">
          <div className="flex flex-col items-center text-center">
            <div className="h-9 w-56 rounded-md bg-muted animate-pulse" />
            <div className="mt-3 h-4 w-64 rounded bg-muted animate-pulse" />
          </div>
          <div className="bg-card border border-border rounded-2xl shadow-xl p-8 space-y-4">
            <div className="h-10 w-full rounded-md bg-muted animate-pulse" />
            <div className="h-10 w-full rounded-md bg-muted animate-pulse" />
            <div className="h-10 w-full rounded-lg bg-muted animate-pulse" />
          </div>
        </div>
      </div>
    </div>
  );
}

/** The post-account steps, one at a time. */
function StepRunner({
  steps,
  email,
  siteName,
  onDone,
}: {
  steps: RegisterStep[];
  email: string;
  siteName: string | null;
  onDone: () => void;
}) {
  const [index, setIndex] = useState(0);
  const [Step, setStep] = useState<ComponentType<RegisterStepProps> | null>(null);
  const step = steps[index];

  useEffect(() => {
    if (!step) {
      onDone();
      return;
    }
    let live = true;
    setStep(null);
    step
      .load()
      .then((mod) => {
        if (live) setStep(() => mod.default);
      })
      .catch((error) => {
        console.error(`[auth] register step "${step.id}" failed to load:`, error);
        if (live) setIndex((i) => i + 1);
      });
    return () => {
      live = false;
    };
  }, [step, onDone]);

  if (!step) return null;
  const advance = () => setIndex((i) => i + 1);
  return (
    <div className="bg-card border border-border backdrop-blur-sm rounded-2xl shadow-xl p-8 space-y-6">
      <div className="flex items-center justify-between text-xs text-muted-foreground">
        <span>
          {step.label ?? step.id} · {index + 1}/{steps.length}
        </span>
        {(step.skippable ?? true) && (
          <button
            type="button"
            onClick={advance}
            className="font-semibold text-primary hover:text-primary/80"
          >
            {t("auth.skip")}
          </button>
        )}
      </div>
      {Step ? (
        <Step next={advance} skip={advance} email={email} siteName={siteName} />
      ) : (
        <div className="h-24 w-full rounded-md bg-muted animate-pulse" />
      )}
    </div>
  );
}

function RegisterViewInner({ copy, fields, hasSteps, prefilled, next = null }: RegisterViewProps) {
  const router = useRouter();
  const [email, setEmail] = useState("");
  // Held only until the code step signs the new account in.
  const [password, setPassword] = useState("");
  const [verified, setVerified] = useState(false);
  const [liveFields, setLiveFields] = useState<RegisterField[]>(fields);
  const [steps, setSteps] = useState<RegisterStep[]>([]);
  const [state, formAction] = useActionState<ActionState, FormData>(register, {
    status: "idle",
  });

  // The option loaders and the steps are functions the server page could
  // not hand over; read them from the registry here, once.
  useEffect(() => {
    let live = true;
    loadRegisterConfig().then((config) => {
      if (!live) return;
      if (config.fields.some((f) => f.loadOptions)) setLiveFields(config.fields);
      if (hasSteps) setSteps(config.steps);
    });
    return () => {
      live = false;
    };
  }, [hasSteps]);

  const finish = useCallback(() => (next ? router.replace(next) : router.refresh()), [next, router]);

  // Signed in at once (no emailed code) and nothing left to ask here: go on.
  const signedIn = state?.status === "success" && state.signedIn === true;
  useEffect(() => {
    if (signedIn && !hasSteps) finish();
  }, [signedIn, hasSteps, finish]);

  const handleSubmit = (formData: FormData) => {
    setEmail(((formData.get("email") as string) ?? "").trim());
    setPassword((formData.get("password") as string) ?? "");
    setVerified(false);
    formAction(formData);
  };

  const handleNavigation = (path: string) => {
    router.push(path);
  };

  const needsCode = state?.status === "verify_email" && !verified;
  const payment = state?.status === "payment" ? state.payment : undefined;
  const done = state?.status === "success" || (state?.status === "verify_email" && verified);

  const onVerified = () => {
    setPassword("");
    setVerified(true);
    // With no post-account steps there is nothing left here: go on signed in.
    if (steps.length === 0) finish();
  };

  return (
    <SiteShell
        openLoginPopup={() => handleNavigation(withReturnPath("/login", next))}
        openSignupPopup={() => handleNavigation("/register")}
    >
      {payment && <PaymentHandoff payment={payment} />}

      <div className="flex-1 flex flex-col items-center justify-center bg-background p-4">
        <div className="w-full max-w-md space-y-8">
          <div className="flex flex-col items-center text-center">
            {/*
              The host's own mark, same seam the login page uses:
              components/custom/brand-logo.tsx is in this SDK's manifest
              requires, so each shell shows its own logo with no per-shell
              branching here.
            */}
            <div className="mb-4">
              <SiteShellLogo size={56} />
            </div>
            <h1 className="text-3xl font-bold tracking-tight text-foreground">
              {copy.title}
            </h1>
            <p className="mt-2 text-sm text-muted-foreground">{copy.subtitle}</p>
          </div>

          {needsCode ? (
            <VerifyEmailStep
              email={email}
              password={password}
              siteName={state.siteName ?? null}
              message={state.error}
              onVerified={onVerified}
            />
          ) : done && steps.length > 0 ? (
            <StepRunner
              steps={steps}
              email={email}
              siteName={state?.siteName ?? null}
              onDone={finish}
            />
          ) : done ? (
            <div className="bg-card border border-border backdrop-blur-sm rounded-2xl shadow-xl p-8 text-center text-sm text-muted-foreground">
              {verified ? "Your account is ready." : (state.error ?? "Your account is ready.")}
            </div>
          ) : (
            <div className="bg-card border border-border backdrop-blur-sm rounded-2xl shadow-xl p-8">
              <AuthForm
                action={handleSubmit}
                mode="signup"
                extraFields={liveFields}
                prefilled={prefilled}
              >
                <div className="grid gap-2 pt-2">
                  <SubmitButton className="w-full bg-primary hover:bg-primary/90 text-primary-foreground font-semibold py-2.5 rounded-lg shadow-md transition-all duration-200 ease-in-out transform hover:scale-[1.02]">
                    {copy.cta}
                  </SubmitButton>
                  {copy.terms && (
                    <p className="text-xs text-muted-foreground text-center">
                      {copy.terms.text}{" "}
                      <Link href={copy.terms.href} target="_blank" className="underline hover:text-foreground">
                        {copy.terms.label}
                      </Link>
                      .
                    </p>
                  )}
                  {(state?.status === "failed" || state?.status === "invalid_data") && (
                    <p className="text-red-500 text-sm text-center">
                      {state.error || "Something went wrong."}
                    </p>
                  )}
                  {state?.status === "user_exists" && (
                    <p className="text-red-500 text-sm text-center">
                      {t("auth.user_already_exists")}
                    </p>
                  )}
                </div>
              </AuthForm>

              <div className="mt-6 text-center text-sm">
                <span className="text-muted-foreground">{copy.signInPrompt} </span>
                <Link
                  href={withReturnPath("/login", next)}
                  className="font-semibold text-primary hover:text-primary/80 hover:underline"
                >
                  {copy.signInLabel}
                </Link>
              </div>
            </div>
          )}
        </div>
      </div>
    </SiteShell>
  );
}

export function RegisterView(props: RegisterViewProps) {
  return (
    <Suspense fallback={<RegisterSkeleton />}>
      <RegisterViewInner {...props} />
    </Suspense>
  );
}

/**
 * auth_sdk 1.14.0: a plan paid for before anything is made. Posts the
 * provider's checkout form at once (a plain form post, as hosted checkouts
 * such as PayFast require); the button is there if the browser blocks it.
 */
function PaymentHandoff({ payment }: { payment: { url: string; fields: Record<string, string> } }) {
  const form = useRef<HTMLFormElement>(null);
  useEffect(() => {
    form.current?.submit();
  }, [payment]);
  return (
    <form ref={form} method="POST" action={payment.url} className="flex flex-col items-center gap-3 p-6 text-center">
      {Object.entries(payment.fields).map(([name, value]) => (
        <input key={name} type="hidden" name={name} value={value} />
      ))}
      <p className="text-muted-foreground">{t("auth.taking_you_to_payment")}</p>
      <button type="submit" className="underline">{t("auth.continue_to_payment")}</button>
    </form>
  );
}
