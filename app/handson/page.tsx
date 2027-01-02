/**
 * `/handson`: where auth_sdk sends a person who has just signed in, and where
 * the sidebar's name leads. This shell has one hands-on area, the lessons, so
 * it goes straight there. Host-owned.
 */
import { redirect } from "next/navigation";

import { getPlatformSession } from "@/app/services/base/session";
import { LMS_LANDING_CONFIG } from "@/components/custom/landing/lms-landing-config";
import { routeAllowed, type SdkList } from "@/components/custom/nav/sdk-access";

export default async function HandsOnHome() {
  const home = LMS_LANDING_CONFIG.home.url;
  const session = await getPlatformSession();
  const sdks = (session?.user as { sdks?: SdkList } | undefined)?.sdks;
  // The middleware sends a page the account may not open back here, so
  // redirecting anyway would go round in circles.
  if (routeAllowed(sdks, home)) redirect(home);
  return <p className="p-6 text-muted-foreground">Lessons are not part of this account.</p>;
}
