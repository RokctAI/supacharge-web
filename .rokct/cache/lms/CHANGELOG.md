# Changelog

## 1.49.0

* One plan, by the month or the year; what is bought once is a ticket (Ray, 2026-12-23: "Unless others can be called something other
  than plan like ticket"). The tickets stand under the plan, no longer behind a swipe and never as "Most popular", and only while
  the server sells them.
* "Your plan" (`/handson/all/lms/plan`), first link on the lessons page for a pupil and a parent: the next payment, cancelling and
  carrying on. The price and the page say it before anybody pays: cancel any time, a month already paid isn't refunded. No refund
  is offered on purpose (Ray, 2026-12-23: "Yes, like Netflix").
* A pupil under 18 whose parent unlinked them reads why everything is closed, that nothing is lost, and how to ask again.
* The pages around a parent's yes read in Afrikaans.
* The "Scroll to top" arrow hides again at the top of a page. It stood on every page all the time, over whatever lay under it.
* The front page and the sponsors' page say only what is built: one alert (a skipped session), the questions before a skip without a
  pass mark, the emailed six numbers, no Practice or knowledge bites until they hold questions. Built by Claude Duet.
* Mathematics in Grades 10 to 12 opens first (Ray, 2026-12-23: "Yes, Maths first"). "Opening soon" says so, and the full page
  offers that alone when the doors open: the other subjects and grades wear "soon", only the Mathematics tutors stand on it, and
  its questions say that the tutors are AI and that a parent says yes first (`lms-maths-first.ts`).
* "My Profile" shows and saves a person's own details through the server's own calls; before, it stayed empty and said "saved"
  for something that wasn't. The certificates tab and the "Bio" line are gone: nothing gives certificates, and nothing kept a bio.
  Built by Claude Duet.
* A subject's reviews and discussions show only once the server opens them (`lms_class_talk`, off until somebody can report and
  take away what is written). Sign-up asks for a parent's yes under 18, and the page follows what the server says of it.

## 1.48.0

* Supacharge.school registers its chat, off until the owner switches it on in the Sticks app (Ray 2026-12-26: "Chat is needed
  for my businesses. Sticks, cortex, Polaris and supacharge", "Yes, build it"). What the Stick may say is what the page says,
  "Opening soon" included. A pupil gives a parent's or guardian's details. Needs base_sdk 1.89.0. Built by Claude Duet.

## 1.46.0

* `/handson/all/lms/help`, for the owner of the school only: which pupil asked for a person, or wrote about danger, in a live
  lesson's chat, what they wrote, and "I've seen to it". The owner's email opens it (agent queue item 1045; Ray, 2026-12-26:
  "Yes, email me"). Needs replay's server part 0.3.0. Built by Claude Duet.

## 1.44.5

* A partner who signs up on the website is counted by their own address, not by the website's for everybody together
  (agent queue item 708). Built by Claude Duet.

## 1.44.4

* When a child was linked reads on the reader's own clock, not two hours early. Uses base_sdk 1.84.0's `storedMoment`, so base goes first (queue item 550). Built by Claude Duet.

## 1.44.3

* While it says "Opening soon", nobody signs up by typing the address either: `/register` goes to the log-in page, which
  shows no "Create an account" or "Sign up", and `/partner/signup` goes to the front page.

## 1.44.2

* Supacharge's front page says "Opening soon" (agent queue item 662; Ray, 2026-12-23: "Yes" to the pages): no prices, apps,
  tutors by name, sign-up or log-in, Grades 10 to 12 only, and it says that the tutors are AI. All of it in one new file,
  `lms-opening-soon.ts`; the full page comes back when its `OPENING_SOON` is set to false.
* The five made-up reviews and "Trusted by learners" are gone for good. The links at the foot work from every page.
* The foot no longer names a version, so this part fits base_sdk before and after it took that away (queue item 836).

## 1.44.1

