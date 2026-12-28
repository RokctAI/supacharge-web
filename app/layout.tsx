// Tailwind and the shared token set for every route in this shell.
// base_sdk's landing pulls its own extra sheets on top (the platform
// scrollbar, lms_sdk's theme); this is the one the root layout owns.
import { Toaster } from "sonner";
import "./globals.css";
// The shared platform scrollbar (base_sdk), on every route, not only /landing.
import "./styles/rokct-scroll.css";

import type { Viewport } from "next";
import { buildSiteMetadata } from "@/app/lib/site-metadata";
import { SITE_NAME, SITE_URL } from "@/app/site";
import { loadSiteMetadata } from "@/components/custom/landing/site-metadata";
import { SessionProvider } from "@/components/custom/session-provider";
import { ThemeProvider } from "@/components/custom/theme-provider";
import { getRequestLocale } from "@/app/lib/i18n/server";

// The link preview (title, description, Open Graph and Twitter cards, the
// 1200x630 image) comes from the copy the home SDK registered at
// components/custom/landing/site-metadata.ts, through base_sdk's shell.
// Only host-owned keys are passed as overrides: the canonical origin from
// app/site.ts and the robots directive. No product copy lives here.
export const generateMetadata = () =>
  buildSiteMetadata({
    metadataBase: new URL(SITE_URL),
    robots: {
      index: true,
      follow: true,
    },
  });

export const viewport: Viewport = {
  themeColor: "#0B0B0F",
  // Dark first, but light is reachable through the header's theme toggle, so
  // the UA must not be told this page is dark-only.
  colorScheme: "dark light",
};

// Structured data for search engines: who runs the site and what it is.
// The description is the home SDK's registered copy, not words of our own.
async function structuredData(): Promise<string> {
  const copy = await loadSiteMetadata();
  const graph = [
    {
      "@type": "EducationalOrganization",
      "@id": `${SITE_URL}/#organization`,
      name: SITE_NAME,
      url: SITE_URL,
      logo: `${SITE_URL}/brand-icon?s=192`,
      ...(copy.description ? { description: copy.description } : {}),
      areaServed: "ZA",
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_URL}/#website`,
      name: SITE_NAME,
      url: SITE_URL,
      inLanguage: "en-ZA",
      publisher: { "@id": `${SITE_URL}/#organization` },
    },
  ];
  // `<` is escaped so no copy can close the script tag early.
  return JSON.stringify({
    "@context": "https://schema.org",
    "@graph": graph,
  }).replace(/</g, "\\u003c");
}

export default async function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const lang = await getRequestLocale();
  const jsonLd = await structuredData();
  return (
    // suppressHydrationWarning: next-themes writes the theme class onto <html>
    // in a blocking script before hydration, so the server markup and the
    // first client render differ here by design.
    <html lang={lang} suppressHydrationWarning>
      <body
        // The ground is painted by globals.css's `body { @apply bg-background
        // text-foreground }` — NOT by an inline colour. The inline
        // `background: #0B0B0F` that used to live here won over every
        // `bg-background` beneath it, which is why the composed auth card
        // rendered its light palette on a permanently black page.
        style={{
          margin: 0,
          minHeight: "100dvh",
          // System font stack only: no webfont is fetched at build or run time,
          // so this page has no external dependency to fail on.
          fontFamily:
            'system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif',
          WebkitFontSmoothing: "antialiased",
        }}
      >
        <ThemeProvider
          attribute="class"
          defaultTheme="dark"
          enableSystem={false}
          disableTransitionOnChange
        >
          <SessionProvider>{children}</SessionProvider>
          {/* What a page says back: a wrong password, a saved form. */}
          <Toaster position="top-center" theme="system" richColors />
        </ThemeProvider>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: jsonLd }}
        />
      </body>
    </html>
  );
}