* The site credit's heart is base's red breathing heart (Ray, 2026-12-08: all sites use base's Built with ♥ by CORTEX). The footer no longer passes its own heartClassName or tints the heart. Needs base_sdk >= 1.72.0.

## 1.44.0

- Landing copy translates to Afrikaans through tx() and the lms.json phrase book (machine-drafted, needs a fluent skim). Needs base_sdk >= 1.66.0.

## 1.43.1

* style: landing sections rise and fade in as they scroll into view (CSS
  scroll-driven, no JS, off under reduced motion).

## 1.43.0

* feat(i18n): 107 hardcoded screen labels, headings, buttons,
  placeholders and empty-state lines in 21 files now go through
  `t("lms.<key>")` from `@/app/lib/i18n`. The copy ships in
  `app/lib/i18n/sdk/lms.json` (English and Afrikaans), which the host's
  compose step registers (RokctAI_frontend#229).

## 1.42.3

* style: milestone dots and floating nav animate named properties with ease-out and honour reduced motion (Ray, 2026-11-14). Style only.

## 1.42.2

* **/partner/signup redesigned** to match the rest of supacharge.school
  (Ray: "need redesign"). `LmsTheme` and base's `Header` as the landing
  draws them; a hero that explains what a partner is; a short benefits
  row (open a seat, follow progress, reports built for sponsors - the
  landing's own claims); the form in a card with grouped fields (About
  you, Your sign-in, How you'd like to help), hints, inline validation
  once a field is left, selectable option tiles and the orange primary
  button; a "What happens next" list; a slim footer with no wordmark.
  `app/partner/signup/partner-signup.css` is scoped to `.ps-root` and
  uses lms-theme.css's tokens, light and dark, down to 390px.
* `LMS_LANDING_VERSION` goes to 1.42.2.
* Presentation only: the fields, ids, names, limits, `partnerSignupAction`
  and the submit behaviour are unchanged.

## 1.42.1

* The Back to top line arrow is smaller and lighter (Ray: "make the
  scroll-to-top button smaller and lighter"). A 2px line (was 4px) into a
  14x8 point (was 28x14), an 18px tail and 6px neck (were 30/12), a softer
  halo (2px, 60% of `--sc-surface`), and 80% opacity at rest, full on hover
  and focus. The label is 11px at weight 700 (was 13px at 900). Still every
  colour from Supacharge's tokens, so it reads on the light and dark sets.
  `LMS_LANDING_VERSION` goes to 1.42.1.
* test: `tests/test_back_to_top_style.py` holds the lighter sizes.

## 1.42.0

* **Supacharge login and register.** Ray: every app shell gets its own
  design for register and login (the pattern hosting_sdk 1.21.0 set for
  Cortex). lms_sdk, the home SDK, installs its own
  `components/custom/site-shell.tsx` over auth_sdk's default (auth_sdk >=
  1.12.0's SiteShell seam): login, register and forgot-password mount
  `LmsTheme` (orange on near-black, dark by default, light when picked;
  Montserrat and Inter), draw base's header as the landing does, set a
  brand panel beside the card and end with a footer carrying the
  Supacharge wordmark. The mark above the card is `LmsWordmark`.
* `components/custom/supacharge-auth/` holds the panel copy (only the
  landing's own claims: two teaching styles, the CAPS plan, the linked
  partner) and its scoped CSS, which maps the card's shadcn tokens to the
  landing palette, light and dark. Presentation only: auth_sdk's views,
  actions and fields are untouched.
* `LMS_LANDING_VERSION` goes to 1.42.0. Tests: `tests/test_supacharge_auth.py`.
* The card's heading reads `PLATFORM_NAME` (supacharge-web: "supacharge.school",
  which auth_sdk folds to "Supacharge"); supacharge-web sets the display
  name in its own PR.

## 1.41.0

* The flip card moves to base_sdk (Ray, 2026-10-31: the studio portfolio
  card flips "exactly like the Supacharge tutor card", so the card is
  shared). base_sdk >= 1.58.0 installs `components/custom/flip-card.tsx`
  (`FlipCard`); `landing/lms-flip-card.tsx` keeps its exports
  (`LmsFlipCard`, `stopFlip`, `useMediaQuery`) and re-exports base's,
  passing the Supacharge focus ring (`LMS_FLIP_RING`). The tutor and plan
  cards, the deck and the tutors section import it as before and turn
  exactly as they did.
* The base_sdk floor moves to 1.58.0 (`requires` lists
  `components/custom/flip-card.tsx`). `LMS_LANDING_VERSION` goes to
  1.41.0. 1.40.0 is the line-arrow Back to top (agent#564), kept as it is.
* test: `tests/test_flip_card_shared.py`.

## 1.40.0

* Supacharge's own Back to top button (Ray, 2026-10-31: the button must
  not look the same on every site; base_sdk supplies only the mechanism
  and each home SDK sets its own style). New
  `components/custom/landing/lms-back-to-top.ts` registers a
  `BackToTopConfig` at base_sdk 1.56.0's
  `// @rokct-sdk-back-to-top-style-start` marker
  (`components/custom/landing/back-to-top-style.ts`), so the landing's
  framed button and the root button on every other route read it.
* The style is Supacharge's: a line arrow (Ray, 2026-10-31: "I want a
  line arrow. It start at bottom get cut, text in, text end line continue
  a bit then the point."; "If it's line it can be bold is fine"). Read
  bottom to top, a bold 4px line starts at the bottom, breaks for the
  label SCROLL TO TOP (reading upward in the gap), resumes for a short
  run and ends in a solid 28x14 point, with nothing behind any of it.
  The config is base's text-arrow (head over label); the new
  `components/custom/landing/lms-back-to-top.css`, imported by the style
  module, adds the two line segments as the button's `::before` and
  `::after` and enlarges the head, so base_sdk needs no change.
* It takes the landing's tokens: `--sc-primary` for the ink (the lines,
  the point and the words are all `currentColor`), `--sc-star` on hover,
  `--sc-font-brand` (Montserrat) at 900 in capitals tracked 0.14em, a
  halo of `--sc-surface`, and a springy 280ms
  `cubic-bezier(0.34, 1.56, 0.64, 1)` for the fade and the hover
  (motion-safe only). Outside `.sc-landing` each value falls back to
  base's shadcn token.
* The wording is the config's `label`, so a site changes it in
  `data/theme.json` (`{ "backToTop": { "label": "Back to top" } }`)
  without an SDK change.
* `requires` gains `components/custom/landing/back-to-top-style.ts` and
  `back-to-top.ts` (base_sdk >= 1.56.0). `LMS_LANDING_VERSION` goes to
  1.40.0.
* test: `tests/test_back_to_top_style.py`.

## 1.39.1

* The landing's fonts are bundled with the SDK and load through
  `next/font/local`, so building the shell no longer downloads anything
  from Google Fonts. supacharge-web main 6449cbd failed its Vercel build
  twice with `next/font/google queries have exactly one entry`: Google
  answered with `fonts.gstatic.com/l/font?kit=...` URLs, which Turbopack's
  `next/font/google` loader cannot resolve.
* `landing/fonts/lms/` holds Inter (weights 400 to 800) and Montserrat
  (700 to 900, upright and italic) as woff2, with `OFL.txt` (SIL Open Font
  License 1.1). They are the google/fonts sources (the versions Google
  serves) cut to the latin and latin-ext characters, and they draw the same
  glyphs. Cyrillic, greek and vietnamese text, which Google's extra faces
  covered, now draws in the fallback. `lms-fonts.ts` keeps `lmsSans` and `lmsBrand`, the
  `--sc-font-inter` and `--sc-font-montserrat` variables, `display: swap`
  and the metric-matched Arial fallback, so the landing looks the same.
  `LMS_LANDING_VERSION` goes to 1.39.1. No base_sdk floor moves.

## 1.39.0

* The AppGallery badge shows only when the latest Supacharge release has a
  separate Huawei build (Ray, 2026-10-31). There is no Huawei build yet,
  and until now the badge served the Android build. The Huawei entry links
  to `/download/huawei`, which resolves the release's
  `app-huawei-v<version>` file; without it the route goes to the releases
  page like any other miss, never to the Android build. The Android
  pattern (`^app-v\d`) does not match the Huawei file.
* Every download badge follows the same rule: the hero badges, the
  header's app cards, the footer's download buttons and the lesson
  prompt show a platform only while the latest release carries its file
  (`availablePlatforms(release)` in `app/download/[platform]/resolve.ts`,
  read through `landing/lms-available-apps.ts`). They reuse the download
  route's release fetch, now in `app/download/[platform]/latest-release.ts`
  with the same ten-minute revalidation. A failed fetch hides every direct
  download. A store listing (`storeUrl`) is not a release file and stays.
* The kids mode tab and the "Your day, sorted." Grades R to 3 rectangle
  stay in the normal look until the visitor sees the butterfly land on
  them (Ray, 2026-10-31: "there is a butterfly in landing that lands on a
  button and rectangle, those need to be normal until it lands on them").
  1.37.11 switched them on a timer from page load, so a rectangle below
  the fold was already in kids mode when the visitor scrolled to it. The
  switch now follows the butterfly's animation while the rectangle is on
  screen and happens at touchdown (`landing/lms-kids-butterfly-landing.ts`).
  With reduced motion there is no butterfly and they are in kids mode from
  the start, as before.
## 1.38.0

* The footer ends with the site credit, `© <year> Supacharge · Built with
  ♥ by ROKCT` (Ray, 2026-10-31: "all site will be copyright sitename then
  built with love (as heart) by ROKCT"), instead of "© Copyright <year> -
  ROKCT INTELLIGENCE (PTY) LTD". base_sdk 1.54.0's footer row draws it in
  its own type; `LMS_FOOTER_CHROME` drops `copyrightHolder`, so the row
  names the host's `PLATFORM_NAME`. The base_sdk floor for
  `footer-chrome.tsx` and `footer-chrome-config.ts` is 1.54.0.

## 1.37.12

* The tutor_001 acknowledgement and signoff clips leave `public/team` and `team-assets.ts`. Only the baked tutor-card samples (tutor_001 to tutor_003) are vendored now; every other voice clip downloads per grade from the backend.

## 1.37.11

* The Grades R to 3 tab and the "Your day, sorted." Grades R to 3
  rectangle start in the normal look. When the butterfly first lands on
  one, it turns into kids mode and stays that way (Ray, 2026-10-17: "they
  should be normal then when a butterfly lands on them they become kids
  mode and stay kids mode"). With reduced motion they are in kids mode
  from the start.

## 1.37.10

* Landing, partners section (Ray, 2026-10-17: "Sponsors and partners need
  to stand out its where we asking for money"): the Become a Sponsor or
  Partner card is the brand orange in both modes, with a warm glow and
  shadow, a large faint heart behind the copy, a bigger heading, a white
  Sponsors and partners pill and white glass tiles for the three ways to
  give. The Become a partner button is white with a hand-heart icon and a
  gentle pulse, still the same-site /partner/signup link
  (`lms-partners-section.tsx`, `.sc-sponsor-*` in `landing/lms-theme.css`).
  The pulse stops under prefers-reduced-motion.

## 1.37.8

* Installs `landing/lms-kids-butterfly.tsx`. 1.37.7 added the butterfly and
  its two importers but no install entry in `manifest.json`, so a composed
  app failed to build ("Module not found:
  @/components/custom/landing/lms-kids-butterfly"). A new test fails when
  any file under `templates/` has no install entry.

## 1.37.7

* Landing, kids mode rectangles (Ray, 2026-10-16: "on those tabs its
  possible to have a bird or a butterfly to come and rest on it then fly
  away?"): a small butterfly flies in, rests on the top edge of the Grades
  R to 3 tab for about five seconds and flies off, every 14 seconds. It is
  drawn from the side like a cartoon bird, standing on the edge, with big
  monarch wings (orange and yellow, ink edges and veins, white spots) that
  beat in flight and slowly open and close while it rests (Ray,
  2026-10-17: "i should be seeing it from the sides like a twitter
  bird"). The
  Grades R to 3 rectangle on the "Your day, sorted." Subjects card gets one
  half a cycle later (`landing/lms-kids-butterfly.tsx`,
  `.sc-kids-butterfly` in `landing/lms-theme.css`). Inline SVG and CSS, no
  image; decorative (aria-hidden, no pointer events) and hidden under
  prefers-reduced-motion.

## 1.37.6

* Landing, Grades R to 3 tab (Ray, 2026-10-16: "in landing tab for grade
  R-3 need to loose soon", "that tab is the only change", "cards will have
  soon"): the kids mode tab no longer draws the soon badge
  (`landing/lms-grade-tabs.tsx`). Nothing else moves: the phase keeps its
  badge in the config, and the subject cards keep their "Coming soon" pills.
* Landing, "Your day, sorted." (Ray, 2026-10-16: "also at Your day, sorted.
  grade r-3 rectangle loses soon and gain kids mode colors"): the Subjects
  feature card's Grades R to 3 rectangle draws no soon badge and wears the
  kids palette, as its tab does (`lms-features-section.tsx`,
  `.sc-feature-phase-kids` in `landing/lms-theme.css`). Grades 4 to 6 keeps
  its pill.
* Landing, partners section (Ray, 2026-10-16: "i think one button is
  needed"): with the sponsor card drawn, its "Become a partner" button
  (/partner/signup) is the section's only button. The "Link a student in
  seconds" CTA under it went to the student signup (/register); a partner
  links a student with the pairing code after signing up. A config with no
  `join` card still draws the CTA (`lms-partners-section.tsx`).

## 1.37.5

* Landing subjects, Grades R to 3 (Ray, 2026-10-16: "below that subject
  card section if grade R-3 is selected a kind of your day, sorted section
  should show in kids mode but not talking to kids but parents"). Under the
  kids cards the panel draws "Their day, sorted." (`kidsMode.day`, new
  `KidsDay`; `KidsDaySection` in lms-subjects-section.client.tsx): six
  numbered kids cards to parents, each naming only what the app ships for
  a Grade R-3 child (sources in the config comment). The step number sits
  on the card's tile colour (`.sc-kids-step`) and bobs with the tiles; the
  cards pop in after the subject cards; nothing moves under
  prefers-reduced-motion.

## 1.37.4

* Landing subjects and tutors, the Grades R to 3 tab (Ray, 2026-10-16:
  "that tab I click to switch to that grade R-3 should be in kids mode
  colors"). A tab with `kidsMode` (GradeTab, new optional field; a Phase
  brings its own, gradeFilterTabs copies it to the tutors filter of that
  phase) adds `.sc-phase-tab-kids`: the kids card's cream fill, ink text
  and a yellow tile edge, filled with the yellow tile when selected.
* Kids mode cards move (Ray, 2026-10-16: "elements of the kids mode cards
  should be animating or reactive"): each card pops in when its tab opens,
  one after another (`--sc-kids-i`); the six tiles bob in a slow wave and
  hop while the card is hovered or pressed; a hovered card lifts and tips
  on a springy curve and a pressed one squishes; the "Coming soon" pill
  breathes. CSS only, all off under prefers-reduced-motion.

## 1.37.3

* Landing subjects, Foundation Phase tab (Ray, 2026-10-16: "supacharge web
  is showing 2", then "i think show all but if we add soon will it change
  on its own when lessons for the third is available?"). The Grades R to 3
  kids mode tab names all four CAPS Foundation Phase subjects:
  Mathematics, English Home Language, Life Skills, and English First
  Additional Language, marked "Grades 1 to 3" (CAPS has no FAL in Grade
  R). Each R-3 subject carries `key`, its pack subject id in the app's
  `lms/dart/templates/assets/r3_packs` (`maths`, `english_home_language`,
  `life_skills`, `english_first_additional_language`).
* A kids card whose subject has no lessons in the app wears a second pill,
  "Coming soon" (`kidsMode.soonLabel`, on the blue tile,
  `.sc-kids-badge-upcoming`). The pill is never set by hand:
  `kidsSubjectSoon(subject.key, R3_SUBJECTS_WITH_PACKS)` in
  `lms-subjects-section.client.tsx` reads the new generated
  `components/custom/landing/lms-r3-availability.ts`, which
  `scripts/gen_r3_availability.py` writes from `r3_packs/index.json`. Today
  Mathematics and English Home Language have packs (Grade R, Term 1) and
  keep their skills lines; Life Skills and FAL show the pill and no skills
  line. `TestR3Availability` fails while the generated file disagrees with
  the index, so the change that adds Life Skills packs must rerun the
  script, and the pill comes off by itself. A kids card also shows the
  subject's grades when it is not the whole phase.

## 1.37.2

* Landing hero (Ray, 2026-10-16: "too much space gaps. the milestone
  rectable need to come close to the brandname and it needs to collapse to
  a pilll or a circle with a lightning icon. this collapse and expand need
  to keep animating but taking longer"). `landing/lms-theme.css` cuts base
  hero frame's spacing from outside, through the `#hero` element order the
  other hero rules use: the section's top padding (`pt-16` to 0.75rem, 1rem
  from 768px), the brand row's top margin (`mt-16 md:mt-24` to 0) and its
  bottom margin (6.7rem to 0.75rem, 1.25rem from 768px), the headline's
  `mb-12` (to 0) and the trust line's `mt-10` (to 1.75rem, 2.25rem from
  768px). The milestone banner (`lms-milestone-section.tsx`, still order
  -0.5, before the hero) now sits about 18px above the wordmark.
* The banner leads with a lightning bolt (`RiFlashlightFill`) and loops
  on its own, in CSS only (the entry stays a server component): the
  rectangle held 6s, folding over 1.2s into a 36px circle that shows only
  the bolt, held 3s, opening over 1.2s (`sc-milestone-cycle-box` and
  `sc-milestone-cycle-text`, 11.4s). The words fold through a one-column
  grid (`1fr` to `0fr`), so no width is guessed; they are clipped, never
  `display: none`, so the link's name is the whole text in both states.
  Reduced motion, a pointer over it or keyboard focus on it hold it open.
  Below 768px the "Supacharge milestone" label is read but not drawn, and
  the line is 13px, 11px below 640px and 10.5px below 375px, so it fits a
  360px phone on one line.
* Floating nav: the milestone band at the bottom is a stop, "Milestone"
  (`LMS_MILESTONE_NAV_LABEL`), between Testimonials and Footer; its DOM id
  is still `gse-milestone`, the banner's target. Every other section in
  the landing's flow already had a stop; the footer section is covered by
  base's own "Footer" entry.
* `LMS_LANDING_VERSION` goes to 1.37.2.

## 1.37.1

* Landing subjects: the Grades R to 3 cards are kids mode (Ray,
  2026-10-16: "make the card for grade r-3 in nextjs landing page be kids
  mode"). A phase with the new `kidsMode` (`KidsModeLabels`: `badge`,
  `tutorLabel`) draws `KidsSubjectCard` in
  `lms-subjects-section.client.tsx` instead of the plain `sc-card`: the
  Grades R-3 library's fixed cream palette from the app (lms/dart
  `r3_session_page.dart` kR3Background `#FFF8E7`, `r3_picture.dart`
  kR3Ink `#1F2A44` and the six kR3TileColors), a "Kids mode" pill, a row
  of the six tile colours, and an "AI tutor" row naming Kavitha. New
  `.sc-kids-*` rules in `landing/lms-theme.css`; no theme rule touches
  them, so the cards stay light on the dark site theme. Every word clears
  WCAG AA on the cream (ink 13.5:1, secondary 6.8:1, pill 11:1). Other
  phases' cards are unchanged.
* The Foundation Phase text says what the app does today: an AI tutor,
  Kavitha (pre-recorded, never live, so "one live tutor" goes), game-style
  rounds to tap, count, match and trace, and a profile a parent sets up
  for each child. The skills lines name only what the bundled Grade R Term
  1 packs teach: "Grade R, Term 1: the numbers 1 to 4, and circles,
  squares, triangles, rectangles and hearts" and "Grade R, Term 1: the
  sounds a, v, g, m, j, k and i, and writing each letter".
* `LMS_LANDING_VERSION` goes to 1.37.1.

## 1.37.0

* Landing: a dark "Become a Sponsor or Partner" card under the partner
  cards, after the reference site's dark card: the heading, "Fund a
  learner, sponsor a school programme, or partner with us to expand reach.
  Every contribution opens a seat for a child who needs it.", three short
  ways to give (fund a learner, sponsor a school programme, partner with
  us) and a "Become a partner" button. Config-driven as
  `LMS_LANDING_CONFIG.partners.join` (`PartnersJoinConfig`); the existing
  sponsors note stays. New `.sc-sponsor-card` in `landing/lms-theme.css`
  keeps it dark in both modes.
* The button opens this site's own partner signup page, never WhatsApp, a
  phone number or a wa.me link: new `/partner/signup`
  (`templates/app/partner`, installed at `app/partner`) with name,
  organisation, email, password and a "how you'd like to help" choice. It
  calls `api.lms.partner_signup` through the platform gateway with no
  session (`requireAuth: false`), sending the name, email, password and
  the two optional fields rlms's signup now accepts: `organisation` and
  `help_type` (`fund_learner` / `sponsor_school` / `partner`), which the
  backend validates and stores on a new `LMS Partner Profile`. The app's
  signup sends neither and is unchanged. `requires` adds
  `app/services/base/platform-gateway.ts`.
* `LMS_LANDING_VERSION` goes to 1.37.0.

## 1.36.22

- Landing subjects: the Grades 4 to 6 cards name the tutor duos the roster
  already casts (Mathematics, Natural Sciences and Technology, Social
  Sciences; English Home Language and Life Skills have no duo yet), and the
  Grades R to 3 cards name Kavitha, the kids mode tutor, on a single
  "Tutor" row (Ray, 2026-10-09).

## 1.36.21

* Landing: the milestone banner at the top is a solid rectangle with no
  border (Ray, 2026-10-09): white with black text in dark mode, the
  primary orange with white text in light mode. New `.sc-milestone-banner`
  in `landing/lms-theme.css`, replacing the outlined `sc-chip` on it.
* `LMS_LANDING_VERSION` goes to 1.36.21.

## 1.36.20

* The site no longer says how lessons are made (Ray, 2026-10-09: "the main
  aim is not to expose our tricks"). Removed the "Audio and whiteboard, not
  video" session fact (landing and About), the "Is it video? What about
  data?" FAQ, and "audio and whiteboard" from the site description that
  link previews and search results show. The landing's fact row is two
  columns and the About "How it works" row three.
* Founder cards are off on /about and /team (Ray, 2026-10-09: the GSE
  listing names the founder by his real name, and a card under another
  name reads as a different founder). `LMS_FOUNDER_CARDS_SHOWN = false`
  in `landing/lms-founders.ts`; both pages draw `LMS_SHOWN_FOUNDERS`, so
  the team count drops by one. `LMS_FOUNDERS` is unchanged; set the switch
  to true to bring the cards back.
* `LMS_LANDING_VERSION` goes to 1.36.20.

## 1.36.19

* Link previews: sharing supacharge.school (WhatsApp and anywhere else that
  reads Open Graph) now shows the GSE milestone (Ray, 2026-10-09: "a social
  image that highlight that milestone when i share link on whatsapp").
  New `public/brand/social-milestone.png`, 1200x630 and 84 KB: the band's
  orange, the ink wordmark, "Selected for the 2026 GSE Digital Startup
  Accelerator" and the dark 9th Annual Cohort card, all copy from
  `landing/lms-milestone.ts`. `lms-site-metadata.ts` registers it as
  `ogImage`, so base serves it instead of the generated card.
* `LMS_LANDING_VERSION` goes to 1.36.19.

## 1.36.18

* Landing: the milestone band becomes a slider (Ray, 2026-10-09: "that
  milestone section will auto scroll to left when more milestones are
  added"). `landing/lms-milestone.ts` now holds `LMS_MILESTONES`, newest
  first; `LMS_MILESTONE` is the newest, which the pill and the About strip
  keep reading. With one milestone the band looks exactly as before. With
  two or more, `lms-milestone-carousel.client.tsx` slides them to the left
  every 7 seconds, always leftward, pauses under the pointer and on focus,
  stays still for reduced motion, and shows dots to pick a slide.
* `LMS_LANDING_VERSION` goes to 1.36.18.

## 1.36.17

* Landing: the GSE milestone band moves to the bottom (Ray, 2026-10-09:
  "Banner stay there but the big blocl moves to the bottom"). The pill
  stays right under the nav (`lms-milestone-section.tsx`, order -0.5) and
  now scrolls down to the band. The orange band with the cohort card is
  its own section, `lms-milestone-band-section.tsx` (order 92, after the
  testimonials and before the footer, anchor `#gse-milestone`).
* Landing: the ticker of session-fact titles under the band is removed
  (Ray, 2026-10-09: it "should be out"). He never asked for it, and the
  landing should not spell out how lessons are made.
* `LMS_LANDING_VERSION` goes to 1.36.17.

## 1.36.16

* Landing: a milestone band right under the nav (Ray, 2026-10-08):
  Supacharge was selected for the 2026 GSE Digital Startup Accelerator.
  A pill at the top ("Supacharge milestone · Selected for the 2026 GSE
  Digital Startup Accelerator") links to the band's `#gse-milestone`
  anchor. The band is full-width Supacharge orange (`--sc-primary`): the
  eyebrow, the heading, one line (one of 200 founders selected for the 9th
  annual programme, 8–29 Oct 2026) and an outline pill to the official GSE
  announcement (new tab, `rel="noopener noreferrer"`). On the right a dark
  card gives the cohort facts (9th Annual Cohort; 200 founders selected
  from 30+ countries and markets, as the announcement states). Below the
  band a ticker scrolls the landing's own session-fact titles. Columns
  stack on phones; the band reads the same in light and dark mode. The
  "Read our story" pill is a slot (`LMS_MILESTONE.story`) left empty until
  there is a public blog. New: `landing/lms-milestone.ts` (all the copy)
  and `lms-milestone-section.tsx` (order -0.5, before the hero).
* About: a Programmes strip above the founder section with the badge
  "Selected: 2026 GSE Digital Startup Accelerator" and the announcement
  link. It is a selection into a programme. It is not called an award or
  a partnership, it uses no GSE logo, and it is not in a "trusted by" row.
* `LMS_LANDING_VERSION` goes to 1.36.16.

## 1.36.15

* Schedule: Grades 4 to 7 air at 15:00, 16:30 and 18:00 instead of 17:00,
  18:30 and 20:00 (Ray, 2026-10-04: young learners are home early and sleep
  early). Grades 8 to 12 keep the evening times. The duo clash check now
  compares overlapping session windows, not only equal start times. The
  Senior Phase text gives Grade 7's afternoon times. `LMS_LANDING_VERSION`
  goes to 1.36.15.

## 1.36.14

* Landing: Grades 8 and 9 add Technology on Thursday, their free evening
  (Ray, 2026-10-04), so no Senior Phase grade has a free weekday. Grade 8
  Technology is the Intermediate maths duo (tutor_013/014, now Grades 4 to 6
  and 8 to 9), Grade 9 the Accounting duo (tutor_005/006); 0 double-bookings
  in the generated grid. Lessons are still to come. `LMS_LANDING_VERSION`
  goes to 1.36.14.

## 1.36.13

* Landing: Grade 7 adds Technology and loses its free day (Ray, 2026-10-04).
  Week: Mon Natural Sciences, Tue Social Sciences, Wed Maths, Thu EMS, Fri
  Technology - 0 double-bookings in the generated grid. Grade 7 maths moves
  to the Maths Literacy duo (tutor_011/012, now Grades 7 and 10 to 12); the
  Intermediate maths duo (tutor_013/014) is Grades 4 to 6 only. The Senior
  Phase text marks Technology as still to come. `LMS_LANDING_VERSION` goes to
  1.36.13.

## 1.36.12

* Landing: Grade 7 gets its own host, Yusra (assistant_009), in the hosts
  row under the Senior Phase tab (Ray: each grade has one host). Grade 7
  reuses existing tutor duos, but the host stays one per grade. PROVISIONAL,
  owner review; no portrait yet, so her card shows initials.
  `LMS_LANDING_VERSION` goes to 1.36.12.

## 1.36.11

* Landing: the tutors row casts every tutor (Ray: show them all so the
  missing portraits are visible). Added the Grades 4-6 duos (tutor_013
  to tutor_018) from lms/team/tutors/CAPS/roster.json, with their
  personas' own bios. None has renders yet, so their cards show
  initials. `LMS_LANDING_VERSION` goes to 1.36.11.
* Grade 7 reuses existing tutors (Ray, 2026-10-04: no tutor in two
  classes at once) instead of the eight new tutor_019 to tutor_026, which
  are removed (roster, persona folders, catalog, landing). Grade 7 maths,
  Natural Sciences and Social Sciences go to the Grades 4-6 duos
  (tutor_013/014, 015/016, 017/018) and EMS to the Economics duo
  (tutor_007/008), so those cards now list Grade 7 and show under the
  Senior Phase tab. Grade 7's week moves to Mon NS, Tue SS, Thu EMS,
  Fri Maths (Wednesday free): the Grade 8-12 maths, NS and SS duos are
  on air every weekday. broadcast_schedule.py proves 0 double-bookings,
  pinned by lms/team/scripts/tests/test_broadcast_schedule.py.

## 1.36.10

* Team: the Grades 4-6 session hosts (assistant_006 Naledi,
  assistant_007 Chloe, assistant_008 Asanda) now show their portraits.
  Their source images were rendered locally with the same steps the
  team-asset workflows run (tutor_images.py, then
  sync_team_assets.dart), producing avatar_168, avatar_512 and
  card_1080x1440 webp renders and regenerating team-assets.ts.
  `LMS_LANDING_VERSION` goes to 1.36.10.

## 1.36.9

* Team: /team shows the Supacharge team (Ray, 2026-10-03: the About
  page's "Meet the team" button and the footer's Team link went to an
  empty page). corporate_sdk's /team draws the shell's data/team.json and
  the home SDK's sections for the page; Supacharge had neither, so it
  showed only "No team members have been listed yet." The new
  lms-team-section.tsx registers for the page (`meta.page: "team"`) and
  renders the landing's own tutors section - the tutors and the session
  hosts with their grade tabs and flip cards - and the About page's
  founder card, in the landing's token scope. No new people or copy.
  `LMS_LANDING_VERSION` goes to 1.36.9.
* Team: the title carries the number of cards on the page (Ray,
  2026-10-03: "Team [45]", the number in a rectangle). The section's
  wrapper states `data-team-count` - `teamCardCount()`: the tutors and
  session hosts the tutors section maps plus the founders - and
  corporate_sdk 1.3.0's `/team` title sums it into a badge beside "Team";
  lms-theme.css draws that badge in the primary token. Nothing is
  hard-coded.

## 1.36.8

* About: the page is about Supacharge and the company behind it, not the
  founder (Ray, 2026-10-03: "about is not about the founder. i wanted a
  founder to be there but the page is about the platform or the company
  behind"). In order: the "Access, not capability." header; the platform
  (the site description, the CAPS blurb and the four phases with their
  "soon" badges, read off the landing config); how it works (the sessions
  heading and blurb over four cards - two tutors per subject, doors open
  and close, audio and whiteboard, accountability partners - each in the
  landing's own words); the company (the footer's copyright holder, one
  line, and a link to /team); and the founder card and quote, compacted,
  under a "Founder" eyebrow. The section always renders now. The founder
  test reads the tutors fixture (api.lms.tutors.json) since the
  seeded Dart catalogue moved there. `LMS_LANDING_VERSION` goes to 1.36.8.

## 1.36.7

* About: the founder section now follows the landing's design system
  (Ray, 2026-10-03: the about page was "off, like a junior designer did
  it"). It opens with the landing's section header (sc-eyebrow, the
  32/48px extrabold heading, the ink-2 blurb) in the landing's max-w-6xl
  container, and sets the founder flip card beside an sc-card holding the
  full bio with a Remixicon quote mark and a name line, instead of one
  card pinned to the left of an empty page. The bio stays the Dart
  catalogue's. `LMS_LANDING_VERSION` goes to 1.36.7.

## 1.36.6

* Landing: the tutors row gains its Grades R to 3 tab with a Kavitha card
  (Ray, 2026-10-03: the tab showed no tutor). Kavitha (assistant_005), the
  Grade 9 host, is the kids mode tutor (lms/team/assistants/CAPS/
  roster.json `foundation_phase.tutor`), so she joins `tutors` labelled
  "Grade R-3 tutor", grades 0 to 3, on her existing assistant_005 renders.
  The card's grade badge reads Grade R as "R" ("Grade R-3"). The Grade 4
  to 6 duos (tutor_013 to tutor_018) have no renders yet and are not cast.
  `LMS_LANDING_VERSION` goes to 1.36.6.

## 1.36.5

* Landing: the tutor and session assistant grade filters gain Grades R to
  3 and Grades 4 to 6 (Ray, 2026-10-03: Kavitha, the Grade 9 host, is also
  the kids mode tutor, so "the tutor cards gain a new filter"). Grade R is
  0. `Assistant.recordedGrades` (new, optional) lists grades a host voices
  pre-recorded: Kavitha carries 0 to 3 and shows under Grades R to 3 and 7
  to 9. The PROVISIONAL Grade 4 to 6 hosts (Naledi, Chloe, Asanda) join the
  assistants row. A row draws only the tabs someone in it falls under
  (`rowFilters`), so the tutors row keeps All Grades, 7 to 9 and 10 to 12.
  `LMS_LANDING_VERSION` goes to 1.36.5.

## 1.36.4

* Landing: the Subjects section's Grades R to 3 tab shows a short line of
  skills under each CAPS subject name: Mathematics reads "Arithmetic,
  patterns, shapes, measuring", English Home Language "Reading, writing,
  phonics". `Subject.skills` is new and optional; other phases are
  unchanged. `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.36.4.

## 1.36.3

* Icons move to Remixicon (`.rokct/decision_log.md`, "Icon package
  standard"): every `lucide-react` icon is now the matching
  `@remixicon/react` component and the manifest's deps carry
  `"@remixicon/react": "^4.6.0"` in place of `lucide-react`. Icons only.

## 1.36.2

* Landing: the Subjects card in "Your day, sorted." merges its "Grades 7
  to 9" and "Grades 10 to 12" rows into one "Grades 7 to 12" row, and
  draws the phases on their way first, so the card reads Grades R to 3,
  Grades 4 to 6 (each with the soon pill), then Grades 7 to 12. The
  subjects section's phase tabs are unchanged.

## 1.36.1

* Landing: the grade tabs follow the CAPS phases by subject set (Ray,
  2026-10-02, approving the regrouping of 1.36.0's tabs): "Grades R to 3"
  and "Grades 4 to 6" with the soon pill, "Grades 7 to 9" (selected on
  first paint) and "Grades 10 to 12" live. Grades 4 to 6 is the
  Intermediate Phase - Mathematics, English Home Language, Natural
  Sciences and Technology, Social Sciences, Life Skills, named without
  tutors. Grades 7 to 9 is the Senior Phase with 1.36.0's Grades 8 to 9
  subjects and duos unchanged (the EMS row per grade stays); its text
  says Grades 8 and 9 are live and Grade 7 is on the way, and a small
  "Grade 7" chip with the pill follows the text (`Phase.pending`, a
  `GradesChip`, drawn through `LmsPhaseGrades`; the tab itself carries no
  pill). Technology, Life Orientation and the Grade 7 rows of the old
  "Grades 4 to 7" tab are gone: nothing taken by Grade 7 alone is listed.
* The Subjects feature card's lines are "Grades 7 to 9" and "Grades 10
  to 12"; the "Which subjects and grades?" answer says Grades 8 to 12 are
  live today and names Grade 7, Grades 4 to 6 and Grades R to 3 as on the
  way. The word "soon" is still only the badge value.
* Landing: the tutors section's two rosters, the tutors and the session
  assistants, each have the same grade tabs over them as filters (Ray,
  2026-10-02, approving the tutor and host grade tabs): "All Grades"
  (selected on first paint), "Grades 7 to 9" and "Grades 10 to 12"
  (`tutors.gradeFilters`, `tutors.defaultGradeFilter`). No Grades R to 3
  tab - kids mode has no tutor persona - and no Grades 4 to 6 tab. A tutor
  shows under a phase when the grades they teach meet it (the
  Mathematical Literacy duo under Grades 10 to 12 only, the other ten
  under both); an assistant under the phase of their grade, the new
  `Assistant.grade` (Lerato and Kavitha under Grades 7 to 9; Thandi,
  Bianca and Mandy under Grades 10 to 12); a persona without grades under
  All Grades only. Each row keeps its own selection; no URL state, nothing
  on hover.
* The row of tabs is one component, `landing/lms-grade-tabs.tsx`
  (`LmsGradeTabs`, `nextTabIndex`, `gradeTabIds`): the subjects section's
  client half renders it for its phases and the tutors section's client
  half for each roster's filters - the same buttons, `role="tab"`,
  `aria-selected`, roving tabindex, arrow and Home/End keys and
  `.sc-phase-tab` look. The manifest installs it.
* `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.36.1. No
  base_sdk floor moves.

## 1.36.0

* Landing: the subjects section's grade rectangles are clickable tabs
  (Ray, 2026-10-02: "i think there has to be another for grade R-3 with
  its subjects and make those rectangle clickable with default to grade
  8-9. i also think this section also need another soon with grade 4-7").
  One tab per CAPS phase, in grade order: "Grades R to 3" and "Grades 4
  to 7" with the soon pill, "Grades 8 to 9" and "Grades 10 to 12" live;
  Grades 8 to 9 is selected on first paint. The grid below is the
  selected phase's own subjects - Foundation Phase: Mathematics and
  English Home Language; Grades 4 to 7: Mathematics, English Home
  Language, Natural Sciences and Technology, Social Sciences, Life
  Skills, and Grade 7's Technology, Economic and Management Sciences and
  Life Orientation, named without tutors; Grades 8 to 9: Mathematics,
  Natural Sciences, Social Sciences and Economic and Management Sciences
  (a row per grade: the Economics duo in Grade 8, the Accounting duo in
  Grade 9), with the same duos as Grades 10 to 12; Grades 10 to 12 the
  six FET subjects as before. The fixed "Grades 8 to 12" badge and the
  1.35.2 Foundation Phase card under the grid are gone; their words are
  the tabs' and the selected panel's text.
* The tabs are real buttons (`role="tab"`, `aria-selected`, roving
  tabindex, Left/Right/Home/End) in a new client half,
  `lms-subjects-section.client.tsx`; the entry keeps `meta` and the
  heading. Each tab's only content is the outlined rectangle
  lms-curricula.tsx draws (`LmsPhaseGrades`, now with `outlined` so a
  live phase gets the rectangle without a pill); the selected one is
  filled primary by `.sc-phase-tab[aria-selected="true"] > span` in
  lms-theme.css. Nothing changes on hover.
* Config: `Phase` gains `subjects`, `SubjectsConfig` gains
  `defaultPhase` and loses `grades` and `subjects`, `Subject.tutors` is
  optional and `Subject.grades` notes a subject taken in part of a phase.
  The Subjects feature card's lines are the live grades ("Grades 8 to
  9", "Grades 10 to 12") and its `phases` lines the badged phases; the
  "Which subjects and grades?" answer names all four.
* `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.36.0. No
  base_sdk floor moves.

## 1.35.2

* Landing: Foundation Phase (Grades R to 3) is shown as its own offering,
  marked soon, beside the live Grades 8 to 12. The subjects section puts
  "Grades R to 3" with the soon pill next to the "Grades 8 to 12" badge
  and adds a Foundation Phase card under the subject grid (kids mode: one
  live tutor, game-style rounds in Mathematics and English Home Language,
  one app a parent and child share). The Subjects feature card lists it
  after "Grades 8 to 12", and the "Which subjects and grades?" answer
  names it. The config gains `subjects.phases` (`Phase`, with the same
  `badge` a curriculum carries) and `Feature.phases`; the grades and pill
  are drawn in the outlined span Cambridge uses (`LmsPhaseGrades` in
  lms-curricula.tsx). Grades 4 to 7 are not listed.

## 1.35.1

* Web quiz: checking an answer no longer breaks the type check. When the
  check is refused (no LMS role or invalid input) the page shows an error
  toast instead of passing the refusal object to the answer state.
* Carries the 1.35.0 content (tutors and session hosts for Grades 8-12),
  whose version bump only reached the Dart manifest.

## 1.34.1

Fixes to the 1.33.0 web sections (rlms.api.web_sections, api.course):

* Web quiz: a lesson's questions are now found. Bank items name the
  factory lesson slug; they are joined to the Course Lesson through its
  `session_id` (`<subject>_g<grade>_<topic>_<slug>`), not compared with
  the Course Lesson's hash name. `check_quiz_answer` resolves the lesson
  the same way, and a slug no longer throws "That lesson does not exist."
* Quiz summary: the app's `question_id` and the web's bank `item_id` now
  reduce to one (question, curriculum) key, so a question answered on
  both counts once.
* Discussions no longer return the poster's user id (an email address);
  `owner_name` and `is_mine` remain.
* `api.lms.allowed_subjects(user=...)` reads another user's subjects only
  for a System Manager; everyone else gets their own.
* Removed duplicate `BaseService` imports in the discussions, events and
  reviews services.
* Lesson matching strips a leading `ieb_` from the Course Lesson's
  `session_id`, so IEB-release lessons (`ieb_<caps id>`) join their bank
  items too.

## 1.34.0

* New `/handson/all/lms/children` page: a parent's Grades R-3 child
  profiles on the web. It lists, adds (with the parent's consent), edits
  and removes profiles, and issues the one-time claim code, over the rlms
  commands the app uses (`partner_children`, `partner_add_child`,
  `partner_update_child`, `partner_archive_child`,
  `partner_issue_child_claim_code`). Each child shows this week's progress
  and one line per session from `partner_weekly_report`, keyed by the
  profile's new `student` field (rlms `children._serialize` now returns the
  learner account to the owning parent).
* Not on the web: child mode, the "Who's learning?" picker, and R-3 packs
  and rounds. Per-child billing (R99 a month) is not shown: no endpoint
  exists for it.
* Links to the new pages: a "My Children" sidebar entry (manifest
  integration), and quick links on the LMS dashboard - My Children for any
  LMS user, Instructor only for System Managers, Administrators and LMS
  Instructors (`fetchLmsNavLinks`, a Has Role read via
  `UserService.hasAnyRole`). The host sidebar's entries carry no role, so
  the Instructor link lives on the dashboard, not the sidebar.

## 1.33.0

Ray's ruling: every LMS feature is on the web except lessons themselves
(lesson playback stays app-only). The sections 1.32.1 left on upstream
Frappe-LMS methods now run on rlms.

* Wired to endpoints that already existed:
  * live classes: `EventService.getMyLiveClasses` reads
    `api.replay.get_upcoming_sessions` (the app's schedule source) for the
    learner's `api.lms.allowed_subjects`; `getAdminLiveClasses` reads it
    for all subjects. Listed only: joining is the app's, so no join link.
  * evaluations: the tutor-evaluated homework questions.
    `getUpcomingEvaluations` is the learner's open ones
    (`api.lms.list_homework_questions`), `getAdminEvals` the queue waiting
    on a tutor (`api.lms.homework_pending_requests`, System Manager).
* Wired to new rlms endpoints (`rlms.api.web_sections`):
  * batches (a course's cohort of enrolled learners; rlms has no batch
    doctype): `api.lms.my_batches`, `api.lms.created_batches`.
  * created courses: `api.lms.created_courses` (System Manager).
  * course reviews: `api.lms.course_reviews`, `api.lms.submit_course_review`
    (enrolled learners, one per course).
  * discussions: `api.lms.discussion_topics`,
    `api.lms.create_discussion_topic`, `api.lms.discussion_replies`,
    `api.lms.create_discussion_reply` (enrolled learners and System
    Managers). Replies render as plain text, not HTML.
  * quiz check/summary: the quiz route's id is the lesson;
    `api.lms.quiz_questions` (bank items, answers stripped),
    `api.lms.check_quiz_answer` (graded server-side, recorded as a practice
    attempt), `api.lms.quiz_summary`. An answered question is checked on
    Next, so the summary counts it.
* New `/handson/all/lms/instructor` page: created courses, batches, live
  classes and evaluations waiting. The course page shows the course-wide
  discussion to enrolled learners; the learn sidebar links each lesson's
  quiz; My Batches shows the cohort size and your progress.

## 1.32.2

* `CourseService.getLesson` surfaces the rlms serving gate: when
  `api.lms.get_lesson_session` refuses a lesson it returns the existing
  `LessonAccessDenied` with the server's reason (the lock explained) instead
  of `null`, which the lesson player showed as "Lesson not found". Only the
  missing-lesson throw still maps to `null`. `LessonAccessDenied` moves to
  `courses/types.ts` and stays re-exported from `courses/actions.ts`.
* The kept (unused on the web) `lesson-playback.tsx` renders the shared
  `LmsDownloadAppPrompt` when a lesson carries none of the legacy web bodies
  (`video_url`, `youtube`, `content`, `body`) - which is every rlms lesson,
  since `get_lesson_session` answers a replay `session_id` the app plays
  from downloaded assets. No web replay player exists in the fleet
  (`replay_sdk`'s web page lists upcoming sessions only).
* `getMyCourses` keeps one `get_my_enrollment` per catalog course: rlms has
  no whitelisted key that lists the caller's enrollments.

## 1.32.1

* The LMS web services stop calling upstream Frappe-LMS `lms.lms.api.*`
  methods the fleet does not install, and use the rlms aliases the Dart
  twin already calls:
  * courses: `getAllCourses` reads `api.lms.list_courses`;
    `getCourseDetails` joins the catalog card with
    `api.lms.get_course_content` (chapters) and `api.lms.get_my_enrollment`
    (`is_enrolled`); `getMyCourses` is the catalog kept to courses with an
    enrollment; `getLesson` reads `api.lms.get_lesson_session` (serving gate,
    `session_id`, next lesson) with titles from the course content;
    `saveProgress` calls `api.lms.save_progress`.
  * user: `getStreakInfo` reads `api.lms.my_streak` (`best_streak` maps to
    `longest_streak`); `getUserInfo` is the base session user.
  * Left unchanged pending a product call (no rlms counterpart):
    `get_created_courses`, `get_my_batches`, `get_created_batches`,
    `get_my_live_classes`, `get_admin_live_classes`, `get_admin_evals`,
    `get_upcoming_evals`, discussions, reviews and quiz checks.

## 1.32.0

* The admin marketing calendar carries an ad-performance report: which
  TikTok ads bought against these campaign windows are decaying, and what a
  manager might do about each flag. Reporting only - nothing in this release
  pauses an ad, moves a budget, changes a bid or writes anything back to the
  ad account; every `action` a flag carries is a suggestion a manager takes
  by hand.
  * Backend, pure: `rlms/ad_performance.py` (frappe-free) holds the
    thresholds, the daily-row aggregation, the decay rules, the flag text,
    the `build_report` assembly and the parser for the TikTok Business API
    reporting payload. A trailing window (`RECENT_WINDOW_DAYS`, 7 days) is
    compared against the equal-length window immediately before it, and
    every rule checks a volume floor before it divides:
    `cpa_rising` (+25% watch / +50% act, needs a baseline conversion and
    `MIN_RECENT_SPEND`), `ctr_falling` (-30% watch / -50% act, needs
    `MIN_RECENT_IMPRESSIONS` = 1000), `frequency_high` (2.5 watch / 3.5
    act), `spend_no_conversions` (a measured zero with real money behind
    it) and `stale_data` (the newest stored row older than
    `STALE_DATA_DAYS` = 2), raised once for the report rather than per ad.
    Every division is guarded: a ratio with no denominator is `null` on the
    wire, never 0 and never infinity, and an absent metric stays absent
    instead of reading as zero.
  * Backend, thin: `rlms/api/ad_performance.py` whitelists
    `get_ad_performance` behind `frappe.only_for("System Manager")` (the
    `api/marketing_calendar.py` gate), reads the stored ledger, and owns the
    one outbound call - the `/open_api/v1.3/report/integrated/get/` endpoint
    with an `Access-Token` header and a 30-second timeout, a
    `RequestException` logged and turned into a user-safe failure. The
    credentials are per-site `site_config.json` values read through
    `frappe.conf`: `tiktok_ads_access_token` and `tiktok_ads_advertiser_id`,
    the `marketing_calendar_feed_token` convention. Neither value is ever
    written into code, a fixture or a log line. With either missing,
    `get_ad_performance` answers `connected: false` with no ads and no flags
    and raises nothing, and the ingest is a no-op.
  * Backend, stored: `LMS Ad Performance Daily` (`autoname: "hash"`, the
    `LMS Video Watch Daily` precedent) keeps one row per platform + ad +
    day, upserted so a re-pull corrects the day rather than duplicating it
    and a late-attributed conversion lands where it belongs; the composite
    index is added in the doctype's `on_doctype_update`. Registered in the
    frappe manifest's `fixtures` DocType list.
  * Backend, scheduled: `rlms/tasks.py` gains the thin
    `pull_tiktok_ad_metrics`, registered in the frappe manifest's
    `scheduler_events.cron` (04:30 daily), re-reading the trailing fortnight
    so both windows stay current. Per-item isolation as the digest task has
    it: one unreadable row is logged and skipped, never a reason to lose the
    run. The alias `{app_name}.api.lms.ad_performance` is registered beside
    the calendar's two.
  * Frontend: `lms-ad-performance-rules.ts` (pure, import-free, run under
    node by the tests) carries the wire types mirroring the backend's
    contract, `LABEL_PREFIX = "app.lms.adperf"`, the severity and status
    badge variants, the flag and suggested-action labels, the
    act-before-watch ordering, `FLAG_RENDER_LIMIT` and the locale-free
    percentage, count and money formatters - a `null` figure formats as ""
    and the component draws "no data", never a confident zero.
    `lms-ad-performance.tsx` (a server component, no `"use client"`) draws
    the summary line, the flags with headline, detail and suggested action,
    and a compact per-ad table, every word read through the shell's `t`
    under `app.lms.adperf.*` with the English beside each key;
    `LmsAdPerformanceNotConnected` says plainly that no TikTok ad account is
    connected and names the two configuration keys.
  * Frontend wiring: `app/services/all/lms/ad-performance.ts` calls
    `api.lms.ad_performance` and degrades to `null` (the
    `marketing-calendar.ts` shape), `fetchAdPerformance()` joins
    `fetchMarketingCalendar()` in the calendar actions behind the same
    `verifyLmsRole()` gate, the wire types are re-exported from the
    feature's `types.ts`, and `/admin/calendar` awaits both with
    `Promise.all` and renders the report below the windows - a refused or
    unconfigured ad report can never take the calendar down.
  * Manifest: the two new template files are installed with comments; the
    actions, types and service ride the existing directory mappings. The
    i18n note names the new prefix and `about` names the alias, the
    reporting-only rule and the two configuration keys. `version` and
    `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` go to 1.32.0. The
    `requires` list is unchanged.
* Tests: `lms/frappe/src/tenant/rlms/tests/test_ad_performance.py` (new)
  pins every rule at and either side of its threshold, the volume floors,
  the zero-division guards, the stale-data day count, the not-connected
  path, the upsert-by-day behaviour against a stubbed frappe, and the parser
  against a hand-written payload shaped like the reporting endpoint's
  answer. `lms/nextjs/tests/test_ad_performance_page.py` (new) asserts the
  installs, that the rules module stays import-free, that every label sits
  under the prefix, that the component and page keep their server shape and
  name no credential, and runs the rules under node. The calendar page's
  1.28.0 render test now reads the concurrent `Promise.all` load.

## 1.31.3

* The hero draws no host logo tile beside its wordmark (Ray, 2026-09-11,
  20:39:12Z, verbatim: "login register page, no s, full supacharge without
  .school"). base_sdk 1.46.0 added `HeroConfig.logo?: "tile" | "none"`
  (default `"tile"`): base's `hero-view.tsx` renders the host's
  `<BrandLogo>` - the "s" tile, the host brand-logo - beside the hero
  wordmark unless the copy says `"none"`. The lms hero already fills that
  slot with the traced wordmark (`brand: "stem"`, 1.24.0), so once the host
  file becomes the wordmark the tile showed the mark twice.
  * `lms-hero-copy.ts`: `LMS_HERO_COPY` declares `logo: "none"` after
    `brand: "stem"` - the same choice `lms-header-menu.ts` makes for the
    header's brand. The headline, placeholders, trust line and badges are
    untouched; no brand string is added. Base is not edited.
* The theme and footer sections mark the site frame (Ray, 2026-09-11,
  20:44:16Z, verbatim: "https://supacharge.school/about we have no way to
  get here and its so disconnected to the rest of the site"). base_sdk
  1.47.0 adds `PageSectionMeta.frame?: boolean`: a section marked
  `frame: true` still renders on the landing by its `order`, and base's
  `site-frame.tsx` also draws it around a composed page that sits in the
  frame - corporate_sdk 1.2.0 renders /about, /team and /legal there - a
  negative `order` before the page's content, the rest after it. 1.31.1
  linked those pages; 1.31.3 marks the chrome they sit in.
  * `lms-theme-section.tsx`: `meta` gains `frame: true,` after
    `rootClass: LMS_ROOT_CLASS` (order -2: the tokens and the root class
    wrap the page).
  * `lms-footer-section.tsx`: `meta` gains `frame: true` beside
    `order: 95`, `nav: []` and `anchor: "site-footer"` (the footer closes
    the page). Its markup, links and copy are untouched; no link, colour
    or brand string changes anywhere.
* Manifest: the base_sdk floor for
  `components/custom/landing/page-sections.ts` (for `PageSectionMeta.frame`)
  and for `components/custom/landing/hero-config.ts` (for `HeroConfig.logo`)
  is base_sdk >= 1.47.0, from 1.38.0 and 1.32.0; each note keeps the
  earlier floors under "Before that". The `requires` list is unchanged.
  `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.3.
* Tests: `TestSiteFrameAndHeroLogo` (new) asserts the theme and footer
  metas both carry `frame: true`, the hero copy carries `logo: "none"`,
  the manifest floors both files at base_sdk >= 1.47.0 and this entry
  quotes both rulings. The 1.24.0 theme-meta shape test admits the new
  field and the 1.27.0 floor test reads 1.47.0 with 1.38.0 under
  "Before that".

## 1.31.2

* The footer's copyright row carries base_sdk's Legal link group (Ray,
  2026-09-11, 20:36:37Z, verbatim: "still no legal pages in supa, even
  rokct they still #"). Root cause: `lms-footer-section.tsx` passed
  `LMS_FOOTER_CHROME` (`lms-footer-chrome.ts`) to base's `FooterChromeRow`,
  and that config declares no `links` - the one field base_sdk 1.37.0's
  row draws link groups from (`footer-chrome.tsx`,
  `const groups = (config.links ?? []).filter(...)`) - so no legal link
  ever rendered, whatever the backend published.
  * `lms-footer-section.tsx`: `LmsFooterSection`, a server component (no
    `"use client"`, as since 1.24.0), is now `async`; it awaits base's guest
    read `listPublicTerms()` (`app/actions/base/legal.ts`) and renders
    `<FooterChromeRow config={{ ...LMS_FOOTER_CHROME, links:
    legalFooterLinks(terms) }} />` (`components/custom/landing/legal-links.ts`).
    Titles come from the documents and hrefs are `/legal/<name>`, the pages
    corporate_sdk serves; the group's one word, "Legal", is base's default
    label. With nothing published `legalFooterLinks` answers `[]` and the
    row draws no group (it filters empty groups), so the footer reads
    exactly as 1.31.1 until a document exists: a "Terms and Conditions"
    document on the backend, or - since base_sdk 1.45.0 - a bundled
    `data/legal/<slug>.md` page the same read falls back to. This SDK
    authors no document and bundles none. The read soft-fails to that same
    empty list, never to a failed page.
  * The nav (the section anchors, `About`, `Team`, Sign in, Create an
    account), the wordmark and `LMS_FOOTER_CHROME` itself are untouched;
    the config is spread, never edited.
  * Manifest: `requires` gains `app/actions/base/legal.ts` and
    `components/custom/landing/legal-links.ts`, both installed by base_sdk
    >= 1.37.0; the compose already floors base_sdk at 1.41.0
    (`components/custom/footer-chrome.tsx`), so no base_sdk floor moves.
    `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.2.
  * Tests: `TestFooterLegalLinks` asserts the section imports
    `listPublicTerms` and `legalFooterLinks` from base's paths, awaits the
    list, spreads `LMS_FOOTER_CHROME` and passes `links`, still carries no
    `"use client"`, names no route or title of its own, and that the
    manifest and changelog quote the ruling and declare the two requires.
    The 1.31.1 footer test's literal version pin now reads the manifest's
    version, as the 1.31.0 test does.

## 1.31.1

* The footer shows Ray's traced SVG wordmark alone again, as it did through
  1.30.0 (Ray, 2026-09-11, 20:33:16Z, verbatim:
  "i dont think i told you to add .school to footer"). 1.31.0 drew the
  site name's suffix after the footer's wordmark in the primary colour,
  reading the 07:34:03Z ruling ("also site name the .school get primary
  color in nextjs") as reaching the footer; that ruling covered the site
  name in the header only. The header is untouched: base_sdk 1.41.0's
  suffix span in the header's stem wordmark still reads primary through the
  same `lms-theme.css` rule.
  * `lms-footer-section.tsx`: the suffix span on the
    `data-brand-wordmark="tld"` hook, its `PLATFORM_NAME` / `brandStemOf`
    derivation and the two sizing constants are gone; the wordmark renders
    as `<LmsWordmark height={34} />` alone, the markup 1.30.0 had. No file
    of this SDK carries the hook now. The SVG's own `aria-label`, which
    names the full site name, is `lms-wordmark.tsx`'s (1.21.0) and stays;
    the artwork is untouched.
  * `lms-theme.css`: the rule `.sc-landing [data-brand-wordmark="tld"]` is
    unchanged - it is what colours the header's suffix, the one Ray asked
    for - and its comment now says the header's span is the one element it
    reaches. Base's mechanism is left whole.
  * No base_sdk floor moves. `LMS_LANDING_VERSION` in `lms-footer-chrome.ts`
    goes to 1.31.1; the manifest's `about` and the footer section's install
    note say why.
  * Tests: `TestFooterDownloads` no longer expects a footer suffix; it
    asserts the footer wordmark has no `tld` or suffix node and that
    1.31.1's manifest and changelog quote the ruling.
* The hero headline is the rotating word alone (Ray, 2026-09-11, 20:39:47Z,
  verbatim: `hero drop "with suparcharge"`). `lms-hero-copy.ts` declares
  `headlineSuffix: ""` in place of the `"with Supacharge"` that followed
  every headline word since the hero copy existed; the three words are
  unchanged and each verb stays empty, so no headline string ends with
  "with" and nothing in the `<h1>` names the brand. The hero's wordmark
  slot above the headline - base's `HeroWordmarkSlot`, filled by the copy's
  `brand: "stem"` - is a different element and is untouched: it is what
  keeps ".school" out of the hero (1.24.0), and without it base draws the
  host's full-name branding. Base is not edited.
  * Tests: `TestHeroHeadline` asserts the suffix is empty, that no headline
    word or verb ends with "with", and that the copy requests no brand
    wordmark in the headline (`brand` names the slot only).
* The company pages are linked from the site (Ray, 2026-09-11, 20:44:16Z,
  verbatim: "https://supacharge.school/about we have no way to get here and
  its so disconnected to the rest of the site"). corporate_sdk 1.1.0
  installs `app/about/page.tsx` and `app/team/page.tsx` on the school, and
  lms's founder card fills the about page (1.27.0), but no menu of this SDK
  linked either route: every header entry and every footer link was a
  section anchor on the landing page.
  * `lms-header-menu.ts`: one fixed link, `{ id: "about", label: "About",
    href: "/about" }` (`HeaderMenu.links`, base's own fixed-link shape, the
    one agent_sdk's header menu uses), beside the two anchors, so the bar reads
    `[Explore v]  Pricing  FAQ  About`. A route, not a section id, so it is
    not an anchor base resolves against the live nav and the label is this
    module's own. The groups are unchanged.
  * `lms-landing-config.ts`: `footer.links` gains `About` -> `/about` and
    `Team` -> `/team` after the five section anchors; `lms-footer-section.tsx`
    renders the list as it did. Team is the footer's alone. No other route
    is added: these are the two corporate_sdk 1.1.0 installs.
  * Tests: `TestCompanyLinks` (new) asserts the header's one fixed link is
    About -> /about, the footer's last two links are About and Team, no
    other route href appears in either, and the manifest and this entry
    quote the ruling; `TestHeaderGroups` now expects that one fixed link
    in place of none.

## 1.31.0

* The name's suffix in the primary colour (Ray, 2026-09-11, 07:34:03Z:
  "also site name the .school get primary color in nextjs"). The footer's
  wordmark is `lms-wordmark.tsx`'s traced SVG, which draws the stem only;
  `lms-footer-section.tsx` now draws the text after the stem of the name
  the shell declares - `PLATFORM_NAME` cut by base's `brandStemOf`, the
  one stem rule the header and the hero already fold by, never a
  hard-coded ".school" - right after it, in the brand face (italic, 900,
  `-0.03em`, sized to the trace's x-height), `aria-hidden` because the
  SVG's `aria-label` already says the full name, on the
  `data-brand-wordmark="tld"` hook. Requires base_sdk >= 1.41.0 for
  `components/custom/header.tsx`: 1.41.0 puts the same hook on the suffix
  span of the header's stem wordmark, so one rule reaches both.
  * ONE new rule in `lms-theme.css`, `.sc-landing [data-brand-wordmark="tld"]`,
    beside the header stem rule: `color: var(--sc-primary)` and nothing
    else. Not scoped through `<header>` - the hook is the same on both
    surfaces by design. No `!important`, no hard-coded colour, no brand
    string. The hero stays on `brand: "stem"`; nothing about it moves.
* The footer's download links are platform icon buttons (Ray, 2026-09-11,
  07:34:37Z, verbatim:
  "footer has  download links let them be platform icons buttons").
  The text links the footer nav printed since 1.12.0 are gone
  from `lms-footer-section.tsx` (Sign in and Create an account stay); the
  downloads are declared once on `lms-footer-chrome.ts` as
  `FooterChromeConfig.downloads` (base_sdk 1.41.0) and base's
  `FooterChromeRow` draws them as icon buttons - one `<a>` per entry with
  the store mark and an `aria-label`.
  * `lms-landing-config.ts`: `LandingApp` gains `downloadPlatform` (base's
    `DownloadPlatform`, restated as the local union
    `"ios" | "android" | "huawei" | "macos" | "windows" | "linux" | "web"`
    so the literal still lifts under bare node) and `mark` (a
    `BRAND_MARKS` key, the local union `DownloadMark`). android is
    `"android"` / `googlePlay`, huawei `"huawei"` / `appGallery`, desktop
    `"windows"` / `windows`, ios `"ios"` / `appStore` and still
    `shown: false`. The display `platform` field is untouched.
  * `lms-footer-chrome.ts`: `LMS_FOOTER_DOWNLOADS`, one entry per
    `LMS_SHOWN_APPS` app - `id`, `platform`, `label`, `href` (the store
    listing when `storeUrl` is set, else the `/download` route, as
    `LMS_SHOWN_APPS` resolves it), `external`, `title` (the description),
    `mark` - typed off `FooterChromeConfig["downloads"]` so the entry
    shape is base's own; `LMS_FOOTER_CHROME.downloads` carries it. Reads
    the shown list, never the raw one: a demoted platform has no button.
* The install offer is platform-aware (Ray, 2026-09-11, 07:37:17Z, verbatim:
  "this nextjs has install, it does show on mobile though i havent seen it in desktop i think it installs as pwa but i think it should check the platform and offer app of that platform").
  base_sdk 1.41.0's
  `FooterChromeRow` mounts its `InstallOffer` beside the buttons; it
  reads the same download entries, detects the visitor's platform and
  offers that platform's build, the PWA install when none matches. This
  SDK declares nothing more for it - the entries above are the whole
  input - so nothing else in this SDK changes for it.
* Requires base_sdk >= 1.41.0 for `components/custom/footer-chrome.tsx`
  (the icon buttons and the install offer), for
  `components/custom/landing/footer-chrome-config.ts`
  (`FooterChromeConfig.downloads`; against 1.40.0 the field is a type
  error) and for `components/custom/header.tsx` (the `tld` hook; against
  1.40.0 the header's suffix simply stays in the foreground colour).
  supacharge-web re-pins both after base 1.41.0 and this release merge.
* `tests/test_landing_apps.py` (the suite goes from 134 to 140):
  `TestFooterDownloads` holds that every shown app carries a
  `downloadPlatform` from base's union and a `mark` that is a real
  `BRAND_MARKS` key, with the mapping above; that the footer chrome maps
  the shown list field for field and hands it to the row; that the footer
  section prints no text download link, imports the shown list no more,
  and draws the suffix span - derived, `aria-hidden`, hooked, in the
  primary token and the brand face - after the wordmark; that the `tld`
  rule exists exactly once with the colour and nothing else, so the sheet
  now carries the hook twice; and that the manifest, the changelog and
  `LMS_LANDING_VERSION` say 1.31.0 with the three floors at 1.41.0. The
  footer surface in the shown-list check is now `lms-footer-chrome.ts`.
* Version-only side effects: `manifest.json` 1.30.0 -> 1.31.0.
  `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.0 with it.
  The base_sdk floor for `components/custom/header.tsx` is 1.41.0 since
  1.31.0 (it was 1.40.0 since 1.29.0); `components/custom/footer-chrome.tsx`
  and `components/custom/landing/footer-chrome-config.ts` go from 1.12.0
  to 1.41.0.

## 1.30.0

* Cambridge and its soon pill sit in ONE border-only rectangle with a
  primary-colour border (Ray, 2026-09-10: "i think cambridge and its label
  should be in a border only rectangle to give it distiction."; 2026-09-11:
  "give the border primary color"). The curriculum line, "Built for CAPS,
  IEB and Cambridge", already gave a badged name and its pill one
  non-breaking span in `lms-curricula.tsx`; that span is now the rectangle.
  CAPS and IEB carry no badge, get no span and render exactly as before;
  the pill itself is untouched.
  * `lms-curricula.tsx`: the badged span takes the class
    `sc-curriculum-outlined` and `data-curriculum-outlined=""`; nothing
    else in the markup moves, and the gap between the name and the pill is
    what it was. Base's `MenuLabel` is untouched: the rectangle is lms's
    own markup around it.
  * ONE new rule in `lms-theme.css`, `.sc-curriculum-outlined`, beside
    `.sc-eyebrow`: `border: 1px solid var(--sc-primary)` (the primary
    token `.sc-chip-primary` already draws its edge with, so the border is
    the brand orange in both themes), `border-radius: 10px`,
    `padding: 2px 8px`, `background: transparent`. No fill, no
    `!important`, no hard-coded colour, no brand string.
  * `tests/test_landing_apps.py` (the suite goes from 131 to 134):
    `TestCambridgeOutline` holds that only the badged branch wraps and
    that the wrapper carries the class and the attribute, that the rule
    exists exactly once with the 1px primary-token border, the transparent
    background and the 10px radius, and that the manifest, the changelog
    and `LMS_LANDING_VERSION` say 1.30.0. `TestCurricula`'s markup
    regex admits the attribute.
* Version-only side effects: `manifest.json` 1.29.0 -> 1.30.0.
  `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.30.0 with it.
  No base_sdk floor moves: `components/custom/header.tsx` stays at 1.40.0
  (since 1.29.0) and `components/custom/menu-label.tsx` at 1.14.0.

## 1.29.0

* The header's stem wordmark is drawn in the brand face (Ray, 2026-09-11:
  on supacharge.school the "Supacharge" wordmark was in the right font in
  the hero and in the footer but not in the header). The hero's span is
  painted by `lms-theme.css` through base's `#hero` element order - the
  brand face, italic, 900, `-0.03em` - and the footer's wordmark is
  `lms-wordmark.tsx`'s traced SVG, which carries the face in its paths;
  the header's stem (`header.tsx` `BrandStemWordmark`, the wordmark
  base's collapsing brand renders for a dotted name) had no rule here and
  inherited the shell's sans at Tailwind's bold, upright. Requires
  base_sdk >= 1.40.0 for `components/custom/header.tsx`: 1.40.0 puts
  `data-brand-wordmark="stem"` on that span and on the hero's, the same
  hook on both, and drops the hero span's own `font-sans`.
  * ONE new rule in `lms-theme.css`,
    `.sc-landing header [data-brand-wordmark="stem"]`: `font-family:
    var(--sc-font-brand)`, `font-style: italic`, `font-weight: 900`,
    `letter-spacing: -0.03em` - the hero wordmark rule's face, style,
    weight and tracking, declaration for declaration, and nothing of its
    size, line height, colour or transform: the header sizes its stem
    from `--brand-chars` and keeps its own foreground token. The code
    span beside the stem (the market's code at its 1.36.0 cap) is not
    the wordmark and is untouched; so are the hero rule and the footer.
    Scoped through `<header>` and reached from the `sc-landing` class
    `lms-theme.tsx` puts on `<html>` while the landing is mounted. No
    brand string: the rule keys on base's hook, not on a name.
  * `tests/test_landing_apps.py` (the suite goes from 128 to 131): the
    header rule exists exactly once and its family, style, weight and
    tracking equal the hero rule's, parsed from both; it carries none of
    the hero's size, line-height, colour or transform; and the manifest
    floors `components/custom/header.tsx` at base_sdk 1.40.0 with the
    changelog naming it.
* Version-only side effects: `manifest.json` 1.28.0 -> 1.29.0.
  `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.29.0 with it.
  The base_sdk floor for `components/custom/header.tsx` is 1.40.0 since
  1.29.0 (it was 1.28.0, the letter tile).

## 1.28.0

* The LIVING marketing calendar (Ray, 2026-09-11: "i want it alive like
  schedule move as time pass"). The snapshot document that preceded it was
  a table fixed on the day it was written; `/admin/calendar` computes the
  same calendar on the day it is READ, so the countdowns move, "Now" is
  where the school year actually is, and a window that has passed drops
  off the list by itself. Two packaged anchors, both on the backend and
  never fetched at runtime: the gazetted DBE term dates
  (`lms/frappe/src/tenant/rlms/data/sa_school_terms.json`, read through
  `term_report_rules.terms_for_year` / `resolve_term`; LEARNER dates,
  never "corrected" to the educators' dates in the gazette's parentheses)
  and NEW `data/nsc_exam_windows.json`: the published May/June 2026
  (11 May to 24 Jun) and October/November 2026 (written papers 13 Oct to
  26 Nov) windows with the DBE timetable's title, URL and retrieval date,
  the 2027 windows as the customary pattern flagged `customary` with no
  source, and the mid-January results release, `customary` until the DBE
  announces it. September prelims are `school_set` and computed as the
  last three weeks of Term 3 from the term data, never stored; so are the
  grade 10 and 11 mid-year and year-end windows (last three weeks of
  Terms 2 and 4).
  * NEW backend module `rlms/marketing_calendar.py` beside
    `term_report_rules.py`: `build_calendar(today, years)` answers the
    ordered events (term open, learner close, holiday, exam window,
    results, campaign window) each with `start`, `end`, `kind`, `status`
    (gazetted / published / customary / school_set / approximate),
    `label`, `theme` (the snapshot document's theme lines, verbatim),
    `days_until` (negative once started) and `active`, plus `now` through
    `resolve_term`: the term, its week and the days left, or in a holiday
    the term that just ended and the countdown to the next opening. The
    campaign lead times are one set of constants: 14 days before each
    term opening, 28 before the finals, 21 before the May/June sitting,
    7 before the prelims, the week after the results, and a report-review
    window around each learner close. `render_ics` writes the feed:
    all-day VEVENTs, one stable UID per event id, DTEND exclusive, lines
    folded at 75 octets, `X-WR-CALNAME` "Supacharge marketing calendar",
    CONFIRMED for gazetted and published dates and TENTATIVE for the rest.
    Pure: no frappe import at module level.
  * NEW endpoints `rlms/api/marketing_calendar.py`, registered in
    `lms/frappe/manifest.json` as `api.lms.marketing_calendar`
    (`get_calendar`: the JSON, System Manager only through
    `frappe.only_for` exactly as `admin.py` and `announcements.py` gate,
    `today` read in Africa/Johannesburg with an optional ISO override)
    and `api.lms.marketing_calendar_ics` (`ics`: `text/calendar`, inline,
    so Google Calendar and Outlook can subscribe). A calendar app cannot
    sign in, so the feed is reachable with a per-site token from
    `site_config.json` (`marketing_calendar_feed_token`); the URL that
    carries it is handed only to a System Manager in `get_calendar`'s
    `feed_url`, and without a configured or matching token the feed
    falls back to the same System Manager gate. No secret in code.
    `tests/test_marketing_calendar.py` (50 tests; the rlms suite goes
    from 509 to 559) pins the holiday reading on 2026-07-06 (Term 2 just
    ended, 15 days to Term 3), the last day of Term 3 2027, every lead
    window, the published dates and their sources, the computed prelim
    window, the feed's shape and UID uniqueness, the status vocabulary
    and both gates.
  * NEW `app/admin/calendar/page.tsx`, a server page (the data is loaded
    in the render, never in an effect; `dynamic = "force-dynamic"` so
    today's countdowns are never prerendered) over NEW
    `components/custom/lms-marketing-calendar.tsx`: the "Now" card
    (term, week, days left - or the holiday and the next opening), the
    "Next" card (the next campaign window and its countdown), the
    upcoming list (label, day-first dates, countdown, theme, status
    badge) and the subscribe card (a `webcal://` link to the feed plus the
    copy-link button, which is the one client control, in NEW
    `lms-marketing-calendar.client.tsx`). No `"use client"` on the entry.
    Every word is read through the shell's `t` (`app/lib/i18n`, which
    joins `requires`) under `app.lms.calendar.*` with the English beside
    each key as the fallback, the `agent-header-menu.ts` pattern; nothing
    in this half names the brand or a host - the calendar's name and the
    feed URL come from the backend's answer. NEW pure, import-free
    `components/custom/landing/lms-calendar-rules.ts` holds the wire types
    and the page's reading of the answer (underway windows first, then
    what is to come, never the past; the countdown wording; the date
    ranges; the badge variants; the webcal link), and
    `app/actions/handson/all/lms/calendar/` (`fetchMarketingCalendar`,
    gated by the host's `verifyLmsRole` first) and
    `app/services/all/lms/marketing-calendar.ts`
    (`api.lms.marketing_calendar` through the gateway) ride the existing
    directory mappings. The shell's theme provider is dark by default and
    the page paints only theme tokens.
  * NEW `tests/test_marketing_calendar_page.py` (the suite goes from 104
    to 128): the rules under node, the page's server shape, the labels'
    keys, the manifest's four installs and the i18n requirement, and that
    no file of this half writes the brand or a host.
* Version-only side effects: `manifest.json` 1.27.0 -> 1.28.0, a minor
  step for the new files and the new `requires` entry. `LMS_LANDING_VERSION`
  in `lms-footer-chrome.ts` goes to 1.28.0 with it. No new `base_sdk`
  seam or floor.

## 1.27.0

* The founder card reaches the company's about page (Ray, 2026-09-10:
  corporate_sdk owns `/about` and `/team` as renderers; their content
  comes from the shell's `data/` folder or is empty, and Supacharge's
  about page reuses lms's existing founder card). Requires base_sdk >=
  1.38.0 for `components/custom/landing/page-sections.ts`
  (`PageSectionMeta.page`, the page slot).
  * `lms-tutor-card.tsx` gains the founder role, the Flutter card's
    founder branch (`lms/dart/.../discovery/widgets/tutor_card.dart`)
    ported unchanged in look: the WHO badge reads Founder - Co-Founder on
    every founder card once the deck holds more than one - and there is
    no grade badge; the back carries the subject alone, the bio and no
    Style / Rating facts; where a tutor card offers its teaching snippet
    a founder card offers "Hear more", the self-intro video - disabled,
    never hidden, until the asset ships and the section wires it, and
    playing in the card in place of the text while it runs; no Start
    button. Tutor and assistant cards render byte for byte what they
    rendered. The three words are `CardLabels.founder`, `coFounder` and
    `hearMore` in `lms-landing-config.ts`.
  * NEW `landing/lms-founders.ts`: `LMS_FOUNDERS`, the founders as
    `seeded_tutor_catalog.dart`'s `founder_ray_thompson` carries them -
    name, the title line, subject, bio, the `founders/Ray_Thompson`
    persona folder (the already-shipped renders under `public/team/`,
    listed in the generated `team-assets.ts`) and the intro video ref;
    every string copied from the Dart source and held equal by the
    tests. `founderIntroVideo()` answers the video only once
    `team-assets.ts` lists it.
  * NEW `lms-founder-section.tsx`, the server-readable entry (`meta`:
    `page: "about"`, order 10, no nav entry, `renders` only with a
    founder to draw; no `"use client"`) over NEW
    `lms-founder-section.client.tsx` (the cards in the landing's token
    scope - `LMS_ROOT_CLASS` on a wrapper, `lms-theme.css` imported - and
    the one `useState`: which founder's video plays). Registered with one
    line at the page-sections marker, after the footer; the landing never
    draws it and lists no stop for it.
* `LMS_LANDING_VERSION` is `1.27.0`.
* Tests: `TestServerSafeSections` counts the founder entry and its client
  half; NEW `TestFounderCard` reads the Dart catalogue and holds every
  string of `lms-founders.ts` equal to it, the badge words, the card's
  founder branch (no grade badge, no Start, "Hear more" disabled with no
  video), the entry's page slot, the portrait's presence under
  `public/team/`, and the manifest's floor.

## 1.26.1

* Four lines of landing copy described a phase the product does not have: a
  learner asking a question DURING the break, and an assistant answering one
  there. There is no composer in the break to ask with, and the assistant
  does not answer in it. `LessonState.chatPhaseOpen`
  (`lms/dart/lib/src/common/application/lesson/lesson_state.dart`) is
  `completed || (!introActive && !breakActive && speakingRole !=
  SpeakingRole.assistant)` - chat is open while the tutor is teaching and
  CLOSED through the intro, the break and any assistant-held segment, and
  `lesson_chat_gating_test.dart` pins exactly that across a break with
  question beats in it. What the break actually does is read questions out
  for the TUTOR to answer aloud; outside the break the assistant answers the
  student itself, in chat, one on one
  (`agent/frappe/src/tenant/brain/ask_assistant.py`).
* The testimonial in `testimonials.items[0]` (Naledi) said "I can ask what I
  missed without the whole class hearing me" - both halves wrong in the same
  sentence, since the asking happens earlier and the hearing is the point of
  the break. It now says the learner sends the question in while the tutor is
  still teaching, unseen, and it comes back answered in the break. The
  privacy claim moves to where the product actually keeps it: the SENDING is
  private, not the hearing.
* `team.assistants[1]` (Bianca) said "The break is hers - questions asked
  privately". Asking is not what the break is for; it now reads "your
  questions read out and answered, so you can say what did not land without
  saying it to the class". Same promise, on the mechanic that exists, and in
  step with `sessions.steps[1]` one screen up, which already says the
  assistant "reads out the questions you would rather not ask out loud for
  your tutor to answer".
* `team.assistants[2]` (Mandy) said she "uses the break to clear up what part
  one left behind" - the same defect one bio down, and the one that named the
  assistant as the answerer outright. Mandy is an assistant, not a tutor
  (`lms/team/tutor_catalog.json` gives her `"role": "assistant"` and
  `"title": "Grade 12 session assistant"`, and `assistants/CAPS/roster.json`
  maps `assistant_003` to her), so clearing up the maths is not hers to do.
  It now reads "in the break she reads out what part one left behind so your
  tutor can clear it up" - the same arc and the same sentence shape, with the
  answering moved to the tutor where `sessions.steps[1]` already puts it.
* The placeholder note above `testimonials` opened "these three are stand-ins"
  and contradicted itself four lines later, where it says all FIVE are. It
  says five from the first line now. Nothing else in the note changed - the
  rest of it is deliberate, including the registry row it points at.
* Unchanged on purpose: `sessions.steps[1]`, whose framing of the break
  questions as the students' own is an approved product decision, not an
  oversight; and the other four testimonials, which make no phase claim.
* Version-only side effects: `manifest.json` 1.26.0 -> 1.26.1. A copy
  correction with no new file, seam or floor is a patch, the way 1.4.1-1.4.3
  and 1.5.1-1.5.2 were. `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes
  to 1.26.1 with it, keeping the step it is supposed to keep. No Dart file
  changed, so the Dart manifest stays at 1.16.9, and no new `base_sdk` seam
  or floor.

## 1.26.0

* The apps lead the header's panel, in one row (Ray, 2026-09-10:
  "header app links first. if possible put mobile apps in one row since
  supa dont have much menu"). `lms-header-menu.ts` now declares the
  groups as apps FIRST with `layout: "row"` (base_sdk 1.36.0's
  `HeaderMenuGroup.layout`), then Explore, then Platform, and
  `megaLabel: "Explore"` (base_sdk 1.36.0's `HeaderMenu.megaLabel`) so
  the bar still reads `[Explore v]  Pricing  FAQ`: the panel opens on
  the three app cards side by side across the widened lead column, with
  Explore (sessions, subjects, tutors) and Platform (features, partners
  with its badge) as the headed columns beside them. The items, the
  anchors, the flat links and the brand declaration are unchanged; the
  burger's stacked list shows the same three groups in the new order.
* The base_sdk floor is 1.36.0 for `components/custom/landing/header-menu.ts`
  and `components/custom/header-menu.tsx`: against 1.29.0-1.35.0 the two
  fields are type errors. (1.36.0, not 1.33.0: core's header release was
  re-versioned above base_sdk 1.35.0, which landed first.)
* The footer's wordmark carries no registered mark (Ray, 2026-09-10:
  "footer supa name has (r)"; the brand string is `supacharge.school`,
  lowercase, never decorated). `lms-wordmark.tsx` traced the ® the Dart
  app's AppHelpers appends after the name as the last five sub-paths of
  `LMS_WORDMARK_PATH`, and the footer drew it at the end of the name
  (`lms-footer-section.tsx` is the one place the shell draws the vector).
  Those sub-paths are gone from the component and from the two installed
  files (`public/brand/supacharge-wordmark.svg`, `-ink.svg`), and the
  viewBox ends just past the "e" - 660 units, was 690 - so the vector
  keeps its height and loses only the mark's width; the glyphs of the
  name are untouched, as is the accessible name. The hero's stem was
  clipped on its descenders and last glyph ("supa name in hero cut off
  on g and e"): that is base_sdk 1.36.0's fix in `hero-view.tsx`, and
  nothing here changes for it.
* The site url is `https://supacharge.school` (Ray, 2026-09-10: the .app
  domain is dropped entirely and must never be written into code again).
  `lms-site-metadata.ts` already said so; `test_site_name_is_the_brand_string`
  now also asserts that the .school host is the only host its code writes.

## 1.25.0

* The curriculum line names Cambridge, marked soon (Ray, 2026-09-10:
  "add soon label in curriculum for cambridge"). Cambridge was not on
  the page before - the subjects section's eyebrow and the Subjects
  feature card's first list line both read "Built for CAPS and IEB" - so
  it joins the line as the third curriculum, spelled as the backend's
  `CURRICULA` tuple spells it: "Built for CAPS, IEB and Cambridge", with
  base_sdk's `MenuLabel` pill (`badge="soon"`, the one the floating nav
  and the header wear, at its default size) right after the name. The
  pill is the only addition after the name; the word "soon" is never
  written in copy. The line is plain text, no link and no choice, so
  nothing carries `aria-disabled`.
* `LMS_LANDING_CONFIG.subjects.curricula` (`Curriculum[]`: `name`, and
  `badge` in base's `LandingNavBadge` vocabulary) is the one source; the
  new `landing/lms-curricula.tsx` renders it after `subjects.eyebrow`
  ("Built for") and both surfaces render that component - the Subjects
  feature card through `Feature.curricula: true`, before its `lines` - so
  the two copies of the line cannot drift. No "use client": `MenuLabel`
  is a plain component, so the pill is in the server-rendered first
  HTML. The prose that mentions CAPS and IEB (the subjects blurb, the FAQ)
  is unchanged.
* `manifest.json` 1.25.0: `lms-curricula.tsx` installed; no new base
  floor (base_sdk >= 1.32.0 as since 1.24.0). `LMS_LANDING_VERSION`
  1.25.0.

## 1.24.0

Requires base_sdk >= 1.32.0 (the floor moves from 1.29.0):
`PageSectionMeta.rootClass` and `HeroConfig.brand`, the two server-side
hooks of the server-rendered landing, ship there; against 1.29.0-1.31.0
both fields are type errors.

* The theme class is in the first HTML. base_sdk 1.32.0 renders the
  landing on the server, and until now its no-JS render painted unthemed:
  `lms-theme.tsx` put `sc-landing` on `<html>` from a client effect, so
  the server's copy first painted in the shell's own colours. Now
  `lms-theme-section.tsx`'s `meta` declares `rootClass: LMS_ROOT_CLASS`
  (the new `landing/lms-theme-classes.ts`: `sc-landing` and the two
  next/font variables, the one list the effect also uses), which base
  joins onto the landing root on the server; every `.sc-landing` rule
  matches before any script runs. Both modules carry no "use client"
  directive: base reads `meta` in the server render, where every export
  of a client module is a client reference (Next compiles it to
  `registerClientReference`) whose properties read as `undefined` - the
  section's component only renders the client `LmsTheme`, so nothing in
  it needs the client.
  The effect stays, idempotent with the root class (it adds only what
  `<html>` lacks and removes only that), for what only `<html>` can
  carry: the dark default, the `data-sc-theme` mirror and the
  `.sc-landing body` paint outside the root. `lms-theme.css` paints the
  root itself the way it paints body (`.sc-landing:not(html)`, under
  base's `bg-white dark:bg-black`) and lands its light set on the root as
  well as `<html>`, keyed on the shell's explicit `light` class
  (`html.light .sc-landing`) - the root's own dark set would otherwise
  out-cascade what it inherits - so a document with no mode at all (the
  render without JavaScript) keeps Supacharge's dark default.
* The hero stem is in the first HTML. `lms-hero-copy.ts` declares
  `brand: "stem"` and base's hero renders `brandStemOf(PLATFORM_NAME)` -
  "supacharge", the full name on the element's `aria-label` and `title` -
  on the server. 1.22.0's client rewrite is retired: `lms-hero-wordmark.ts`
  and the `MutationObserver` watch `lms-theme.tsx` started are deleted,
  and the hero's text never changes after hydration. base fits the stem
  to its own 250px slot rather than the hero's width, so the derived size
  rule stays in `lms-theme.css`, now keyed on the span base renders
  (`... > div:last-child > div > span`): `min(72px, (100vw - 32px) /
  (var(--hero-chars) * 0.68em))`, and `--hero-chars` - the stem's
  character count, from the very name base renders by the very rule base
  derives it with (`heroWordmarkChars`, `brandStemOf` imported, not
  restated) - is one `<style>` rule `LmsTheme` renders, a build constant
  on both sides. The 1.21.0 clamp for the server-rendered full name and
  the `span > span[data-sc-brand-name]` rule are gone with the rewrite;
  the `::after` mark stays switched off, retargeted to the same span.
* Every section entry is server-readable. The rootClass fix above held
  only for `lms-theme-section.tsx`; the other ten registered modules
  still began with "use client", so on base_sdk 1.32.0's server render
  their `meta.order`, `meta.nav` and `meta.renders` read as undefined:
  every section fell to order 100, the floating nav listed it by file
  name ("Scroll to lms-sessions-section"), the Explore mega menu's
  anchors did not resolve and pricing never dropped without plans. Now
  the contract is one rule for all of them: the ENTRY module (the one
  the page-sections line imports) has no directive and exports `meta`
  and the default component; whatever needs the client - hooks, state,
  effects, browser APIs, framer-motion - lives in a sibling
  `<name>.client.tsx` that starts with "use client" and the entry
  renders. `lms-floating-nav`, `lms-tutors-section`, `lms-pricing` and
  `lms-faq-section` are split that way (`showsPricing`, the pure rule
  `meta.renders` asks, stays in the pricing entry); sessions, subjects,
  features, partners, testimonials and footer had nothing that needed
  the client and only lose the directive. Markup and behaviour are
  unchanged; `manifest.json` installs the four client halves.
* `manifest.json` 1.24.0: the hero wordmark install is dropped; the
  `page-sections.ts` and `hero-config.ts` floors move to base_sdk >=
  1.32.0; `app/config/platform.ts` joins `requires` (host-owned, the name
  the count follows); "Since 1.24.0" notes, the section contract in
  `about` among them. `LMS_LANDING_VERSION` 1.24.0.
* Tests: `TestBrandString` now holds that the copy declares the stem, that
  no client rewrite remains, that the count is derived under node from the
  same names 1.22.0 ran (`supacharge.school` counts 10) and that the size
  rule is keyed on base's element; `TestServerHooks` holds the rootClass
  declaration, its one shared list, the idempotent effect and the 1.32.0
  floor in the manifest and this changelog.

## 1.23.0

* Most of the header's section links move into the mega menu (Ray,
  2026-09-10, on supacharge.app: "some of menus in header i think there
  should have gone to mega menu"). The desktop bar now reads
  `[Explore v]  Pricing  FAQ`; the panel behind the trigger has three
  columns - Explore (sessions, subjects, tutors: the first group, so
  base draws its label as the ONE trigger and its items as the 300px lead
  column), Platform (features, partners) and Get the app (the same app
  cards as before, unchanged). `lms-header-menu.ts` orders its `groups`
  for that render and lists every section entry as `{ anchor: id }`, the
  id-only form the flat `anchors` list already used, so base still
  resolves each against the page's live nav: the words and badges come
  from the sections' own `meta.nav` (partners keeps its "new"), and
  `pricing` - one of the two links kept flat - is still dropped when
  `lms-pricing.tsx` renders no plan. The burger panel lists the same two
  links and the same three headed groups. The two new group labels,
  "Explore" and "Platform", are this module's own words: a group is not a
  section, so there is no `meta.nav` to lift them from. No new base_sdk
  floor: the anchor form of a group item and the panel are base_sdk
  1.18.0's, and the floor stays at 1.29.0 (1.22.0).

## 1.22.0

Requires base_sdk >= 1.29.0 (the floor moves from 1.28.0): `brandStemOf`,
the stem rule the hero wordmark now reads, ships there.

* The hero wordmark shows the site name's STEM, never the dotted suffix
  (Ray, 2026-09-10: the landing hero must not show ".school"; "we not hard
  coding but saying if value of x has a dot, do this"). The text is
  derived from whatever name the shell renders: the part before the first
  dot when the name has one at index > 0, the whole name otherwise - the
  ONE rule base_sdk 1.29.0's header already folds the brand by, exported as
  `brandStemOf(name)` from `components/custom/landing/header-menu.ts` and
  imported, not restated, by the new
  `components/custom/landing/lms-hero-wordmark.ts` (`heroWordmark(name)`
  answers `{ text, name }`). No brand string is written anywhere new.
  base's hero frame draws the host's `Branding`, which prints
  `PLATFORM_NAME`, and exposes no name hook, so `lms-theme.tsx` keeps the
  frame's brand span on the stem while the landing is mounted
  (`watchHeroWordmark`: applied at mount and again on any tree change,
  restored on unmount), reaching that span the way `lms-theme.css` already
  re-paints the frame through `#hero`; the full name stays on the same
  span as its `aria-label` and `title`, so assistive tech and a hover
  still carry the address. Safe against hydration: base's landing host
  loads its sections on the client after the page hydrated, and React
  never rewrites a text node whose content did not change. Metadata,
  `<title>`, canonical, the Open Graph card and the header are untouched
  (the header still shows the full name and folds it to the stem itself).
* The hero wordmark's size follows the text (`lms-theme.css`): once the
  stem is in, `--hero-chars` (the rendered text's character count, set
  inline) sizes it as `min(72px, (100vw - 32px) / (chars * 0.68em))` -
  the way base sizes its header stem from `--brand-chars` - so a stem of
  any length fills the hero's usable width without crossing it and no
  pixel is tuned to one brand: about 53px at 390 for 10 characters (the
  1.21.0 clamp, sized for the 17-character dotted name, gave 33px), 72px
  from 785 up. That clamp stays as the size of the server-rendered full
  name for the moment before the sections load. The `::after` mark stays
  switched off as 1.21.0 left it.
* Tests: `TestBrandString` reads the stem rule's import, the accessible
  name and the derived size, runs `heroWordmark` under node for a dotted,
  a multi-dot, a trailing-dot, a leading-dot, an undotted, a padded and
  an empty name, and holds the no-®-mark case; `TestHeaderCollapse` and
  `TestVersion` follow the floor.

## 1.21.0

* Site metadata origin moves to https://supacharge.school (Ray,
  2026-09-10). Runtime still prefers NEXT_PUBLIC_SITE_URL; this is the
  fallback and the value rokct.ai's strip resolves the Supacharge
  self-host from. No visible change. The calendar export UID suffix is
  unchanged.
* The brand string is `supacharge.school`, lowercase, wherever it is
  written as the brand (Ray, 2026-09-10; never "Supacharge School", never
  "Supacharge.school"). `lms-site-metadata.ts` registers `siteName:
  "supacharge.school"` and leads its `title` with it - the one name this
  SDK supplies base with, read for the application name, the Open Graph
  site name, the `%s — <siteName>` page-title template and the preview's
  alt; base's header folds the dotted name to its stem after the collapse
  delay, so this SDK supplies the full name. `lms-wordmark.tsx`'s default
  accessible name (the footer's brand line) is the same string. base_sdk
  1.28.0's `HeaderBrand` has no name field (the wordmark text is the host's
  `PLATFORM_NAME`), so `lms-header-menu.ts` declares nothing new; its
  comment records where the name lives. Prose about the product - the
  description, the keywords, the hero and FAQ copy - keeps "Supacharge".
* Hero wordmark font floor lowered so a dotted host name fits at 390
  (`lms-theme.css`: `clamp(28px, 8.5vw, 72px)`, was `clamp(40px, 9vw,
  72px)`). The hero renders the host shell's PLATFORM_NAME as text; at
  390 the old 40px floor put a 17-character `supacharge.school` (plus the
  ® pseudo-element) past the 358px usable width, so the row overflowed
  both edges. Now 33px at 390; 1280 is unchanged at 72px.
* Hero wordmark mark (®) switched off pending a trademark check; rule kept
  (`lms-theme.css`: the `::after` block's `content` is `none`, so no box and
  no margin gap; restore `content: "\00ae"` to re-enable).

## 1.20.0

Requires base_sdk >= 1.28.0 (the floor moves from 1.26.0): the letter tile
a collapsing brand with no image folds into is base_sdk 1.28.0's.

* The header brand collapses, the way rokct.ai's does. Ray, 2026-09-10, on
  supacharge.app: "the country code is lost in supacharge it is only in
  rokctai" and "rokctai has logo and name that the name fold into logo and
  menus disapear, this is not in supacharge. since supacharge has not icon
  cant it fold and only leave the first letter as its icon?" Both were the
  one missing declaration: `lms-header-menu.ts` said `brand: { logo:
  "none" }` and nothing about `collapse`, so base's header drew the still
  wordmark, ran no timer, faded no nav and had nowhere to draw a code. So:
  * `components/custom/landing/lms-header-menu.ts` declares
    `brand: { logo: "none", collapse: { delayMs: 1500, code: marketCode } }`
    - rokct.ai's 1500ms, the logo still no image. base_sdk 1.28.0 then
    shows the "Supacharge" wordmark and the menu at load, folds the
    wordmark into a 44px letter tile ("S" in the primary colour on the tab
    icon's dark ground - base draws it, this SDK ships no icon) after
    1.5s with the code and a chevron beside it, and fades the desktop nav
    until the pointer is over the bar or the page is scrolled past 10px.
  * The code is the market's region, `localeRegion(LMS_SITE_METADATA.locale)`:
    the Open Graph locale `lms-site-metadata.ts` already registers with
    base (`en_ZA` -> `ZA`). rokct.ai's code is the visitor's country from a
    host-only branding cache (rokctai_frontend's app/config/platform.ts
    over its geo lookup) that supacharge-web has no counterpart of - its
    `getBrandingSync()` answers an empty code - so nothing is asked of the
    host and the letters are written in no new place; move the locale and
    the code follows. A locale with no region draws no code.
  * Manifest: version 1.20.0; the base floor 1.28.0 on `about`,
    `components/custom/header.tsx` and
    `components/custom/landing/header-menu.ts`; the footer advertises
    1.20.0.
* Tests: `TestHeaderCollapse` - the declaration (logo still `"none"`,
  1500ms, the code from the site locale, no country letters in the
  module), `localeRegion` run bare under node (`en_ZA`, `en-ZA`,
  `zh_Hant_TW`, a bare language, a numeric region, empty and nothing), and
  the 1.28.0 floor on the manifest and at the head of the changelog.

## 1.19.0

Requires base_sdk >= 1.26.0 as before; the floor is unchanged.

* The feature cards are a bento, not eight identical tiles. The
  supacharge.app audit finding "eight identical icon-in-square feature
  cards" (Ray, 2026-09-09: "the eight identical feature cards if its your
  day you need to fix"). The features section keeps its copy, its icons,
  its order and its phone swipe row, and draws the eight cards as a bento:
  * Schedule and Tutors span two columns (the screen the heading names and
    the two-tutor format the sessions section sells); the rest are single.
    Five columns from 1024px (2+1+2 over 1+1+1+1+1, no hole, tour order);
    two from 640px with the wide cards first; the `.sc-row` swipe row
    below 640px as before (Ray, 2026-09-09: "actually most cards should be
    one row in mobile"), with the wide cards first there too. A wide card
    lays its icon or figure beside the words.
  * Five treatments, one per card, assigned in the config so no two
    neighbours - beside or above - share one at any width: glow (icon over
    a radial accent), numeral (the "2" from "Two tutors per subject"), list
    (the subjects eyebrow and grades line under Subjects), gradient
    (primary tint into the card), outlined (no fill, primary-leaning
    stroke). The identical square icon tile is gone; every colour is a
    lms-theme.css token, mixed with color-mix() where a step is softer.
  * `Feature` gains `treatment`, `wide`, `figure`, `lines`
    (`lms-landing-config.ts`); the new
    `components/custom/landing/lms-features.css` is installed by the
    manifest and imported by the section. No new image, dependency or
    copy; nothing animates.
  * Manifest: version 1.19.0; the sheet installed; the footer advertises
    1.19.0.
* Tests: `TestFeatureCards` lays the cards out the way the browser will at
  each width and checks the neighbour rule, the two wide cards, that every
  figure and line is copy the config already carries, and that the sheet
  holds no literal colour.

## 1.18.0

Requires base_sdk >= 1.26.0 as before; the floor is unchanged.

* supacharge.app shows no network strip. Ray, 2026-09-09: "supacharge
  dont need the strip yet". base_sdk 1.23.0 draws the other sites of the
  Rokct network under "Trusted by" in every shell's footer row by default
  (`FooterChromeRow`, the row `lms-footer-section.tsx` ends the landing
  page with), minus the shell itself - so supacharge.app was showing
  rokct.ai and juvo there. So:
  * `components/custom/landing/lms-network-strip.ts` registers
    `placement: { landing: "none", footer: false }` with one line at
    `// @rokct-sdk-network-strip-start`
    (`components/custom/landing/network-strip.ts`). Base's rule then
    draws nothing on any surface: not in the footer row, not on the
    landing page. Nothing else is said - no heading, no order, no hidden
    keys - and no URL is named; the list stays base's. The shape is
    written out structurally, like `lms-site-metadata.ts`, so an older
    base still compiles the shell. When Ray wants the strip,
    `footer: true` (base's default) is the only change.
  * `lms-footer-section.tsx` passes nothing to `FooterChromeRow`: the
    registration, not a prop, keeps the strip off, so a second footer or
    a host footer that renders the row gets the same answer.
  * Manifest: version 1.18.0; the module installed; requires
    `components/custom/landing/network-strip.ts` (optional against an
    older base: the installer skips the line with a warning); the footer
    advertises 1.18.0.
* Tests: `TestNetworkStrip` - the module is installed, registered where
  base looks in base's one-line contract, says footer off and landing
  none and nothing more (no URL, no tracking word, no import), and no
  landing or footer template of this SDK draws the strip or writes its
  "Trusted by" heading itself (the hero's `trustLine` is copy about
  learners, not the strip).

## 1.17.0

Requires base_sdk >= 1.26.0 (the platform marks under public/brand/marks/,
which base now installs on every host). Against base_sdk <= 1.25.0 the
paths this SDK names resolve to no file and the hero badges and the
lesson prompt draw a broken image, so this version must not be composed
over an older base. The base floor was 1.21.0 through 1.16.0.

* The store marks are base_sdk's, not this SDK's. base_sdk 1.26.0
  installs `public/brand/marks/chrome-web-store.svg`, `google-play.svg`,
  `app-gallery.svg`, `app-store.svg` and `windows.svg` on every host - the
  one set of official platform marks, shared by every home SDK, the same
  drawings this SDK shipped in 1.16.0 - and a home SDK opts into a file by
  naming its path as the image src. So:
  * `templates/public/brand/marks/` and its four files are gone. The
    `templates/public/brand` -> `public/brand` mapping stays: it still
    carries the Supacharge wordmarks and the social still.
  * `lms-hero-copy.ts`'s `LMS_APP_MARKS` table and
    `lms-download-app.tsx` keep the same `/brand/marks/...` paths, so
    nothing visible changes on the hero badges or the lesson prompt.
  * `lms-theme.css` no longer touches a mark. base applies the dark-mode
    treatment for the two monochrome files, app-store.svg and
    windows.svg, itself, keyed on the src basename, and never filters a
    coloured mark, so the 1.16.0 rule that did that under `#hero` is
    gone; no lms stylesheet filters a mark and a home SDK must not ship
    one.
  * Manifest: version 1.17.0, base floor 1.26.0; the footer advertises
    1.17.0.
* Tests: `test_hero_badge_marks_are_the_store_marks_installed_locally`
  becomes `test_hero_badge_marks_are_base_sdks_files` (the mapping and
  the prompt are unchanged; no `templates/public/brand/marks` in this
  SDK; the wordmarks still install), `test_marks_carry_the_colours_ray_ruled`
  goes with the files, `test_only_the_two_monochrome_marks_are_inverted_in_dark_mode`
  becomes `test_no_lms_stylesheet_filters_a_mark` (no `invert`, no
  `filter:`, no `/brand/marks/` in lms-theme.css or any other lms CSS),
  and the manifest names the 1.26.0 floor. The storeUrl, shown and
  wording tests are unchanged.

## 1.16.0

* The hero badges carry the store marks every visitor already knows, in
  their own colours. Ray, 2026-09-09: "we already have nice icons in
  buttons in hero of rokct but supacharge is getting bad ones. we use what
  these platforms use for familiarity"; the four files are Ray's own picks
  ("you will change colors"; "apple is black could be white, huawei is
  black should be red or meroon"; on Windows: "keep it black and white").
  * `public/brand/marks/` now holds `google-play.svg` (the Google Play
    triangle in Google's four colours, `#EA4335` `#FBBC04` `#4285F4`
    `#34A853`, kept exactly as they are; the triangle is centred in a
    square frame so the mark is 24x24 like the others), `windows.svg` (the current
    Windows logo, four equal panes), `app-store.svg` (the Apple mark) and
    `app-gallery.svg` (the Huawei flower in Huawei red, `#CF0A2C`).
    `android.svg` (the robot) is gone. Each is a clean standalone SVG: a
    `viewBox`, plain paths, no width or height, no script, no style, no
    metadata, no external reference, no raster. Served through the same
    `public/brand` mapping; no CDN, no new dependency.
  * The badges say what the stores say. Ray, 2026-09-09: "but eventually
    we getting in those stores except windows". Each `LandingApp`
    (`lms-landing-config.ts`) now carries `badge: { eyebrow, label }` in
    place of `eyebrow` - the store's official badge wording over that
    store's mark: "GET IT ON" / "Google Play" (Android), "Download on the"
    / "App Store" (iOS), "EXPLORE IT ON" / "AppGallery" (the new `huawei`
    entry), and "Download for" / "Windows" for the one platform with no
    store - and `storeUrl`, a string that is empty until the listing
    exists. `LMS_SHOWN_APPS` is every entry shown on its direct download
    plus every entry whose `storeUrl` is set, linked to that listing in
    place of its `href`, so one config line flips a store on and every
    surface (header cards, hero badges, footer links, lesson prompt)
    follows. Shown today, left to right: Android (Play wording, the direct
    download until its `storeUrl` is set), the new `huawei` entry
    (AppGallery wording over the Huawei mark, on the same direct Android
    download until its listing exists - Ray, 2026-09-09: "yes though we
    havent built for huawei yet though we have hms sdk") and Windows. The
    iOS entry sits in the list with its mark, `shown: false` and an empty
    `storeUrl`, pointing at the releases page, and a test proves that
    setting one `storeUrl` shows an entry and relinks it. No hard-coded
    store URL anywhere; no rendered word says APK. `lms-hero-copy.ts`
    maps each entry to its mark (`LMS_APP_MARKS`: Google Play, Windows,
    App Store in place of the frame's built-in `"app-store"` glyph, and
    AppGallery).
  * The two monochrome marks (Apple, Windows) are `fill="currentColor"`
    files, black on the white pill. The frame draws a mark as an `<img>`,
    an isolated document in which `currentColor` cannot follow the badge
    text, so `lms-theme.css` inverts exactly those two images under the
    `dark` class (white on the zinc-900 pill) and never the coloured ones.
    The 1.15.0 rule that inverted every badge image is gone.
  * The lesson download prompt (`components/custom/lms-download-app.tsx`,
    1.12.0) draws the same marks beside its buttons, through the same
    `LMS_APP_MARKS` table, in place of lucide's generic phone and monitor.
    The header's app cards still take base's named icons
    (`HeaderMenuIcon`), which have no image slot - a base_sdk change if
    they are to carry the marks too.
  * Tests: every mark parses as XML, carries a `viewBox`, has no width or
    height, no script, no style, no external reference, no raster; the
    colour rule is asserted per file (Google's four, Huawei red,
    `currentColor` and nothing else on Apple and Windows); the mapping,
    the scoped dark rule and the absence of the blanket 1.15.0 rule are
    checked; the prompt is checked to read the one table. No base_sdk
    change; the base floor stays 1.21.0.

## 1.15.0

* The hero's download buttons are store badges, say the platform and not
  the file format, and the sign-in button is gone from the hero. Ray,
  2026-09-09: "rokct has platform logos but supacharge doesnt in those app
  buttons"; "its saying apk which it should not"; "supacharge must lose
  signin button in hero i think it was added as it had only one app link".
  * The download buttons are base_sdk's own store badges, not a button of
    this SDK's drawn in their shape (Ray, 2026-09-09, on that button: "cant
    say this, look at the rokctai hero how it say it").
    `components/custom/landing/lms-hero-copy.ts` now registers one
    `HeroBadge` per `LMS_SHOWN_APPS` entry (`LMS_HERO_BADGES`) and the frame
    draws it exactly as it draws rokct.ai's - the same pill (white, or
    zinc-900 in dark mode, rounded-xl, shadow, hairline border, scale on
    hover), the same mark at the left, the same 10px uppercase grey small
    line over the same 16px bold big line, the same `md` breakpoint below
    which only the mark shows - with rokct.ai's wording pattern ("Available
    in the" over "Chrome Web Store", "Download on the" over "App Store")
    applied to a platform that has no store: the entry's `eyebrow`
    ("Download for") over its `platform` ("Android", "Windows"). The trust
    line is the frame's too, over the badges, as on rokct.ai.
  * The marks are SVG files this SDK installs under `public/brand/marks/`
    (`android.svg`, `windows.svg`: the Simple Icons tracings, CC0; no CDN,
    no new dependency), handed to the frame through its `{src, alt}` icon
    slot (`LMS_APP_MARKS`); the demoted iOS entry keeps the frame's own
    `"app-store"` glyph for the day it is shown again. The frame draws an
    image mark as an `<img>`, which cannot take the badge's text colour
    the way its built-in marks do, so `lms-theme.css` inverts the black
    marks to white under the `dark` class next-themes writes on `<html>`
    (the one signal lms-theme.tsx and Tailwind's `dark:` variants read).
    No base_sdk change: `HeroBadge.icon` has taken `{src, alt}` since the
    hero-copy registry (base 1.6.0), and base 1.23.0 keeps it.
  * `components/custom/landing/lms-hero-form.tsx` draws nothing any more:
    no button of its own, no sign-in `Link` (the header carries sign-in
    and sign-up, and the hero's job is the download), no trust line of its
    own (the frame's is the one rendered, or the line would appear twice).
    It stays registered as the seam for a body of Supacharge's own; with
    it rendering nothing the slot is exactly what the frame renders with
    no form registered.
  * `LandingApp` (`lms-landing-config.ts`) gains `platform` and `eyebrow`,
    and no rendered word says APK any more: the android entry is
    "Android app" with the description "Direct download for Android from
    the latest release" (was "Android app (APK)" / "Direct APK download
    from the latest release"); the desktop entry's description is "Direct
    download for Windows from the latest release". The header's app cards
    (the mega menu's "Android app (APK)" card), the footer links and the
    lesson prompt read the same fields, so they change with it. "APK"
    survives only in comments and in the asset-name pattern the download
    route matches, which no visitor sees.
* The download buttons download the file. Ray, 2026-09-09: "there is no
  way we can resolve to get the direct download link?". There is: the
  release lane names every asset for its version (`app-v1.2.9.apk`,
  `app-windows-v1.2.9.zip`), so GitHub's stable
  `releases/latest/download/<asset>` form - which needs a version-less
  name - never resolves and 1.4.1 sent visitors to the releases page; but
  the public releases API lists the latest release's assets, and the
  repository is public, so a small route can resolve the file each time.
  * `app/download/[platform]/route.ts` (new; `GET /download/android`,
    `GET /download/windows`) fetches
    `https://api.github.com/repos/RokctAI/supacharge/releases/latest`
    through Next's data cache with `next: { revalidate: 600 }` - one call
    serves every visitor for ten minutes, and a new release is live within
    ten - and answers a 302 to that platform's asset. No token and no
    environment: the API is public and unauthenticated. When the API is
    unreachable, rate-limited or the release has no asset for the platform
    the 302 goes to the releases page instead (the release's own page when
    the API gave one), so the button never dead-ends. A platform the route
    does not serve - iOS, which no lane builds and no listing carries - is
    a 404, never an invented URL, and that entry stays hidden with its
    releases-page href. A prefetch (`Next-Router-Prefetch`, `RSC`,
    `Purpose: prefetch`) is answered 204 with no redirect so a router
    warming the link cannot start a 127 MB download; the entries stay
    `external: true` so every surface renders a plain anchor rather than a
    `Link`.
  * `app/download/[platform]/resolve.ts` (new) is the pure half - the
    platform table with each platform's asset-name patterns in order of
    preference (Android: `app-v<version>.apk`, NOT `app-debug-v<version>.apk`
    or the `.aab`; Windows: the single installer
    `<app>-windows-setup-v<version>.exe` the release lane is moving to
    (Ray, 2026-09-09: one installer instead of the zip) first, then
    `app-windows-v<version>.zip` for the releases that still carry only the
    archive, NOT `update_package.zip`), `pickAssetUrl` and
    `resolveDownload` - with no imports and no environment, so
    `tests/test_download_route.py` runs it under node against a fixture
    shaped like the v1.2.9 release, with and without the installer. The
    Windows badge says "Windows" either way, never the file type.
  * The shown `LMS_APPS` hrefs are now `/download/android` and
    `/download/windows`; `LMS_LANDING_CONFIG.app` and the iOS entry still
    point at the releases page. `/download/<platform>` is two path
    segments, which auth_sdk's middleware matcher (`/:id`, `/handson/:path*`)
    does not cover, so no gate was added and none is needed.
* The hero wordmark renders at its set size. Ray, 2026-09-09: "the
  supacharge name in hero is small". base's hero frame gives the wordmark
  a fixed 250px slot and the host shell's `Branding` shrinks its text to
  fit whatever slot it measures on mount; `lms-theme.css` had widened that
  slot to `auto` since 1.2.0, but `lms-theme.tsx` puts `sc-landing` on
  `<html>` after `Branding` has already measured the 250px, so the
  wordmark kept the inline `transform: scale(0.506)` (and the wrapper the
  matching inline width) that fitted a 72px "Supacharge" into 250px: 238px
  wide and 36px tall at 1280, beside a 60px rotating headline word. The
  stylesheet now clears both inline styles (`transform: none !important`
  on the wordmark, `width: auto !important` on its wrapper), from outside
  the frame as it already re-paints the rest, and the wordmark is the
  72px the rule sets at 1280 (rokct.ai's is 76px) and 40px at 390. No
  base_sdk change; the base floor stays 1.21.0.

## 1.14.0

* The tutor cards keep scrolling like the testimonials. Ray, 2026-09-09:
  "tutor cards should keep scrolling like testamonials". The testimonials
  have run rokct.ai's auto-scrolling row since 1.10.0 (base_sdk >= 1.14.0's
  `components/custom/landing/testimonials-marquee.tsx` over its
  `app/styles/rokct-marquee.css`); the tutor roster was the swipeable deck
  at every width, so on a desktop it stood still until dragged.
  * `components/custom/landing/lms-marquee.tsx` (new) is the same row with
    the card left to the caller: base's `TestimonialsMarquee` draws its
    own quote card from an `items` list and has no slot for a card that is
    already a component, and the tutor card flips, carries a portrait and
    a sign-up link and is `lms-tutor-card.tsx`'s to draw. The DOM is the
    marquee's - the clipping frame, the two edge fades, the `w-max` track
    carrying `rokct-marquee`, `rokct-marquee-track` and
    `group-hover:[animation-play-state:paused]` - and it imports base's
    `app/styles/rokct-marquee.css` by the path base's own component uses,
    so the keyframes, the pause under the pointer and the stillness under
    `prefers-reduced-motion` are base's one rule set; nothing is copied
    out of that file and there is no base_sdk change. Two things the
    testimonials' row does not need: the track is measured and
    `--rokct-marquee-duration` set so the row travels at the testimonials'
    own pace (five 350px cards and their gaps over 60s, 1850px a minute)
    rather than at their per-loop duration, since a loop of twelve tutors
    at 60s would go by twice as fast; and a row whose one copy of cards is
    narrower than its frame - the three assistants on a wide screen, or a
    short roster - stands still and centred as a single copy with no fades
    and no animation, never blank, and becomes a marquee again the moment
    the frame is narrower than its cards. The first render assumes it
    overflows, so the server sends the moving row. The copies after the
    first are `aria-hidden` (a reader hears each tutor once) and stay
    clickable, because the card under the pointer is a copy two thirds of
    the time.
  * `components/custom/lms-tutors-section.tsx` renders TWO rows and the
    breakpoint picks one, so the server sends the right row for the width
    and nothing shifts on hydration. From 640px up the roster, and the
    assistants under it, run in the marquee, full-bleed as the
    testimonials' row is. BELOW 640px the roster is the deck exactly as
    1.3.0 left it (Ray, 2026-09-08: "the tutor cards can still be a deck
    that take one row and can be swipped like in dart"), to the class:
    one swipeable row, the next card's edge showing, one card per swipe,
    dots under it. A visitor who asked for reduced motion gets the deck at
    every width - a still row scrolled by hand is what the marquee's
    reduced-motion rule promises, and the deck is that row with arrows,
    dots and keys. Every prop the section had is kept: the cards, their
    portraits, subjects, grades, `priority` on the first four, the
    `signupUrl` behind "Start with", the assistants' `sc-deck-trio` and
    `lg:max-w-3xl` (which now only matter below 640px, and stay).
  * `components/custom/landing/lms-flip-card.tsx` exports the
    `useMediaQuery` hook it already had, for the section's reduced-motion
    check; its own use is unchanged.
  * `components/custom/landing/lms-theme.css` adds `.sc-marquee-slot`, the
    fixed card width a marquee track needs (17rem, the deck's four-across
    card at 1280px), beside the deck widths for the reason they are there.
  * `manifest.json` installs the new file and adds
    `app/styles/rokct-marquee.css` to `requires` (base_sdk >= 1.14.0, the
    floor the testimonials already stand on). The base floor stays 1.21.0.
  * `lms-testimonials-section.tsx` is untouched and still renders base's
    `TestimonialsMarquee`. `LMS_LANDING_VERSION` is 1.14.0;
    `tests/test_landing_apps.py` asserts the tutors section renders the
    lms marquee from 640px up and the deck below, the testimonials section
    still renders base's, and the lms marquee runs on base's classes and
    stylesheet.

## 1.13.0

* The header shows the wordmark only. Ray, 2026-09-09: "i saw supacharge
  got a s logo in header, let home sdk declare if it needs logo there or
  not. supacharge text is the logo right now until i design an icon". The
  "S" was supacharge-web's own `components/custom/brand-logo.tsx`, an
  asset-free placeholder that draws the platform's first letter on a dark
  square, which base_sdk's header rendered beside the wordmark because
  nothing told it not to.
  * `components/custom/landing/lms-header-menu.ts` declares
    `brand: { logo: "none" }` (base_sdk >= 1.21.0's `HeaderMenu.brand`):
    no image in the brand slot, the wordmark (`branding.tsx`) alone.
    Nothing else about the menu changes. When an icon is designed, the
    declaration becomes its path.
  * `manifest.json` names the floor: `components/custom/landing/header-menu.ts`
    and `components/custom/header-menu.tsx` at base_sdk >= 1.21.0, and
    `components/custom/header.tsx` (the header that reads the
    declaration) joins `requires` at the same floor. Against 1.18.0-1.20.0
    the field is a type error in the registry's `HeaderMenu`.
  * `LMS_LANDING_VERSION` is 1.13.0; `tests/test_landing_apps.py` asserts
    the declaration and Ray's reason beside it.

## 1.12.0

* The landing shows the app's downloads as two entries, and iOS is demoted.
  Ray, 2026-09-09: "supacharge need to show these apps, ios is demoted for
  now. apk and desktop app".
  * `components/custom/landing/lms-landing-config.ts` gains `LandingApp`
    (a `LandingLink` with `id`, `description`, `icon` and `shown`) and
    `LMS_APPS`, one entry per platform, copied from what the app's release
    lane actually publishes (RokctAI/supacharge
    `.github/workflows/release.yml`, `build_android: true` and
    `build_windows: true`; the v1.2.9 release carries `app-v1.2.9.apk`,
    `app-v1.2.9.aab`, `app-windows-v1.2.9.zip`): `android` - "Android app
    (APK)", "Direct APK download from the latest release", icon
    `smartphone`; `desktop` - "Desktop app", "Windows build from the latest
    release", icon `box` (base's header bundles no monitor glyph; a
    `monitor` entry in `HeaderMenuIcon` is a base_sdk change); and `ios` -
    kept in the list with `shown: false` and a "demoted for now" comment,
    because no iOS lane or App Store listing exists. `LMS_SHOWN_APPS` is the
    filtered list and the ONLY thing a surface reads. Every `href` is still
    the releases PAGE, `https://github.com/RokctAI/supacharge/releases/
    latest`, for the reason 1.4.1 gave: assets are named per version, so no
    `releases/latest/download/<file>` link is stable. There is no macOS or
    Linux build, so "Desktop app" means the Windows build. No Play or App
    Store link exists in any source, so none is shown.
  * `components/custom/landing/lms-header-menu.ts` adds ONE group,
    `apps`, labelled with the landing's own "Get the app"
    (`LMS_LANDING_CONFIG.app.label`), whose items are the shown apps with
    their descriptions and icons. A group rather than flat `links` because
    base_sdk 1.18.0 draws an item with a description or an icon as a card
    only inside the groups panel: the desktop bar leads with the one
    trigger that opens the two cards, the burger lists them under the same
    heading. `LMS_LANDING_CONFIG.app` itself is FLAGGED as no longer
    rendered by any surface and kept (a shell may still read it).
  * `components/custom/landing/lms-hero-form.tsx` renders one button per
    shown app - the APK as the primary, the desktop build outlined -
    ahead of "Sign in", the entry's description as the button's title;
    `components/custom/lms-footer-section.tsx` one link per shown app in
    place of the single "Get the app".
  * The base_sdk floor moves from 1.14.0 to 1.18.0: `HeaderMenuLink`'s
    `description` and `icon`, the `HeaderMenuIcon` set `LandingApp.icon`
    is typed as, and the panel that draws them ship there; against
    1.14.0-1.17.0 the fields are type errors. `manifest.json` `requires`
    is unchanged in members; its notes for `header-menu.ts` and
    `header-menu.tsx` name the new floor.
* The web does not play lessons; it asks for the app. Ray, 2026-09-09:
  "supacharge web doesnt play lessons or whatch libray but you should be
  able to watch schedule if you are logged in. for attending lessons it
  should ask you to download app on phone or download desktop app" -
  because "we make things to apps so it will mean waiting on downloading
  those assets to users browser before play. so they will be able to do
  other things like partner loging in to check his students, or student
  wanting to pay or update details on the go".
  * What the web half shipped: ONE playback surface,
    `app/handson/all/lms/courses/[courseName]/learn/[lessonId]/page.tsx`
    (react-player over `video_url`/`youtube`, the EditorJS body, the
    discussions, anti-skip completion); NO library or watch route; the
    schedule as the lms home, `app/handson/all/lms/page.tsx`
    (`LMS_LANDING_CONFIG.home.url`), whose Upcoming Live Classes come from
    `lms.lms.api.get_my_live_classes`.
  * Replaced: the lesson route still resolves (the `learn/` layout 404s only
    for a missing course) but now renders the new
    `components/custom/lms-download-app.tsx` - the landing's "Get the app"
    heading, one line from Ray's brief ("Lessons are attended in the app.
    Download the app on your phone or download the desktop app."), and one
    button per `LMS_SHOWN_APPS` entry with its description (Android APK,
    desktop; iOS never reaches it) plus a "Back to course" link. The
    player is moved whole to
    `learn/[lessonId]/_components/lesson-playback.tsx`, flagged NOT USED
    ON THE WEB, and nothing imports it, so react-player stays out of the
    web bundle. `react-player`, `@editorjs/*` stay in `dependencies` for
    it.
  * Schedule: kept as it is. The lms home and every lesson route sit under
    `/handson`, which auth_sdk's `middleware.ts` matcher already gates
    (`auth.config.ts`: `isOnHandsOn && !isLoggedIn` returns false), and
    `app/page.tsx` sends an anonymous `/` to `/landing`; no new auth
    mechanism. Gap, reported not built: the Flutter schedule reads
    `replay.api.get_upcoming_sessions`
    (`replay/frappe/src/tenant/replay/api/get_upcoming_sessions.py`), a
    different feed from the web dashboard's live classes.
  * Account surfaces the web keeps, untouched: profile and details update
    (`me/profile/page.tsx`, `updateProfileAction`), batches, courses,
    quizzes, assignments, jobs. Gaps, reported not built: no partner
    "my students" view and no signed-in billing/pay page on the web
    (paying is the landing's pricing section via
    `LANDING_CONFIG.planSignupUrl`).
* `tests/test_landing_apps.py` (new; stdlib + node
  `--experimental-strip-types`, the shape base_sdk's own tests take):
  `LMS_APPS` lifted out and read under node - the shown ids are exactly
  `android` and `desktop`, `ios` is present with `shown: false` and no
  surface names it, every href is https, the labels and icons are the
  ones above; the header menu, hero, footer and prompt read
  `LMS_SHOWN_APPS` and never `LMS_APPS`; the lesson route renders the
  prompt and imports no player while the flagged playback file still does;
  `home.url` is under `/handson/` (the gated prefix); manifest version,
  CHANGELOG head and `LMS_LANDING_VERSION` agree; the manifest notes name
  the 1.18.0 floor. `LMS_LANDING_VERSION` is 1.12.0 (it had drifted to
  1.9.0).

## 1.11.0

* The social card shows a still from the tour. Ray, 2026-09-09: the link
  preview shows a still from the tour, not only the wordmark - and base_sdk
  1.16.0 gave `SiteMetadataCopy` the two fields for it: `still`, a portrait
  screenshot the generated 1200x630 preview draws 372px wide inside a phone
  bezel on the card's right half, and `stillAnchor`, where that phone hangs
  from (`"bottom"`, the default, sets the bezel 72px under the top edge and
  lets the phone bleed off the bottom so the screen's header shows; `"top"`
  hangs it from the top edge for a bottom-sheet screen).
  * `components/custom/landing/lms-site-metadata.ts` adds both fields to its
    own `LmsSiteMetadata` shape (still no import from base's file, for the
    reason 1.10.0 gives) and registers `still: "/brand/social-still.png"`
    with `stillAnchor: "bottom"`. Against base_sdk 1.15.0 the registry has
    neither field and lays the rest over the default unchanged, so the
    base_sdk floor stays 1.14.0; the still itself needs >= 1.16.0.
  * `templates/public/brand/social-still.png` (shipped by the existing
    `templates/public/brand -> public/brand` install, served at
    `/brand/social-still.png`) is ONE chapter of the app's guided tour -
    `marketing/tour/screenshots/06-schedule.png` in RokctAI/supacharge, the
    "Today, sorted" schedule screen, header-first, hence `"bottom"` -
    downscaled from the RAW 1080x1920 frame to 744x1323 (2x of the drawn
    width) as a lossless BOX resample, 162,213 bytes, smaller than the
    source. The canonical copy is `lms/team/marketing/tour/renders/
    social-still.png`; its README names the source chapter.
  * The chapter is ONE value: `STILL_CHAPTER` at the top of the `sync` job in
    `.github/workflows/sync_team_assets.yml` (default `06-schedule`). A new
    step there runs `lms/team/scripts/tour_still.py`, which pulls that
    chapter from RokctAI/supacharge main (public today; the MONOREPO_PAT the
    other cross-repo workflows use is read when present, else the built-in
    token, no new secret) and writes both copies ahead of the persona sync,
    and the commit step stages them alongside the synced trees. The still
    lives under `lms/team/marketing/` deliberately: `sync_team_assets.dart`
    excludes that root, so a web social-card still never lands in the
    Flutter bundle the persona sync also feeds, which is why the script
    writes the shipped copy itself rather than leaning on the sync. Flipping
    to `02-auth_login` is that one value plus `stillAnchor: "top"` in
    lms-site-metadata.ts, as the README and the script's docstring say.

## 1.10.0

* The testimonials are rokct.ai's auto-scrolling row. Ray, 2026-09-09:
  Supacharge is to inherit rokct.ai's auto-scrolling testimonials - and
  base_sdk 1.14.0 made that one component every shell can render,
  `components/custom/landing/testimonials-marquee.tsx` (the marquee that
  pauses under the pointer and stands still under prefers-reduced-motion,
  importing base's `app/styles/rokct-marquee.css` itself so the host edits
  nothing).
  * `components/custom/lms-testimonials-section.tsx` keeps its frame and
    heading and renders `TestimonialsMarquee` over
    `LMS_LANDING_CONFIG.testimonials` in place of the card grid. The card is
    re-themed through the marquee's `cardClassName` prop - `sc-card` for the
    surface, border and radius, the same `p-6`, plus the `w-[350px] shrink-0
    h-full` the track needs so one third of it is exactly one copy of the
    quotes - and the edge fades through `fadeClassName`
    (`from-[var(--sc-card-alt)]`, the section's own ground).
  * The words inside the card are the marquee's and painted zinc with no
    prop to change them, so `components/custom/landing/lms-theme.css`
    re-paints them from outside through the `sc-marquee` / `sc-marquee-card`
    classes the section adds - the quote, author and role in the card's ink,
    the avatar disc and the rule above it in the card's stroke - exactly the
    way the hero frame has been re-painted through `#hero` since 1.2.0.
  * A `[[TOKEN]]` quote is still shown bare, never wrapped in quotation
    marks and dressed up as somebody's words; what it loses is the
    monospace/star styling of the old per-card branch, because the marquee
    styles every card alike. All five items are still the PLACEHOLDER
    stand-ins 1.8.0 describes.
  * The `.sc-row` swipe row is gone from this one section: the marquee is a
    single horizontal row at every width, so nothing is stacked below 640px
    and there is nothing to swipe. Every other section keeps its row.
* The new/soon pill `components/custom/lms-floating-nav.tsx` draws beside a
  badged entry is now base's ONE `components/custom/menu-label.tsx`
  (`MenuLabel`: bg-primary with black text, Ray, 2026-09-09: "use primary
  color and text in black") instead of this file's own `--sc-primary` span.
  The header is base's since 1.14.0 and renders `lms-header-menu.ts` inside
  it with that same label, so the nav and the header can no longer show two
  different pills; on Supacharge the shell's `--primary` is the same orange.
* `components/custom/landing/lms-header-menu.ts` says why `testimonials` is
  still not in the header in words that are true: the section stopped
  rendering `[[TESTIMONIAL_n_QUOTE]]` tokens in 1.8.0, but its five quotes
  are stand-ins rather than real customers, and the header points only at
  sections whose words are. No entry was added. Its opening comment also
  notes that since base_sdk 1.14.0 the menu renders inside the header, not
  as a row under the shell's own.
* New `components/custom/landing/lms-site-metadata.ts`: Supacharge's site
  metadata - siteName, url, `<title>`, tagline, description, keywords,
  `en_ZA`, and the wordmark as the logo base draws into its generated
  Open Graph / Twitter preview image - default-exported for base_sdk
  1.15.0's site-metadata registry and registered with one integrations line
  at `// @rokct-sdk-site-metadata-start` in
  `components/custom/landing/site-metadata.ts`.
  * That registry is OPTIONAL in this release's base floor. Against
    base_sdk 1.14.0 the target file does not exist and
    `sdk_installer_base.py update_integrations()` prints "Integration
    target not found" and skips the line (the composer's missing-target
    rule), so the module installs and sits unused.
  * For the same reason the module declares the shape it fills
    (`LmsSiteMetadata`, the `SiteMetadataCopy` fields) instead of
    importing base's type: an `import type` of a file that is not on disk
    is a compile error, and a shell on 1.14.0 must still build. The
    registry's own `load` signature checks the default export structurally
    when base 1.15.0 is present.
* base_sdk floor: >= 1.14.0 (was 1.13.0). The header that renders the
  registered menu, `menu-label.tsx` and the marquee ship together there;
  `requires` lists `components/custom/menu-label.tsx`,
  `components/custom/landing/testimonials-marquee.tsx` and
  `components/custom/landing/site-metadata.ts` (the last one optional, as
  above), and the manifest's per-file notes say which base version carries
  each.

## 1.9.0

* The landing page now says it is for IEB students as well as CAPS students.
  Ray, 2026-09-09: "its joining it. though i havent added tutors and
  assistants of IEB but since ieb extends caps i can use same team" - IEB
  joins CAPS rather than sitting beside it, and the same team serves both.
* What makes that true is the curriculum, and only the curriculum. IEB schools
  sit the National Senior Certificate on the same DBE CAPS curriculum
  (`factory/lessons/curriculum/IEB/README.md`: "the IEB teaches the same CAPS
  content"); what differs is how the IEB assesses it - its own Subject
  Assessment Guidelines, its own papers, its own pacing. So every line here
  claims shared CONTENT and nothing about assessment.
  * `subjects.eyebrow`: "Subjects built on CAPS" -> "Built for CAPS and IEB".
  * `subjects.blurb` and the "What is Supacharge?" FAQ answer keep the CAPS
    teaching plan they already named and add, in the same breath, that it is
    the curriculum IEB schools teach too. Neither drops CAPS: the annual
    teaching plan is a CAPS document, and pretending otherwise would trade one
    inaccuracy for another.
  * The Subjects feature card loses one word - "Browse every CAPS-aligned
    subject you take" -> "Browse every subject you take". A card that only
    lists what the student takes never needed to name a curriculum, and the
    shortest honest line is the one that claims nothing.
* One new FAQ item, "Does this work for IEB?", carries the whole answer rather
  than stretching the other lines to imply it: the shared curriculum, then
  "We don't include IEB past papers."
  * That last sentence is not a caveat to be tidied away later. It is what
    keeps the rest of the section true, because there is no IEB assessment
    layer in the product to point at: the published lesson indexes carry zero
    IEB rows, the index builders read the CAPS root, and `lms_course` has no
    curriculum field, so a student who picks IEB today gets CAPS lessons under
    an IEB badge.
  * It says the papers are NOT INCLUDED, not "not yet". Ray, 2026-09-09: "we
    cant do practice as we dont have permission for past papers for IEB". The
    block is permission the company does not hold, so a line that hinted at a
    future would be its own untruth - a different one from the one this change
    removes.
* Deliberately absent, and each one for a reason: no "IEB-aligned", no "built
  for the IEB exam", no IEB past papers offered, no IEB mark, weighting or
  paper-structure figure, and nothing implying a selectable IEB lesson set.
  The repository contradicts all of them today, and IEB assessment material
  additionally cannot be reproduced commercially without written permission
  (`factory/lessons/curriculum/IEB/SOURCES.md`).
* The team is untouched. `lms/team/**/CAPS/` and `public/team/**/CAPS/` are
  identifiers, not copy - read by `sync_team_assets.dart`,
  `build_tutor_catalog.py`, the manifests, CI and the live `/team/...` image
  URLs - and Ray has confirmed the CAPS team serves IEB, so renaming them
  would break served assets for nothing a visitor can see.
* The Dart half moves with this one. `lms/dart/templates/tour/lms.tour.yaml`
  carried two of these strings verbatim on the `courses` step; both are
  reworded to the web's new wording (Dart manifest 1.16.7 -> 1.16.8) so the
  guided tour, its stills and the site do not drift apart. Step key and route
  are unchanged.
* Version-only side effects: `manifest.json` 1.8.0 -> 1.9.0 and
  `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` follows it, as it must. No
  new `base_sdk` seam and no new floor - the highest this SDK already requires
  is base_sdk >= 1.13.0 (the header-menu registry), which core `main` carries.

## 1.8.0

* Cuts the Supacharge landing's height on a phone by laying most of its card
  sections out as ONE swipeable row instead of a column of cards. Ray,
  2026-09-09: "actually most cards should be one row in mobile. even subjects
  cards", and the reason behind it: "im avoiding a long scroll". The long
  scroll is the complaint; the row is only how it is answered, so the sections
  were picked by how much height each one actually costs stacked.
* `components/custom/landing/lms-theme.css` grows one class, `.sc-row`, and
  every converted section adds it to the grid it already has. It is the row
  `.sc-deck` above it already was - snap so a swipe lands on a card rather
  than anywhere, `scroll-snap-stop: always` so a fling cannot skip one, the
  scrollbar hidden because the next card's own edge is the "there is more"
  signal, and a card sized `calc(100% - 1.75rem)` so that edge shows.
  * A class, not the `lms-card-deck.tsx` component, because these sections
    want only the row. The deck brings page dots, two arrows and the JS drag
    `lms-tutors-section.tsx` needs; here that JS would be the thing standing
    between a tapped plan card and its flip. The scroll is the browser's own,
    so a tap stays a tap and `lms-plan-card.tsx` keeps flipping inside the row.
  * Phones only, and mechanically so: the rules live in one
    `@media (max-width: 639.98px)` block. Every grid that takes the class was
    already a single column below 640px, so it drops the `grid-cols-1` that
    said so and leaves no `grid-template-columns` for the column flow to
    fight; a section whose own break is `md:` pins `sm:grid-cols-1` in its
    place so the 640-767px band keeps the explicit single column it had.
    Measured at six viewports, every section is pixel-identical from 640px up.
* Converted, in order of the height each one was costing (measured at a 390px
  viewport, real card copy): features 1472px -> 186px, subjects 1124px ->
  222px, pricing 998px -> 338px, the session steps 922px -> 346px,
  testimonials 1070px -> 418px, partners 618px -> 278px. About 4400px of
  page - some five phone screens of thumb - comes off the landing.
  * Pricing is in rather than out. Stacked plan cards are among the tallest
    things on the page, and a row of them is how the app's own plan deck
    reads; side-by-side comparison is what the grid is for from 640px up,
    where there is width to compare in.
* Left stacked, deliberately: the three FACTS under the session steps (bare
  paragraphs, not cards - prose in a snap row reads as broken), the FAQ (an
  accordion, already short while collapsed, and a row of expanding panels
  would fight itself) and the footer link list (not cards). The tutors
  section is untouched on Ray's own say-so - 2026-09-09: "tutor cards already
  looks great" - and needed nothing anyway: it has been the `lms-card-deck.tsx`
  deck since 1.2.0, the same request he made of it on 2026-09-08.
* The testimonials row now holds FIVE items instead of three, on Ray's call -
  2026-09-09: "i need you to add 2 more so when i replace i will replace all.
  right now is about the design". The point is the layout: five is the length
  the real row will be, so the swipe row and the desktop grid are judged at
  that length rather than at three.
  * All five are PLACEHOLDER stand-ins and `LMS_LANDING_PLACEHOLDERS` now says
    so by name - Naledi, Shireen, Sipho, Lerato, Yusuf - and asks for ALL FIVE
    to be replaced, not three. That registry row is the only thing standing
    between a stand-in and a reader who assumes it is a customer, so it had to
    grow with the section: two genuine-looking quotes added under a note that
    counted three would have read as two real ones.
  * The two new entries are written in the same register as the first three -
    a first name, a role, no surname, no school, no employer, no company, so
    nobody in them is a traceable person - and, like the others, carry no
    mark, percentage or measured outcome. Each describes something the product
    does and the page already claims: tomorrow's recording of a missed session
    (`sessions.facts`) and the two-teacher format. Neither says anything about
    who answers a question during the break, a mechanic the page states in one
    place (`sessions.steps`) and a testimonial has no business restating.
  * Desktop grows by one ragged row and is otherwise untouched: the grid is
    still `md:grid-cols-3`, so five cards read as three then two.

## 1.7.0

* Gives Supacharge's landing page a HEADER MENU, which answers the half of
  Ray's "menus in header and footer are not injected" that was actually
  missing. The footer menu was not: `lms-footer-section.tsx` has rendered
  `LMS_LANDING_CONFIG.footer.links` - Sessions, Subjects, Tutors, Partners,
  FAQ, plus the two auth links and the app link - since this SDK shipped its
  footer. The HEADER carried only the wordmark, the theme toggle and the two
  auth links, and this SDK could not change that: `components/custom/header.tsx`
  is the host shell's own file (base_sdk `requires`), so no SDK may ship it.
  base_sdk 1.13.0 added the seam and this registers into it.
* `components/custom/landing/lms-header-menu.ts` is Supacharge's menu,
  registered with one line at `// @rokct-sdk-header-menu-start`. It names
  SECTION IDS and nothing else - `sessions`, `subjects`, `tutors`,
  `features`, `partners`, `pricing`, `faq`, in the page order the sections'
  own `meta.order` already puts them in, so reading down the menu is reading
  down the page.
  * No labels and no hrefs. base_sdk resolves each id against the page's live
    nav, so the word on screen and the Partners `new` badge come from each
    section's own `meta.nav` - one place to edit when a section stops being
    new, and no second list to fall out of step.
  * `pricing` is the entry that shows why ids beat hrefs: `lms-pricing.tsx`
    declares `renders: ({ plans }) => showsPricing(plans)` and draws nothing
    when the platform returns no plan rows. On such a render base_sdk drops
    the header entry too, instead of offering a link to an anchor that is not
    on the page.
  * `testimonials` is deliberately left out while
    `lms-testimonials-section.tsx` is still rendering
    `[[TESTIMONIAL_n_QUOTE]]` placeholder copy. The header is the most
    prominent thing on the page, so it points at finished sections only; the
    section keeps its floating-nav stop in the meantime.
  * No fixed `links`. Sign in and sign up are already in the host header
    beside the row, and the app download - a real URL now, not the old
    `[[PLAY_STORE_URL]]` token - points off-site to a GitHub releases page,
    which the footer already carries. The header is where a visitor looks to
    move around THIS page, so it stays in-page only.
* Corrects what the session break step claims the assistant DOES. Ray, reading
  the live page: "assistant doesnt answer questions but read them out to tutor
  to answer before handing over to the next tutor". The step read "Thandi,
  Bianca or Mandy keeps time, answers the questions you would rather not ask
  out loud, and hands over", which is wrong about the product - the assistant
  does not answer anything. It now reads "Thandi, Bianca or Mandy keeps time,
  reads out the questions you would rather not ask out loud for your tutor to
  answer, and hands over to the next tutor." Ray's words, one sentence of
  `LMS_LANDING_CONFIG.sessions.steps`; the step number, the "about 5 minutes"
  duration and the "Break - the assistant" heading are untouched.
* `LMS_LANDING_VERSION` in `lms-footer-chrome.ts` follows `manifest.json` to
  1.7.0. Its own doc comment asks for the two to be kept in step, and 1.7.0's
  header-menu work had moved the manifest without it, which would have printed
  "VERSION 1.6.0" in the footer of a 1.7.0 landing.

## 1.6.0

* The landing page's footer ended on a bare legal line while rokct.ai's
  footer ends on a row: the copyright on the left, a status indicator and the
  version string on the right. Ray asked for Supacharge to carry the same
  row. It now does - and through base_sdk's shared `FooterChromeRow`
  (base_sdk >= 1.12.0), not a copy of rokct's host file, which would have
  made generic page chrome a third copy. `lms-footer-section.tsx` renders it
  in place of `<p>{config.legal}</p>`, keeping the section's own divider and
  spacing by handing them in as `className`.
* `components/custom/landing/lms-footer-chrome.ts` is Supacharge's half of
  that config, in its own file because `lms-landing-config.ts` holds product
  COPY - the words of each section - and none of this is copy. It names the
  legal entity the row puts in the copyright line (the same company
  `LMS_LANDING_CONFIG.footer.legal` names, now rendered in the platform's own
  `© Copyright <year> - <holder>` shape, which supersedes that field for
  rendering) and the version, `NEXT_PUBLIC_APP_VERSION` first and this SDK's
  own version otherwise - this SDK ships the page the row sits in, so keep
  `LMS_LANDING_VERSION` in step with manifest.json on each release, the same
  hand-maintained arrangement rokctai_frontend has with its version.json.
* THE STATUS COMES FROM THE TENANT, with control as the fallback. Ray asked
  for control "unless tenant can give status too", and it can: base_sdk's
  `api.system.api_status` is `allow_guest=True` and Supacharge's backend
  composes base_sdk's frappe half, so this tenant already answers
  `{status: "ok" | "maintenance", version, user}` to a signed-out visitor -
  and it can report ITS OWN maintenance window, which the control plane
  cannot do on its behalf. base_sdk probes the tenant first and falls back to
  `control:get_versions` (what rokct.ai reads today) when the tenant cannot
  be reached, and `ROKCT_STATUS_SOURCE` pins either one per deployment.
  Nothing here names a cmd: the probe order is base_sdk's and the shell's.
* The dot speaks in Supacharge's own colours - `var(--sc-success)`,
  `var(--sc-star)`, `var(--sc-danger)` from `lms-theme.css` - rather than
  base_sdk's default green/amber/red literals. Deliberately NOT the brand
  orange: an orange dot on an orange page carries no signal. Everything else
  in the row (the copyright line, the pill, the version) inherits the
  footer's own ink and ground, so the row is the same shape as rokct.ai's
  without borrowing its yellow.

## 1.5.2

* The header's theme toggle flipped the header and nothing else. Ray
  (2026-09-08): "theme toggle gets respected by header only". `lms-theme.tsx`
  pinned the mode: its mount effect ended `else root.classList.add("dark")`,
  so whatever the host had decided, the landing put `dark` back. The toggle
  did work - next-themes swapped the class on `<html>`, the host-owned header
  and every `dark:` utility followed it - and then the landing's own class won
  the rest of the page back. It now only supplies a DEFAULT: `dark` goes on
  when neither `dark` nor `light` is present, which is nobody having chosen,
  and an existing choice is left alone. Supacharge's landing stays dark out of
  the box; it is no longer dark against the visitor's wishes.
* There were two theme mechanisms and only one of them was ever written. The
  tokens' light set lived behind `.sc-landing[data-sc-theme="light"]`, and
  nothing in any repo set `data-sc-theme` - not the shell, not base_sdk, not
  this SDK, which only ever read it. So the attribute was unreachable and the
  light tokens were dead CSS: flipping the toggle switched Tailwind's `dark`
  class off, the header and base_sdk's chrome changed, and the landing held its
  dark `--sc-*` values because the one selector that could have changed them
  keyed on an attribute with no author. Two mechanisms that cannot agree is the
  actual bug, so there is now one.
* That one is Tailwind's `dark` class on `<html>`, which the host already owns:
  `darkMode: ["class"]` reads it, next-themes writes it, and it is the only
  theme signal that crosses the SDK boundary. The light set is keyed on
  `html.sc-landing:not(.dark)`, so the `--sc-*` tokens and every `dark:`
  variant in base_sdk's hero, nav and footer flip off the same class, in the
  same paint. Being pure CSS, the sections re-theme the instant the toggle
  fires rather than on the next reload, and there is no state to re-render or
  keep in step.
* `data-sc-theme` survives as a derived mirror of that class - written by
  `lms-theme.tsx`, read by nothing - for anything that would rather match an
  attribute than a class. A `MutationObserver` on `<html>`'s `class` keeps it
  accurate while the landing is mounted; it watches `class` and writes only
  `data-sc-theme`, so it cannot retrigger itself, and it is disconnected on
  unmount with the attribute restored to whatever it was.
* Light mode needed no recolouring to be legible: every `--sc-*` consumer
  already goes through the tokens, and the ten literal `text-white` /
  `bg-white` spots in the sections all sit on the orange primary or on the
  black gradient over a tutor portrait, where white is correct in either mode.
  No base_sdk change was needed either - its hero, nav and footer already
  state both sides of every colour (`bg-white dark:bg-black`), and the `dark`
  class they read is the seam, so the SDK boundary did not have to move.

## 1.5.1

* Pricing is a stop on the landing's floating nav again (Ray, 2026-09-08:
  "pricing not injected so floating nav doesnt have it"). It had none
  because `lms-pricing.tsx` carried `nav: []` on purpose: the section hides
  itself when the platform returns no plan rows, `meta.nav` is static and
  read before the section renders, and a fixed Pricing entry would then
  have left a tick that scrolls nowhere - worse than no tick at all.
* base_sdk >= 1.11.0 settles that with `PageSectionMeta.renders`, a
  predicate over the page facts the section is handed anyway. So the
  section now declares a real `{ id: "pricing", label: "Pricing" }` entry
  together with `renders: ({ plans }) => showsPricing(plans)`, and the host
  asks that once: with plans it renders the section AND lists the stop,
  with none it drops both. The tick appears exactly when there is something
  to scroll to.
* `showsPricing()` is the section's own render guard, not a second copy of
  the test - `LmsPricing` returns null on the same call - so the stop and
  the section cannot drift apart. `anchor: "pricing"` stays, naming the DOM
  id if the entry is ever taken away again.
* Nothing here changes what the page shows today: the section is empty on
  supacharge.app because the plans come back empty, which is an
  environment matter on the deploy (`ROKCT_BASE_URL`) and not this file.
  This is the half that was still wrong once the plans arrive - with them
  present the nav now has its Pricing stop, and without them it still has
  none.

## 1.5.0

* The floating nav can flag an entry NEW or coming SOON, and Partners is
  flagged NEW. rokct.ai has worn those little pills in its header menu for
  a long time and Supacharge had no way to say the same thing, because the
  only nav vocabulary a section had was `{ id, label }`.
  * base_sdk 1.10.0 adds `badge?: "new" | "soon"` to `LandingNavItem`, so a
    section says it on the entry it already registers in `meta.nav`. This
    SDK does two things with that: it renders it, and it sets exactly one.
  * `lms-floating-nav.tsx` draws the pill inside the hover tooltip, beside
    the label, because the label is the only text the nav has - the resting
    state is a 2px tick. Same geometry as the rokct.ai header badge (9px,
    bold, uppercase, tight tracking, full radius) but painted
    `--sc-primary`, not the header's hard-coded `bg-yellow-400`: yellow is
    a rokct accent and Supacharge is orange, so the badge reads from the
    same token as every other accent on this landing and follows the light
    theme with them. The badge word also joins the button's `aria-label`,
    since the pill itself only appears on hover.
  * `lms-partners-section.tsx` sets `badge: "new"` on its own entry (Ray,
    2026-09-08: "new partners for now"). Nothing else on the page is
    flagged, and no other file knows Partners is the flagged one - the
    section drops the flag when it stops being true.
* Requires base_sdk >= 1.10.0. Composed against an older base_sdk the field
  does not exist and the section's `meta.nav` fails to typecheck, so
  base_sdk 1.10.0 must land first.

## 1.4.3

* The testimonials section renders three testimonials. **They are placeholder
  content - Naledi, Shireen and Sipho are stand-ins, not real customers.**
  1.4.2 had switched the section off entirely; Ray ruled against that
  (2026-09-08: "fake them", "its worse with placeholders than fake", "i want
  it to look good will update testimonials later"), so it is back on with
  copy that reads as finished, and he will replace the entries with genuine
  quotes. No source carries a real quote yet.
* They are written to the rule the rest of this file follows even so: each
  describes experience of something the product actually does - the private
  break the session assistant holds, the partner's weekly attendance report,
  the same topic taught twice by two teachers - and none carries a mark, a
  percentage or any measured outcome. There is no result claim in them for
  the product to have to stand behind, which is the half of this that would
  be hard to undo later.
* `LMS_LANDING_PLACEHOLDERS` keeps its testimonial row rather than dropping
  it, because the need for genuine quotes is real and still unmet. The row
  now names the three stand-ins explicitly and says to replace all three and
  then delete the row, so whoever picks this up knows exactly what is on the
  page. The config comment above the entries says the same thing.
* `lms-testimonials-section.tsx` needed no logic change - it renders whatever
  the config carries - only an accurate header comment. Its `isPlaceholder`
  branch stays for the `[[TOKEN]]` state the section used to be in.

## 1.4.2

* The pricing section's partner line rendered the literal
  `[[PARTNER_DISCOUNT]]`. Ray (2026-09-08) confirmed the documented number,
  so it now reads "Link an accountability partner and pay R249 a month
  instead of R299." Both prices, not the bare saving: the token sat in "pay
  [[PARTNER_DISCOUNT]] less each month", where the substitution is the R50
  gap rather than the R249 price, and "pay R249 less each month" would have
  been wrong by a factor of five. Naming both numbers cannot be misread, and
  it suits a section that opens "no surprises". Sources agree:
  `supacharge-business.md` section 3 (R299 standard, R249 with a partner,
  "R50/month discount") and `supacharge-subscription-tiers-proposal.md:64`
  ("a flat R50 partner" discount, matching the backend's charging logic).
* The testimonials section is `null` and renders nothing, replacing the three
  `[[TESTIMONIAL_n_*]]` triples. No source carries a real quote, and the
  heading is "From students, parents and teachers", so the section stays off
  the page rather than showing tokens. (Superseded in 1.4.3, which fills it
  with placeholder copy on Ray's instruction.)
* Assistant cards carried no bio, so Thandi, Bianca and Mandy read as bare
  names beside twelve tutors who each have one. The card was never the
  problem: `lms-tutor-card.tsx` already reads `bio` off either persona and
  renders it - clamped to three lines over the portrait, in full on the back
  - and its props type already allowed `bio?: string` on an assistant. The
  `Assistant` interface simply never declared the field and the config never
  set it, so the guard `{bio && ...}` saw an empty string. `Assistant` now
  carries an optional `bio` and all three entries have one, which needed no
  component change at all.
* The bios say what each assistant actually does, from the persona folders
  under `lms/team/assistants/CAPS` - intro, timekeeping (halfway, five-minute
  warning, wrap-up), the break handover and the signoff, the same nine
  scripts for all three. All three do one job for their own grade, so each
  bio names that job rather than inventing a personality per assistant;
  `supacharge-characters.md` is explicit that Bianca is a second identity for
  the same role and not a separate character. Nothing claims office hours
  (conditional, and not what the shipped scripts cover), nothing calls them
  AI (the same doc: "not marketed as AI"), and nothing carries a statistic.
* `LMS_LANDING_PLACEHOLDERS` drops the `[[PARTNER_DISCOUNT]]` row now that it
  is answered. The testimonial row stays, because the need is real and still
  unmet.

## 1.4.1

* "Get the app" pointed at the literal string `[[PLAY_STORE_URL]]`, live on
  the hero and in the footer - both read `LMS_LANDING_CONFIG.app`. There is
  still no Play listing to point at (the deploy lane has never run), so Ray
  (2026-09-08) answered the token with the repo: "use repo link to apk". It
  now goes to `https://github.com/RokctAI/supacharge/releases/latest`, the
  release page the Android APK is published to.
* The releases PAGE, not a `releases/latest/download/...` asset link: the
  workflow names each APK for its version (`app-v1.2.9.apk`,
  `app-v1.2.8.apk`), so no fixed asset filename resolves and the direct form
  would 404 on the next release. The page always shows the newest release,
  so the landing never needs re-editing per release. It also lists the .aab
  and the Windows build, and lets a visitor read the release notes before
  taking a 127 MB download.
* `LMS_LANDING_PLACEHOLDERS` drops the `[[PLAY_STORE_URL]]` row - the list
  is the outstanding set, and this one is answered. `[[PARTNER_DISCOUNT]]`
  and the three testimonial triples are still open and still render as
  tokens.

## 1.4.0

* The pricing section shows SUPACHARGE's plans. It rendered nothing at all:
  `lms-pricing.tsx` hides itself on an empty list, and the list was always
  empty because base_sdk's landing host prefetched
  `LANDING_CONFIG.plansQuery` - the platform's `Subscription Plan` catalog,
  the plans on which someone RUNS an LMS (USD 20 a month, USD 200 a year;
  `lms/frappe/src/tenant/fixtures/Subscription_Plan/LMS-*.json`). Right for
  rokctai_frontend, wrong for a learner, and unreadable as a guest either
  way.
  * `components/custom/landing/lms-plans-query.ts` registers this tenant's
    own catalog into base_sdk 1.9.0's plans-query seam
    (`// @rokct-sdk-plans-query-start`), one line through this manifest's
    `integrations`. The query is a gateway `cmd` like every other call this
    SDK makes - `api.lms.public_plans`, the rlms module's own
    whitelisted-method alias (`lms/frappe/manifest.json`) for
    `rlms.api.billing.public_plans` - never a dotted method URL.
  * `rlms.api.billing.public_plans` is the new guest-readable half, and it
    is deliberately NOT `plans()` opened up: that answer carries the partner
    monthly rate, the programme window dates and the `assistant_chat` /
    `holiday_access` entitlement flags, and it SEEDS records on the way
    through. The public read writes nothing and returns only the six fields
    the cards display, for ACTIVE, PRICED plans. No doctype permission is
    widened - a guest still cannot read `LMS Plan` generically, only this
    projection of it.
  * The plans are the seeded launch catalog, unchanged and un-invented:
    R299 a month, R2,990 a year (two months free) and R449 for the Holiday
    Programme. They arrive as records, so the owner's edits show on the page.
  * `lms-pricing.tsx` now reads three periods, exactly as the Flutter plan
    sheet does (`plans_sheet.dart` / `lesson_plans.dart`): monthly, yearly,
    and a ONE-OFF that is neither. The monthly/yearly switch moves between
    the recurring terms only; the Holiday Programme stands in both positions
    and is quoted "· once off" (`LMS_LANDING_CONFIG.pricing.labels.onceOff`,
    the app's own wording) instead of being mislabelled "/month" by whatever
    term it sits beside.
  * A misaimed base URL can no longer misprice the page. `ROKCT_BASE_URL`
    pointed at the CONTROL site used to answer the generic query with the
    control plane's tenant plans - a learner quoted USD 20 to run an LMS. A
    control site serves only `control:`-prefixed cmds, so this cmd cannot be
    answered there: the call fails, the plan list is empty and the section
    hides. The worst case is now no prices, never someone else's.

## 1.3.0

* The tutors section is a swipeable deck, not a grid that wraps (Ray,
  2026-09-08: "the tutor cards can still be a deck that take one row and
  can be swipped like in dart"). `landing/lms-card-deck.tsx` is lms/dart's
  `CardDeck` (`presentation/widgets/card_deck.dart`) as the web reads it:
  ONE row, the next card's edge always in view - the sliver the approved
  mockup asks for in as many words ("the next card's edge stays slightly
  visible at the screen edge", `lms/docs/ui-reference/subscription_cards.html`)
  and the 13 px the Flutter deck fans its second card out by; exactly one
  card per swipe (`scroll-snap-stop: always`, the deck's own
  onNext/onPrevious past a 30%-of-width threshold); `PageDots` under the
  row, the live card a stretched pill and the rest dots over 250 ms, the
  same signal onboarding, tutor discovery and the plans sheet all use; and
  the deal's swipe hint, a 46 px nudge over 420 ms the first time the row
  is seen, "showing it's swipeable without the student having to guess"
  (`CardDeck._hint`), skipped under `prefers-reduced-motion` or once the
  reader has scrolled it. Twelve tutors held three or four grid rows and
  the three assistants another; each is one row now. Web rather than
  Flutter: touch and trackpad are the browser's own scrolling, a mouse
  drags the row and a press that turned into a drag is swallowed so a drag
  never flips a card, the arrows and the Arrow / Home / End keys move it a
  card at a time on a desktop, and the scrollbar is hidden (`.sc-deck` in
  `landing/lms-theme.css`). The deck does not wrap the way the Flutter one
  does - a scrolled row has real ends, so the arrows disable there. The
  cards are untouched: the deck owns the row and never the card, so the
  flip still turns exactly as it did. `TutorsConfig` gains `deck` and
  `assistantsDeck` (`DeckLabels`: the row's accessible name, its two
  controls and the caption under it).

## 1.2.0

* The tutors and pricing sections render the app's cards, flip included
  (Ray, 2026-09-08: "bring tutor and subscription cards to nextjs so can
  see their images and flip them"). `landing/lms-flip-card.tsx` is the
  primitive: the same rotateY flip as lms/dart's `CardDeck` (420 ms, back
  counter-rotated), turned by click, Enter or Space on the focused card,
  by hover on a fine-pointer device (a click pins it), and a crossfade
  instead of a rotation under `prefers-reduced-motion`; the hidden face is
  `inert`. `landing/lms-tutor-card.tsx` ports `TutorCard`/`TutorCardBack`:
  portrait front with the Tutor/Assistant and grade badges, name,
  "title · subject", three lines of bio and "Know <name>" (flips only);
  bio, Style and Rating facts and "Start with <name>" (to sign-up) on the
  back, initials when no render ships. A rating shows only when a real
  number exists - none does yet, so the entries carry none.
  `landing/lms-plan-card.tsx` ports `_PlanFamilyCard` with a back the
  Flutter card does not need: price and description front, the row's
  feature list and the Choose action back, "Most popular" on the middle
  plan. `lms-tutors-section.tsx` (30) lays the twelve tutors and three
  assistants out as these cards and now reads the page's `signupUrl`;
  `lms-pricing.tsx` (60) hands each prefetched plan row to a plan card.
  `Tutor` gains `slug`, `style`, `grades`, `rating?`; `Assistant` gains
  `slug`; `TutorsConfig.cards` and `pricing.labels` carry the cards' words.
* Team images ship with the Next.js build (Ray, 2026-09-08: "we already
  have script that copies team to dart's template/assets, it can do the
  same for nextjs"; "if in dart assets are in lms, they should also be in
  lms in nextjs"). `lms/dart/tool/sync_team_assets.dart` - the one tool
  `.github/workflows/sync_team_assets.yml` already runs on every
  `lms/team/**` push - now mirrors the SAME consumable set (tutor,
  assistant, founder and onboarding renders plus any audio/video; never
  `marketing/`, per agent#239's `_excludedRoots`) into
  `templates/public/team/` (installed at `public/team`, served at
  `/team/...`; 58 files, 3.6 MB, no resizing) and writes the generated
  `templates/components/custom/landing/team-assets.ts` (persona folder ->
  the `/team/...` URLs it ships, plus `teamAssetsFor` / `teamImageFor`),
  pruning both the way it prunes the Dart tree. Both `installs` entries
  are marked generated. The workflow's commit step stages the Next.js
  tree and manifest too; a re-run on an unchanged team folder is a no-op,
  so the clean-head gate sees no drift.
* Holds Supacharge's landing page sections and the page that serves `/`,
  registering the sections into base_sdk 1.5.0's generic landing host.
  Ray, 2026-09-03: "each home sdk holds its own landing page", "similar
  to profile in dart"; Ray, 2026-09-07: "supacharge flutter home sdk is
  lms so i expect it to be same for nextjs" - the Flutter registry
  template (`core/utils/flutter/composer/supacharge.json`) already flags
  `lms_sdk` `home_sdk: true`, so this half now carries what the Next.js
  home SDK owns. base_sdk keeps the page, the orchestrator, the section
  registry and the hero; this SDK contributes one `integrations` line per
  section after `// @rokct-sdk-page-sections-start`,
  `{ id: "<file>", load: () => import("@/components/custom/<file>") }`,
  in page order, the same one-marker contract agent_sdk 1.4.0 uses for
  rokctapp. That registry, base_sdk's `landing-config.ts`,
  `app/actions/base/landing.ts` and `app/services/base/session.ts` join
  `requires`; base_sdk composes first.
  * Section templates, each with a default export and a `meta` export
    carrying its `order` and floating-nav entry: `lms-floating-nav.tsx`
    (order -1: a fixed overlay before the hero, receives the whole nav
    from the page), `lms-sessions-section.tsx` (10, `sessions`: the
    two-part lesson - expert, assistant bridge, simplifier - and the
    doors/skip/data rules), `lms-subjects-section.tsx` (20, `subjects`:
    the six CAPS subjects for Grades 10-12 with each subject's tutor duo),
    `lms-tutors-section.tsx` (30, `tutors`: the twelve tutors and three
    session assistants from `lms/team/tutor_catalog.json`),
    `lms-features-section.tsx` (40, `features`: the app's screens in tour
    order), `lms-partners-section.tsx` (50, `partners`: the weekly report,
    instant alerts, the see-everything-control-nothing boundary, sponsor
    reports and pairing codes), `lms-pricing.tsx` (60, anchor `pricing`,
    no nav stop: the page's prefetched `plans` from the platform's
    Subscription Plan rows, hidden when there are none - no price is
    hard-coded), `lms-faq-section.tsx` (80, `faq`),
    `lms-testimonials-section.tsx` (90, `testimonials`) and
    `lms-footer-section.tsx` (95, anchor `site-footer`, no nav stop).
  * `components/custom/landing/lms-landing-config.ts` holds every word,
    link and label on those sections (`LMS_LANDING_CONFIG`: one block per
    section plus `home.url` and `app`); a `null` block hides its section.
    Every claim is taken from what already exists - the Flutter app's
    guided-tour feature guide and `tr_keys` strings, the tutor roster,
    the CAPS lesson pipeline (`factory/lessons/README.md`) and the
    product/business docs. Facts no source carries are `[[PLACEHOLDER]]`
    tokens (`[[PLAY_STORE_URL]]`, `[[PARTNER_DISCOUNT]]`,
    `[[TESTIMONIAL_n_QUOTE|NAME|ROLE]]`), listed in
    `LMS_LANDING_PLACEHOLDERS`; the testimonials template renders a token
    as a token, never dressed up as a quote.
  * `app/page.tsx` serves `/`, the counterpart of agent_sdk's
    `app/(chat)/page.tsx`: an anonymous visitor is redirected to
    `/landing`, a signed-in user to `LMS_LANDING_CONFIG.home.url`
    (`/handson/all/lms`, the Next.js counterpart of the Flutter home
    SDK's `ScheduleRoute`). It reads the session through base_sdk's
    kernel seam (`app/services/base/session.ts`), not `app/(auth)`, so it
    works in a shell with or without auth_sdk. It lands on the shell's
    own `app/page.tsx` - the composer overwrites shell copies, as
    base_sdk's host files do - so an uncomposed shell keeps its own `/`.
  * `dependencies` gains `framer-motion` (the floating nav and the FAQ
    accordion animate with it; base_sdk declares the same range) and
    `@editorjs/header`, which the 1.1.0 lesson editor
    (`courses/[courseName]/learn/[lessonId]/_components/editor-content.tsx`)
    already imported without declaring - a composed shell that did not
    happen to carry it failed `next build` on that import.
  * The 1.1.0 `app/handson/all/lms` surfaces now pass Next 16's type
    check, so a composed shell builds without
    `typescript.ignoreBuildErrors` (17 errors before, 0 after, in a fresh
    supacharge-web clone composed with telemetry_sdk, base_sdk and
    lms_sdk). `courses/[courseName]/learn/layout.tsx` and
    `courses/[courseName]/page.tsx` await the `params` Promise (Next 15+
    route params); `fetchLesson` declares its
    `CourseLesson | LessonAccessDenied | null` result and the lesson page
    narrows on `"error" in data`; the lesson player uses react-player 3's
    element props (`src`, `onTimeUpdate`, `onDurationChange`) in place of
    the v2 `url`/`onProgress`/`onDuration` callbacks, deriving the same
    played fraction and unique-second tracking; `Quiz` gains the
    `duration`, `questions`, `passing_percentage`, `show_answers` and
    `introduction` fields the quiz page reads and `QuestionDetails` its
    `option_1..4`/`multiple`; the batch, discussion, event and review
    services coalesce a null gateway reply to `[]` (their documented
    empty value), `QuizService.getQuestionDetails` admits `null`, and
    `DashboardHeader.fullName` is optional (no user info, no name).
    No behaviour changes; nothing is removed.
  * Nothing else that consumes 1.1.0 changes: the actions' and services'
    exports and the three sidebar nav entries are untouched, and
    `lms_sdk` is in no Next.js registry template's `sdks` list yet (only
    `supacharge.json`'s Flutter and Frappe halves name it).
  * The hero itself is filled by this SDK too. Ray, 2026-09-08: the
    base_sdk hero is a frame; the hero body is injected by the home SDK
    through a registry, like the landing sections; the chat box belongs to
    agent_sdk; lms injects its own body. Two more templates under
    `components/custom/landing/`, each registered with one `integrations`
    line: `lms-hero-form.tsx` at `// @rokct-sdk-hero-form-start` in
    base_sdk 1.7.0's `hero-form.ts` (`{ id: "lms-hero", load: () =>
    import(...) }`; the first registered entry renders in the hero's body
    slot) - Supacharge's hero body with NO chat or search input: a
    primary "Get the app" call to action on `LMS_LANDING_CONFIG.app`
    (still the `[[PLAY_STORE_URL]]` token), a secondary "Sign in" on
    `LANDING_CONFIG.loginUrl`, and the hero's `trustLine` under them,
    built on the shell's `components/ui/button.tsx`; and
    `lms-hero-copy.ts` at `// @rokct-sdk-hero-copy-start` in base_sdk
    1.6.0's `hero-copy.ts` - a `HeroCopy` laid over `HERO_CONFIG`:
    Supacharge's headline words and suffix, no placeholders, no
    background, the trust line, no store badges. That copy is a DRAFT
    pending Ray's approval (the file says so at its top) and carries no
    statistic. `hero-form.ts` and `hero-copy.ts` join `requires`.
  * The landing has Supacharge's own look. Ray, 2026-09-08: give it its
    own feel like the Dart Supacharge app has. The Dart app's look is
    base_sdk's `AppStyle` tokens (lms_sdk injects no palette, so the kernel
    values are Supacharge's) rendered by lms/dart: orange `#FF6600`
    primary on a `#101010` surface, `#1C1C1C` cards with a 1 px `#2E2E2E`
    stroke and 12-14 px corners, white ink over `#8C8C8C` captions, Inter
    for every label and a Montserrat Black Italic wordmark with the
    registered mark, dark-first with the light set behind the profile
    toggle, and the orange radial glow of the welcome screen. Four
    templates under `components/custom/landing/` carry it: `lms-theme.css`
    (the tokens as `--sc-*` custom properties on `html.sc-landing`, the
    light set under `html[data-sc-theme="light"]`, and the shared
    `.sc-card` / `.sc-chip` / `.sc-badge-primary` / `.sc-btn(-primary|
    -outline)` / `.sc-eyebrow` / `.sc-brand` pieces - plain CSS, no
    Tailwind directive, so it holds in a shell without Tailwind),
    `lms-fonts.ts` (Inter 400-800 and Montserrat 700/900 through
    `next/font/google`, the same Google families the Dart app fetches
    through `google_fonts`; no font file is bundled), `lms-theme.tsx`
    (puts the tokens, the two font variables and - because base_sdk's hero
    and the shell's header style their dark side with class-strategy
    `dark:` variants - the `dark` class on `<html>` while the landing is
    mounted, undone on unmount) and `lms-wordmark.tsx` (the Dart wordmark
    traced from Montserrat Black Italic into one `currentColor` path,
    also installed as `public/brand/supacharge-wordmark.svg` and
    `-ink.svg`; the Dart app has no image wordmark - its `logo.png` is the
    kernel's Juvo mark). `components/custom/lms-theme-section.tsx`
    registers the theme first (order -2, one `integrations` line before
    the floating nav). Every section, the hero body and the floating nav
    now read the tokens instead of zinc/yellow utilities: primary orange
    for the eyebrow numerals, feature icons, grade badge, tutor initials
    and every call to action (the Dart Login button: primary fill, radius
    12; the outlined Register button beside it), flat cards on the
    surface, pill chips, and the footer renders the wordmark in place of
    the shell's text `Branding`.
  * base_sdk's hero frame (`components/custom/hero.tsx`, 1.7.0)
    hard-codes `bg-white dark:bg-[#0a0a0a]`, a yellow serif rotating word
    and a fixed 250 px wordmark slot that clips "Supacharge" to "Supac",
    and exposes no className or CSS-variable hook. Until it does,
    `lms-theme.css` re-paints it from outside the file through the `#hero`
    id the frame takes from `LANDING_CONFIG.nav.hero` and the frame's
    element order (surface + glow background, the rotating word in the
    brand italic and primary, the shell's letter tile hidden, the wordmark
    slot un-clipped and set in Montserrat Black Italic with the registered
    mark). The frame should grow `--hero-bg` / `--hero-accent` custom
    properties, a `brandClassName` and an auto-width wordmark slot; that
    is a base_sdk change, not made here.

## 1.1.0 and earlier

* The `app/handson/all/lms` course, batch, job, quiz, assignment,
  discussion, review and profile surfaces with their actions and services,
  and the Learning / My Profile / My Batches sidebar nav entries. See the
  git history of `lms/nextjs/`.
