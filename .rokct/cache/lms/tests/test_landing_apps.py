# Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

"""Contract tests for lms_sdk's app downloads and its web-only rules.

Run from the repository root:

    python3 -m unittest discover -s lms/nextjs/tests -v

Ray, 2026-09-09: "supacharge need to show these apps, ios is demoted for
now. apk and desktop app" - and, the same day, "supacharge web doesnt play
lessons or whatch libray but you should be able to watch schedule if you are
logged in. for attending lessons it should ask you to download app on phone
or download desktop app". The things that must never silently drift are:
which apps the landing shows (and that iOS stays in code but off every
surface), that every surface reads the ONE filtered list, that the lesson
route renders the download prompt and not a player, that the schedule stays
under the prefix auth_sdk gates, and that the version is said once. Stdlib
plus node (22.6+, --experimental-strip-types), the shape base_sdk's own
tests/test_manifest.py takes.
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SDK_ROOT = os.path.abspath(os.path.join(HERE, os.pardir))
TEMPLATES = os.path.join(SDK_ROOT, "templates")
LANDING = os.path.join(TEMPLATES, "components", "custom", "landing")
CUSTOM = os.path.join(TEMPLATES, "components", "custom")
LESSON_DIR = os.path.join(
    TEMPLATES,
    "app",
    "handson",
    "all",
    "lms",
    "courses",
    "[courseName]",
    "learn",
    "[lessonId]",
)

CONFIG = os.path.join(LANDING, "lms-landing-config.ts")
HEADER_MENU = os.path.join(LANDING, "lms-header-menu.ts")
SITE_METADATA = os.path.join(LANDING, "lms-site-metadata.ts")
WORDMARK = os.path.join(LANDING, "lms-wordmark.tsx")
HERO_WORDMARK = os.path.join(LANDING, "lms-hero-wordmark.ts")
THEME_TSX = os.path.join(LANDING, "lms-theme.tsx")
THEME_SECTION = os.path.join(CUSTOM, "lms-theme-section.tsx")
THEME_CLASSES = os.path.join(LANDING, "lms-theme-classes.ts")
HERO_FORM = os.path.join(LANDING, "lms-hero-form.tsx")
HERO_COPY = os.path.join(LANDING, "lms-hero-copy.ts")
MARKS = os.path.join(TEMPLATES, "public", "brand", "marks")
THEME_CSS = os.path.join(LANDING, "lms-theme.css")
FOOTER_CHROME = os.path.join(LANDING, "lms-footer-chrome.ts")
FOOTER_SECTION = os.path.join(CUSTOM, "lms-footer-section.tsx")
# 1.18.0: supacharge.app shows no network strip.
NETWORK_STRIP = os.path.join(LANDING, "lms-network-strip.ts")
NETWORK_STRIP_LINE = re.compile(
    r'^  \{ id: "lms-network-strip", load: \(\) => import\("@/components/custom/landing/lms-network-strip"\) \},$'
)
PROMPT = os.path.join(CUSTOM, "lms-download-app.tsx")
TUTORS_SECTION = os.path.join(CUSTOM, "lms-tutors-section.tsx")
# 1.27.0: the founder card on corporate_sdk's /about through base 1.38.0's page slot.
TUTOR_CARD = os.path.join(LANDING, "lms-tutor-card.tsx")
FOUNDERS = os.path.join(LANDING, "lms-founders.ts")
FOUNDER_SECTION = os.path.join(CUSTOM, "lms-founder-section.tsx")
FOUNDER_CLIENT = os.path.join(CUSTOM, "lms-founder-section.client.tsx")
TEAM_ASSETS = os.path.join(LANDING, "team-assets.ts")
# The seeded catalogue moved into the demo fixture (f88df44b): the founder
# is the `founder_ray_thompson` row of the lms demo's tutors JSON.
DART_CATALOG = os.path.join(
    SDK_ROOT, os.pardir, "dart", "templates", "assets", "demo", "lms", "api.lms.tutors.json"
)
DART_TUTOR_CARD = os.path.join(
    SDK_ROOT,
    os.pardir,
    "dart",
    "lib",
    "src",
    "common",
    "presentation",
    "pages",
    "discovery",
    "widgets",
    "tutor_card.dart",
)
# 1.24.0: the roster (deck or marquee) is the client half; the entry holds meta.
TUTORS_CLIENT = os.path.join(CUSTOM, "lms-tutors-section.client.tsx")
TESTIMONIALS_SECTION = os.path.join(CUSTOM, "lms-testimonials-section.tsx")
LMS_MARQUEE = os.path.join(LANDING, "lms-marquee.tsx")
FEATURES_SECTION = os.path.join(CUSTOM, "lms-features-section.tsx")
SUBJECTS_SECTION = os.path.join(CUSTOM, "lms-subjects-section.tsx")
# 1.36.0: the grade-phase tabs and the selected phase's grid, the client half.
SUBJECTS_CLIENT = os.path.join(CUSTOM, "lms-subjects-section.client.tsx")
# 1.36.1: the one row of grade tabs the subjects and tutors sections render.
GRADE_TABS = os.path.join(LANDING, "lms-grade-tabs.tsx")
# 1.25.0: the one curriculum line, Cambridge marked soon.
CURRICULA = os.path.join(LANDING, "lms-curricula.tsx")
PARTNERS_SECTION = os.path.join(CUSTOM, "lms-partners-section.tsx")
FEATURES_CSS = os.path.join(LANDING, "lms-features.css")
LESSON_PAGE = os.path.join(LESSON_DIR, "page.tsx")
LESSON_PLAYBACK = os.path.join(LESSON_DIR, "_components", "lesson-playback.tsx")

RELEASES_PAGE = "https://github.com/RokctAI/supacharge/releases/latest"

# The surfaces that offer the app. None reads the raw LMS_APPS, so a demoted
# entry cannot leak through one of them; since 1.39.0 each draws the apps
# lms-available-apps.ts narrowed LMS_SHOWN_APPS to (the platforms the latest
# release has a file for), handed in or read per request. Since
# 1.15.0 the hero's surface is its copy (the badges the frame draws), not
# its form, which draws nothing.
# Since 1.31.0 the footer's surface is its chrome config (the download
# entries base draws as icon buttons), not the section, which prints no
# app link of its own any more.
APP_SURFACES = {
    "header menu": HEADER_MENU,
    "hero copy": HERO_COPY,
    "footer chrome": FOOTER_CHROME,
    "download prompt": PROMPT,
}


def untx(src):
    """The source as written before the AF phrase pass (1.44.0) wrapped
    display text in tx(): tx(expr) reads as expr and a {tx("words")} child
    as the words, so assertions about the markup keep reading it."""
    src = src.replace('import { tx } from "@/app/lib/i18n/phrases";\n', "")
    src = re.sub(r'\{" "\}\{tx\((".*?")\)\}\{" "\}', lambda m: " " + json.loads(m.group(1)) + " ", src)
    src = re.sub(r'\{" "\}\{tx\((".*?")\)\}', lambda m: " " + json.loads(m.group(1)), src)
    src = re.sub(r'\{tx\((".*?")\)\}\{" "\}', lambda m: json.loads(m.group(1)) + " ", src)
    src = re.sub(r'=\{tx\((".*?")\)\}', lambda m: "=" + m.group(1), src)
    src = re.sub(r'\{tx\((".*?")\)\}', lambda m: json.loads(m.group(1)), src)
    src = re.sub(r'\btx\(([\w.\[\]"\']+)\)', r"\1", src)
    return src


def read(path):
    with open(path, encoding="utf-8") as f:
        return untx(f.read())


BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
LINE_COMMENT_RE = re.compile(r"^\s*//.*$", re.M)


def code_of(path):
    """The file with its comments stripped, so a word in a comment - the
    doc that says iOS is demoted, say - is never mistaken for code."""
    return LINE_COMMENT_RE.sub("", BLOCK_COMMENT_RE.sub("", read(path)))


def load_manifest():
    with open(os.path.join(SDK_ROOT, "manifest.json"), encoding="utf-8") as f:
        return json.load(f)


def lift_apps(overrides=None, shown=False):
    """LMS_APPS as node reads it: the literal lifted out of the config.

    The array is a plain literal by design (its doc comment says so) so no
    bundler or path alias is needed - the export line is rewritten to a
    const, the type annotation dropped, and node prints it as JSON. With
    `shown` the LMS_SHOWN_APPS expression is lifted too and its result is
    what comes back; `overrides` ({id: {field: value}}) are applied to the
    literal first, so a test can set one storeUrl the way a maintainer
    would.
    """
    source = read(CONFIG)
    match = re.search(
        r"^export const LMS_APPS: LandingApp\[\] = \[\n.*?^\];", source, re.S | re.M
    )
    if not match:
        raise AssertionError("LMS_APPS literal not found in lms-landing-config.ts")
    literal = match.group(0).replace(
        "export const LMS_APPS: LandingApp[] =", "const LMS_APPS =", 1
    )
    script = literal + "\n"
    for app_id, fields in (overrides or {}).items():
        for field, value in fields.items():
            script += f"LMS_APPS.find((app) => app.id === {json.dumps(app_id)})[{json.dumps(field)}] = {json.dumps(value)};\n"
    if shown:
        shown_match = re.search(
            r"^export const LMS_SHOWN_APPS: LandingApp\[\] = (.*?);$", source, re.M
        )
        if not shown_match:
            raise AssertionError(
                "LMS_SHOWN_APPS expression not found in lms-landing-config.ts"
            )
        script += (
            "const LMS_SHOWN_APPS = "
            + shown_match.group(1)
            + ";\nconsole.log(JSON.stringify(LMS_SHOWN_APPS));\n"
        )
    else:
        script += "console.log(JSON.stringify(LMS_APPS));\n"
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "apps.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write(script)
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


def lift_header_menu():
    """LMS_HEADER_MENU as node reads it: the literal lifted out of
    lms-header-menu.ts with its three imports stubbed - the app label and
    the shown apps as what lift_apps() gives (the real config, through the
    same lift), the market code as a no-op - and printed as JSON. The menu
    is a plain literal by design, so nothing else is needed."""
    code = code_of(HEADER_MENU)
    match = re.search(
        r"^const LMS_HEADER_MENU: HeaderMenu = \{\n.*?^\};", code, re.S | re.M
    )
    if not match:
        raise AssertionError("LMS_HEADER_MENU literal not found in lms-header-menu.ts")
    literal = match.group(0).replace(
        "const LMS_HEADER_MENU: HeaderMenu =", "const LMS_HEADER_MENU =", 1
    )
    app_label = re.search(r'^  app: \{\n\s*label: "([^"]+)"', read(CONFIG), re.M)
    if not app_label:
        raise AssertionError(
            "LMS_LANDING_CONFIG.app.label not found in lms-landing-config.ts"
        )
    script = (
        "const LMS_LANDING_CONFIG = { app: { label: "
        + json.dumps(app_label.group(1))
        + " } };\n"
        "const LMS_SHOWN_APPS = " + json.dumps(lift_apps(shown=True)) + ";\n"
        # 1.39.0: the apps group reads the release-checked list; here every
        # shown app is taken as available.
        "const availableAppsNow = () => LMS_SHOWN_APPS;\n"
        'const marketCode = () => "";\n' + literal + "\n"
        "console.log(JSON.stringify(LMS_HEADER_MENU));\n"
    )
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "header-menu.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write(script)
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


class TestApps(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apps = lift_apps()
        cls.by_id = {app["id"]: app for app in cls.apps}

    def test_shown_apps_are_the_android_and_the_desktop_build_in_that_order(self):
        """Ray, 2026-09-09: Google Play, AppGallery, Windows, left to right.
        Since 1.39.0 (Ray, 2026-10-31) the AppGallery badge is the Huawei
        build's own download, never the Android one; whether it is drawn
        is the release's business (lms-available-apps.ts)."""
        shown = lift_apps(shown=True)
        self.assertEqual([app["id"] for app in shown], ["android", "huawei", "desktop"])
        by_id = {app["id"]: app for app in shown}
        self.assertEqual(by_id["huawei"]["href"], "/download/huawei")
        self.assertNotEqual(by_id["huawei"]["href"], by_id["android"]["href"])

    def test_ios_is_kept_in_code_and_not_shown_and_appgallery_is_shown_unlisted(self):
        self.assertIn("ios", self.by_id, "the iOS entry is demoted, not removed")
        self.assertIs(self.by_id["ios"]["shown"], False)
        self.assertEqual(self.by_id["ios"]["storeUrl"], "")
        # AppGallery is offered on its own download, unlisted as yet.
        self.assertIs(self.by_id["huawei"]["shown"], True)
        self.assertEqual(self.by_id["huawei"]["storeUrl"], "")
        source = read(CONFIG)
        self.assertIn("demoted for now", source)

    def test_one_store_url_flips_a_store_entry_on_and_relinks_it(self):
        """1.16.0 (Ray, 2026-09-09: "but eventually we getting in those
        stores except windows"): setting an entry's storeUrl - one config
        line - shows it and links every surface to the listing in place of
        the direct download; nothing else changes."""
        listing = "https://store.example/supacharge"
        for app_id in ("ios", "huawei", "android"):
            with self.subTest(app=app_id):
                shown = lift_apps(overrides={app_id: {"storeUrl": listing}}, shown=True)
                by_id = {app["id"]: app for app in shown}
                self.assertIn(app_id, by_id)
                self.assertEqual(by_id[app_id]["href"], listing)
                self.assertEqual(
                    [app["id"] for app in shown if app["id"] != app_id],
                    [
                        app["id"]
                        for app in self.apps
                        if app["shown"] and app["id"] != app_id
                    ],
                )
                for other in shown:
                    if other["id"] != app_id:
                        self.assertEqual(other["href"], self.by_id[other["id"]]["href"])
        # Windows has no store, ever: its storeUrl is documented empty.
        self.assertEqual(self.by_id["desktop"]["storeUrl"], "")

    def test_labels_are_the_words_ray_asked_for(self):
        self.assertEqual(self.by_id["android"]["label"], "Android app")
        self.assertEqual(self.by_id["desktop"]["label"], "Desktop app")

    def test_badges_say_what_the_stores_say(self):
        """1.16.0: the hero badge reads the store's own badge wording over
        the store's mark, and "Download for / Windows" for the platform
        with no store; the platform names stay for the descriptions."""
        self.assertEqual(
            self.by_id["android"]["badge"],
            {"eyebrow": "GET IT ON", "label": "Google Play"},
        )
        self.assertEqual(
            self.by_id["ios"]["badge"],
            {"eyebrow": "Download on the", "label": "App Store"},
        )
        self.assertEqual(
            self.by_id["huawei"]["badge"],
            {"eyebrow": "EXPLORE IT ON", "label": "AppGallery"},
        )
        self.assertEqual(
            self.by_id["desktop"]["badge"],
            {"eyebrow": "Download for", "label": "Windows"},
        )
        self.assertEqual(self.by_id["android"]["platform"], "Android")
        self.assertEqual(self.by_id["desktop"]["platform"], "Windows")
        self.assertEqual(self.by_id["ios"]["platform"], "iOS")
        self.assertEqual(self.by_id["huawei"]["platform"], "Huawei")

    def test_no_hard_coded_store_url(self):
        source = code_of(CONFIG)
        self.assertNotRegex(
            source,
            r"(?i)play\.google\.com|apps\.apple\.com|appgallery\.huawei|appgallery\.cloud",
        )
        for app in self.apps:
            with self.subTest(app=app["id"]):
                self.assertIsInstance(app["storeUrl"], str)
                self.assertNotRegex(app["href"], r"(?i)play\.google|apple\.com|huawei\.com|appgallery")

    def test_no_rendered_word_says_apk(self):
        """1.15.0 (Ray, 2026-09-09: "its saying apk which it should not"):
        the platform is the word, never the file format - on every field a
        surface renders, and in the code of every surface."""
        for app in self.apps:
            fields = {
                "label": app["label"],
                "platform": app["platform"],
                "description": app["description"],
                **{f"badge.{k}": v for k, v in app["badge"].items()},
            }
            for field, value in fields.items():
                with self.subTest(app=app["id"], field=field):
                    self.assertNotRegex(value, r"(?i)apk")
        for name, path in {**APP_SURFACES, "hero form": HERO_FORM}.items():
            with self.subTest(surface=name):
                self.assertNotRegex(code_of(path), r"(?i)apk")

    def test_every_entry_is_a_complete_link_opened_in_a_new_tab(self):
        for app in self.apps:
            with self.subTest(app=app["id"]):
                self.assertRegex(app["href"], r"^(https://|/download/)", app["href"])
                # external on every entry, the site's own route included: every
                # surface then renders a plain anchor, never a prefetching Link
                # that could start the download on the visitor's behalf.
                self.assertIs(app["external"], True)
                self.assertTrue(app["description"].strip())
                self.assertIn(
                    app["icon"],
                    {
                        "box",
                        "globe",
                        "smartphone",
                        "message-square",
                        "zap",
                        "wrench",
                        "file-text",
                    },
                )

    def test_shown_destinations_are_the_download_route_never_a_per_version_asset(self):
        """1.15.0: the shown apps go through /download/<platform>, which
        resolves the latest release's asset at request time; the assets
        are named per version (1.4.1), so no href may bake one in."""
        for app in self.apps:
            with self.subTest(app=app["id"]):
                self.assertNotIn("/releases/download/", app["href"])
                if app["shown"]:
                    self.assertRegex(app["href"], r"^/download/[a-z]+$")
                else:
                    # Nothing publishes the demoted platform: the page, not an
                    # invented route.
                    self.assertEqual(app["href"], RELEASES_PAGE)

    def test_icons_are_a_phone_for_android_and_not_a_phone_for_desktop(self):
        self.assertEqual(self.by_id["android"]["icon"], "smartphone")
        self.assertNotEqual(self.by_id["desktop"]["icon"], "smartphone")

    def test_shown_list_is_the_filter_of_the_full_list(self):
        source = read(CONFIG)
        self.assertIn(
            'export const LMS_SHOWN_APPS: LandingApp[] = LMS_APPS.filter((app) => app.shown || app.storeUrl !== "").map((app) => (app.storeUrl ? { ...app, href: app.storeUrl } : app));',
            source,
        )

    def test_the_single_app_link_is_flagged_and_kept(self):
        source = read(CONFIG)
        self.assertIn("  app: LandingLink;", source)
        self.assertIn("FLAGGED, not removed", source)


class TestSurfaces(unittest.TestCase):
    def test_every_surface_reads_the_shown_list_and_never_the_raw_one(self):
        for name, path in APP_SURFACES.items():
            with self.subTest(surface=name):
                source = code_of(path)
                self.assertNotIn("LMS_SHOWN_APPS", source, "the release-checked list, not the shown one")
                self.assertNotRegex(source, r"\bLMS_APPS\b")
                self.assertNotRegex(source, r"[\"']ios[\"']")

    def test_hero_badges_are_the_frames_own_store_badges(self):
        """1.15.0 (Ray, 2026-09-09, on a custom button drawn in the badge's
        shape: "cant say this, look at the rokctai hero how it say it"): the
        downloads are base_sdk's HeroBadge entries - one per shown app,
        registered through the hero copy, drawn by the frame exactly as
        rokct.ai's "Available in the / Chrome Web Store" badge is - with the
        small line and the big line taken from the entry's eyebrow and
        platform, and the platform's mark handed to the frame through its
        {src, alt} icon slot."""
        copy = code_of(HERO_COPY)
        self.assertIn("return apps.map((app) => ({", copy)
        for field in (
            "eyebrow: app.badge.eyebrow",
            "label: app.badge.label",
            "icon: LMS_APP_MARKS[app.id]",
        ):
            self.assertIn(field, copy)
        # 1.39.0: a getter over the release-checked apps, read per request.
        self.assertIn("get badges() {\n    return lmsHeroBadges(availableAppsNow());", copy)
        # The hero form draws no button of its own any more.
        form = code_of(HERO_FORM)
        self.assertIn("return null;", form)
        for word in (
            "<a",
            "href",
            "LMS_APP_GLYPHS",
            "LMS_SHOWN_APPS",
            "loginUrl",
            "LANDING_CONFIG",
        ):
            self.assertNotIn(word, form)
        self.assertNotRegex(form, r"(?i)sign in")

    def test_hero_badge_marks_are_base_sdks_files(self):
        """1.16.0 (Ray, 2026-09-09: "we already have nice icons in buttons
        in hero of rokct but supacharge is getting bad ones. we use what
        these platforms use for familiarity"): the Android download wears
        Google Play, the desktop one Windows, the iOS entry the Apple mark
        and the Huawei entry the AppGallery flower; which are drawn is
        LMS_SHOWN_APPS's business. 1.17.0: the files are base_sdk 1.26.0's,
        installed under public/brand/marks on every host, so this SDK ships
        none of them and only names their paths; the public/brand mapping
        stays for the wordmarks and the social still."""
        copy = code_of(HERO_COPY)
        mapping = {
            "android": ("/brand/marks/google-play.svg", "Google Play"),
            "desktop": ("/brand/marks/windows.svg", "Windows"),
            "ios": ("/brand/marks/app-store.svg", "App Store"),
            "huawei": ("/brand/marks/app-gallery.svg", "AppGallery"),
        }
        for app_id, (src, alt) in mapping.items():
            with self.subTest(app=app_id):
                self.assertIn(f'{app_id}: {{ src: "{src}", alt: "{alt}" }}', copy)
        self.assertNotIn('"app-store"', copy)
        self.assertNotIn("android.svg", copy)
        # Every mark named is one of base's files under /brand/marks/.
        for value in re.findall(r'src: "([^"]+)"', copy):
            self.assertRegex(value, r"^/brand/marks/[a-z-]+\.svg$")
        self.assertNotRegex(copy, r"(?i)https?://|cdn\.")
        # This SDK ships no mark: base owns the directory.
        self.assertFalse(os.path.exists(MARKS), MARKS)
        brand = os.path.join(TEMPLATES, "public", "brand")
        self.assertTrue(os.path.isdir(brand))
        self.assertFalse(
            [
                f
                for f in os.listdir(brand)
                if f.endswith(".svg") and "wordmark" not in f
            ],
            os.listdir(brand),
        )
        installs = load_manifest()["installs"]
        self.assertIn(
            ("templates/public/brand", "public/brand"),
            [(i["from"], i["to"]) for i in installs],
        )
        self.assertNotIn("marks", json.dumps(installs))
        self.assertFalse(os.path.exists(os.path.join(LANDING, "lms-app-glyphs.tsx")))
        self.assertNotIn("lms-app-glyphs", json.dumps(installs))

    def test_no_lms_stylesheet_filters_a_mark(self):
        """1.17.0: base_sdk 1.26.0 applies the dark-mode treatment for the
        two monochrome marks (app-store.svg, windows.svg) itself, keyed on
        the src basename, and never touches a coloured one, so the 1.16.0
        rule that did that under #hero is gone and no lms stylesheet
        reaches a mark: no invert, no filter, no /brand/marks/ selector."""
        css = read(THEME_CSS)
        self.assertNotRegex(css, r'a\[href\^="/download/"\]')
        self.assertNotIn("invert", css)
        self.assertNotIn("filter:", css)
        self.assertNotIn("/brand/marks/", css)
        self.assertNotIn(".sc-app-badge", css)
        for root, _dirs, files in os.walk(TEMPLATES):
            for name in files:
                if name.endswith(".css"):
                    with self.subTest(
                        css=os.path.relpath(os.path.join(root, name), TEMPLATES)
                    ):
                        self.assertNotIn("invert", read(os.path.join(root, name)))

    def test_download_prompt_draws_the_same_marks(self):
        """1.16.0: the lesson prompt's buttons carry the hero's marks, read
        from the one LMS_APP_MARKS table rather than a second list of
        paths."""
        source = code_of(PROMPT)
        self.assertIn(
            'import { LMS_APP_MARKS } from "@/components/custom/landing/lms-hero-copy";',
            source,
        )
        self.assertIn("LMS_APP_MARKS[app.id]", source)
        self.assertNotIn("/brand/marks/", source)

    def test_header_menu_lists_the_apps_as_one_group_of_cards(self):
        source = read(HEADER_MENU)
        self.assertIn('id: "apps"', source)
        self.assertIn("label: LMS_LANDING_CONFIG.app.label", source)
        for field in ("description", "icon"):
            self.assertIn(field, source)
        # Every section is still linked by id only - since 1.23.0 most of
        # them from inside the panel (TestHeaderGroups) - never by href.
        for anchor in (
            "sessions",
            "subjects",
            "tutors",
            "features",
            "partners",
            "pricing",
            "faq",
        ):
            self.assertIn(f'"{anchor}"', source)
        self.assertNotIn('href: "#', code_of(HEADER_MENU))

    def test_header_declares_the_wordmark_is_the_logo(self):
        """1.13.0 (Ray, 2026-09-09: "supacharge text is the logo right now
        until i design an icon"): the menu tells base_sdk >= 1.21.0's
        header to draw no image in its brand slot."""
        # 1.20.0 adds `collapse` beside it; the logo is still no image.
        self.assertIn('brand: { logo: "none", collapse:', code_of(HEADER_MENU))
        self.assertIn(
            "Supacharge text is the logo until an icon is designed (Ray, 2026-09-09)",
            read(HEADER_MENU),
        )

    def test_hero_and_footer_no_longer_render_the_single_app_link(self):
        for path in (HERO_FORM, FOOTER_SECTION):
            with self.subTest(path=os.path.basename(path)):
                self.assertNotIn("LMS_LANDING_CONFIG.app;", read(path))

    def test_prompt_is_installed_and_carries_rays_reason(self):
        manifest = load_manifest()
        self.assertIn(
            {
                "from": "templates/components/custom/lms-download-app.tsx",
                "to": "components/custom/lms-download-app.tsx",
            },
            manifest["installs"],
        )
        source = read(PROMPT)
        self.assertIn("we make things to apps", source)
        self.assertIn(
            "Download the app on your phone or download the desktop app.", source
        )
        self.assertIn("LMS_LANDING_CONFIG.app.label", source)


class TestMarquee(unittest.TestCase):
    def test_tutors_scroll_in_the_marquee_and_testimonials_still_do(self):
        """1.14.0 (Ray, 2026-09-09: "tutor cards should keep scrolling like
        testamonials"): from 640px up the tutors section renders the lms
        marquee - base's row with the card left to the caller - and below
        640px it is still the deck (Ray, 2026-09-08); the testimonials
        section still renders base's own TestimonialsMarquee; and the lms
        marquee runs on base's classes and base's stylesheet, so the two
        rows share one rule set. Since 1.24.0 the roster is the section's
        client half (lms-tutors-section.client.tsx), rendered by the
        server-readable entry."""
        tutors = code_of(TUTORS_CLIENT)
        self.assertIn('from "@/components/custom/landing/lms-marquee"', tutors)
        self.assertIn("<LmsMarquee", tutors)
        self.assertIn("<LmsCardDeck", tutors)
        self.assertIn('className="w-full sm:hidden"', tutors)
        self.assertIn('className="hidden w-full sm:block"', tutors)
        self.assertIn("prefers-reduced-motion: reduce", tutors)

        testimonials = code_of(TESTIMONIALS_SECTION)
        self.assertIn(
            'from "@/components/custom/landing/testimonials-marquee"', testimonials
        )
        self.assertIn("<TestimonialsMarquee", testimonials)
        self.assertNotIn("lms-marquee", testimonials)

        marquee = code_of(LMS_MARQUEE)
        self.assertIn('import "@/app/styles/rokct-marquee.css"', marquee)
        for cls in (
            "rokct-marquee",
            "rokct-marquee-track",
            "group-hover:[animation-play-state:paused]",
        ):
            with self.subTest(cls=cls):
                self.assertIn(cls, marquee)
        self.assertNotIn("@keyframes", marquee)

        manifest = load_manifest()
        self.assertIn(
            {
                "from": "templates/components/custom/landing/lms-marquee.tsx",
                "to": "components/custom/landing/lms-marquee.tsx",
            },
            manifest["installs"],
        )
        self.assertIn("app/styles/rokct-marquee.css", manifest["requires"])
        self.assertIn(
            "base_sdk >= 1.14.0", manifest["_comment"]["app/styles/rokct-marquee.css"]
        )


FEATURE_TREATMENTS = {"glow", "numeral", "list", "gradient", "outlined"}


def lift_features():
    """LMS_LANDING_CONFIG.features as node reads it: the block lifted out of
    the config literal, its `icon: Name` references quoted so the block
    evaluates without lucide."""
    source = read(CONFIG)
    match = re.search(r"^  features: \{\n.*?^  \},$", source, re.S | re.M)
    if not match:
        raise AssertionError("features block not found in lms-landing-config.ts")
    literal = re.sub(r"icon: (\w+),", r'icon: "\1",', match.group(0))
    literal = "const F = {\n" + literal[len("  features: {\n") : -1] + ";"
    script = literal + "\nconsole.log(JSON.stringify(F));\n"
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "features.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write(script)
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


def place(items, columns, wide_first):
    """Where each card lands: the browser's own grid auto-placement (row
    flow, no dense packing) over `columns` columns, a wide card spanning
    two, the wide cards ordered first when `wide_first` (the section's
    `order-first lg:order-none`). Returns {name: set of (row, col) cells}."""
    order = sorted(items, key=lambda it: 0 if (wide_first and it.get("wide")) else 1)
    taken = set()
    cells = {}
    row = col = 0
    for it in order:
        span = 2 if it.get("wide") else 1
        while True:
            if col + span > columns:
                row, col = row + 1, 0
            if all((row, col + i) not in taken for i in range(span)):
                break
            col += 1
        cells[it["name"]] = {(row, col + i) for i in range(span)}
        taken |= cells[it["name"]]
        col += span
    return cells


def neighbours(cells):
    """Every pair of cards that touch, beside or above each other."""
    owner = {cell: name for name, cs in cells.items() for cell in cs}
    pairs = set()
    for (r, c), name in owner.items():
        for other in (owner.get((r, c + 1)), owner.get((r + 1, c))):
            if other and other != name:
                pairs.add(tuple(sorted((name, other))))
    return pairs


class TestFeatureCards(unittest.TestCase):
    """The audit finding "eight identical icon-in-square feature cards"
    (Ray, 2026-09-09: "the eight identical feature cards if its your day you
    need to fix"): the cards are a bento - two wide, five treatments, no two
    neighbours alike at any width - and every figure or line a treatment
    adds is copy the config already carries."""

    def test_two_wide_cards_and_a_treatment_each(self):
        items = lift_features()["items"]
        self.assertEqual(len(items), 8)
        self.assertEqual(sum(1 for it in items if it.get("wide")), 2)
        for it in items:
            with self.subTest(card=it["name"]):
                self.assertIn(it["treatment"], FEATURE_TREATMENTS)
                self.assertEqual(it["treatment"] == "numeral", bool(it.get("figure")))
                self.assertEqual(it["treatment"] == "list", bool(it.get("lines")))
        self.assertGreaterEqual(len({it["treatment"] for it in items}), 4)

    def test_no_two_neighbours_alike_at_any_width(self):
        items = lift_features()["items"]
        by_name = {it["name"]: it["treatment"] for it in items}
        layouts = {
            "lg (5 columns, tour order)": place(items, 5, wide_first=False),
            "sm/md (2 columns, wide first)": place(items, 2, wide_first=True),
            "phone (one row, wide first)": place(items, 10, wide_first=True),
        }
        for label, cells in layouts.items():
            with self.subTest(layout=label):
                used = {cell for cs in cells.values() for cell in cs}
                rows = max(r for r, _ in used) + 1
                columns = max(c for _, c in used) + 1
                self.assertEqual(len(used), rows * columns, f"{label} leaves a hole")
                for a, b in sorted(neighbours(cells)):
                    self.assertNotEqual(
                        by_name[a],
                        by_name[b],
                        f"{a} and {b} touch and are both {by_name[a]}",
                    )

    def test_figures_and_lines_are_existing_copy(self):
        items = lift_features()["items"]
        config = code_of(CONFIG)
        for it in items:
            if it.get("figure"):
                with self.subTest(card=it["name"], figure=it["figure"]):
                    words = {
                        "1": "one",
                        "2": "two",
                        "3": "three",
                        "4": "four",
                        "5": "five",
                        "6": "six",
                    }
                    self.assertIn(
                        words.get(it["figure"], it["figure"]), it["text"].lower()
                    )
            for line in it.get("lines", []):
                if it["name"] == "Subjects":
                    continue  # one row spanning the live phases (TestPhaseTabs)
                with self.subTest(card=it["name"], line=line):
                    self.assertEqual(
                        config.count(f'"{line}"'),
                        2,
                        "a list line is a string the config already carries, once",
                    )

    def test_section_draws_the_bento_from_its_own_sheet(self):
        section = code_of(FEATURES_SECTION)
        self.assertIn('import "@/components/custom/landing/lms-features.css"', section)
        for cls in (
            "lg:grid-cols-5",
            "sc-row",
            "sm:col-span-2 order-first lg:order-none",
            "sc-card sc-feature",
        ):
            with self.subTest(cls=cls):
                self.assertIn(cls, section)
        self.assertNotIn("bg-[var(--sc-primary)]", section)
        css = read(FEATURES_CSS)
        for treatment in FEATURE_TREATMENTS - {"list", "numeral"}:
            with self.subTest(treatment=treatment):
                self.assertIn(f".sc-feature-{treatment}", css)
        self.assertIn(".sc-feature-figure", css)
        self.assertIn(".sc-feature-line", css)
        self.assertNotRegex(css, r"#[0-9a-fA-F]{3,8}\b")
        self.assertNotIn("@keyframes", css)
        self.assertNotIn("transition", css)
        self.assertIn(
            {
                "from": "templates/components/custom/landing/lms-features.css",
                "to": "components/custom/landing/lms-features.css",
            },
            load_manifest()["installs"],
        )


class TestWebRules(unittest.TestCase):
    def test_lesson_route_renders_the_prompt_and_no_player(self):
        source = code_of(LESSON_PAGE)
        self.assertIn('from "@/components/custom/lms-download-app"', source)
        self.assertIn("<LmsDownloadAppPrompt", source)
        for player in ("react-player", "ReactPlayer", "editor-content", "fetchLesson"):
            self.assertNotIn(player, source)
        self.assertIn("export default async function LessonPage", source)

    def test_playback_is_kept_flagged_and_imported_by_nothing(self):
        self.assertTrue(os.path.exists(LESSON_PLAYBACK))
        source = read(LESSON_PLAYBACK)
        self.assertIn("NOT USED ON THE WEB", source)
        self.assertIn('from "react-player"', source)
        self.assertIn("export default function LessonPlayback", source)
        for root, _dirs, files in os.walk(TEMPLATES):
            for fname in files:
                if (
                    not fname.endswith((".ts", ".tsx"))
                    or fname == "lesson-playback.tsx"
                ):
                    continue
                self.assertNotIn(
                    "lesson-playback",
                    code_of(os.path.join(root, fname)),
                    os.path.join(root, fname),
                )

    def test_schedule_home_sits_under_the_prefix_auth_sdk_gates(self):
        source = read(CONFIG)
        match = re.search(r'url: "(/[^"]+)"', source)
        self.assertIsNotNone(match, "home.url not found")
        self.assertTrue(match.group(1).startswith("/handson/"), match.group(1))
        self.assertTrue(
            os.path.exists(
                os.path.join(TEMPLATES, "app", "handson", "all", "lms", "page.tsx")
            )
        )
        root_page = read(os.path.join(TEMPLATES, "app", "page.tsx"))
        self.assertIn('redirect("/landing")', root_page)
        self.assertIn("redirect(LMS_LANDING_CONFIG.home.url)", root_page)


class TestNetworkStrip(unittest.TestCase):
    """1.18.0 (Ray, 2026-09-09: "supacharge dont need the strip yet"):
    base_sdk's network strip - the other sites of the Rokct network under
    "Trusted by", in every shell's footer row by default - is registered
    OFF on this shell, everywhere."""

    def test_registered_where_base_looks(self):
        manifest = load_manifest()
        self.assertTrue(os.path.exists(NETWORK_STRIP))
        self.assertIn(
            "components/custom/landing/lms-network-strip.ts",
            {i["to"] for i in manifest["installs"]},
        )
        lines = [
            i
            for i in manifest["integrations"]
            if i["target"] == "components/custom/landing/network-strip.ts"
        ]
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0]["placeholder"], "// @rokct-sdk-network-strip-start")
        self.assertRegex(lines[0]["replacement"], NETWORK_STRIP_LINE)
        self.assertIn(
            "components/custom/landing/network-strip.ts", manifest["requires"]
        )
        self.assertIn(
            "base_sdk >= 1.23.0",
            manifest["_comment"]["components/custom/landing/network-strip.ts"],
        )
        self.assertIn("1.18.0", manifest["_comment"]["about"])

    def test_says_off_everywhere_and_nothing_more(self):
        src = read(NETWORK_STRIP)
        self.assertIn('landing: "none"', src)
        self.assertIn("footer: false", src)
        self.assertIn("export default LMS_NETWORK_STRIP;", src)
        body = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
        body = re.sub(r"^\s*//.*$", "", body, flags=re.M)
        self.assertNotIn("http", body)
        self.assertNotIn(
            "import ",
            body,
            "imports nothing, so an older base still compiles the shell",
        )
        for tracker in ("utm", "ref=", "onClick", "gtag", "analytics"):
            self.assertNotIn(tracker, body)
        self.assertNotIn("Trusted by", body)

    def test_no_lms_template_draws_the_strip_itself(self):
        """The strip is base's; with the footer surface off nothing of this
        SDK may draw it or write its heading by hand. The hero's trustLine
        ("Trusted by learners...") is copy about learners, not the strip,
        and lives in lms-hero-copy.ts, which is not checked here."""
        for path in (FOOTER_SECTION, CONFIG, FOOTER_CHROME, HEADER_MENU):
            with self.subTest(file=os.path.relpath(path, SDK_ROOT)):
                # The code, not the comments that recount what base draws.
                code = re.sub(r"/\*.*?\*/", "", read(path), flags=re.S)
                code = re.sub(r"^\s*//.*$", "", code, flags=re.M)
                self.assertNotIn("NetworkStrip", code)
                self.assertNotIn("components/custom/network-strip", code)
                self.assertNotIn("Trusted by", code)
        footer = read(FOOTER_SECTION)
        self.assertIn("<FooterChromeRow", footer)
        self.assertNotIn(
            "networkStrip=", footer, "the registration, not a prop, keeps the strip off"
        )
        # The base floor is unchanged.
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        self.assertIn("base_sdk >= 1.26.0", changelog.split("## 1.17.0")[0])
        self.assertNotIn("base_sdk >= 1.27.0", changelog.split("## 1.17.0")[0])


class TestHeaderCollapse(unittest.TestCase):
    """1.20.0 (Ray, 2026-09-10: "the country code is lost in supacharge it
    is only in rokctai"; "since supacharge has not icon cant it fold and
    only leave the first letter as its icon?"): the header brand declares
    base_sdk's collapse with the market's code, and still no image - the
    letter tile is base_sdk 1.28.0's to draw."""

    def test_brand_declares_the_collapse_and_still_no_image(self):
        code = code_of(HEADER_MENU)
        self.assertIn(
            'brand: { logo: "none", collapse: { delayMs: 1500, code: marketCode } },',
            code,
        )
        # No icon path, no tile of this SDK's own: base draws the letter.
        self.assertNotIn('logo: "/', code)
        self.assertNotIn("<img", code)
        self.assertNotIn("brand-icon", code)

    def test_code_is_the_site_locales_region_and_no_country_is_spelled_here(self):
        code = code_of(HEADER_MENU)
        self.assertIn(
            'import LMS_SITE_METADATA from "@/components/custom/landing/lms-site-metadata";',
            code,
        )
        self.assertIn("return localeRegion(LMS_SITE_METADATA.locale);", code)
        # The letters live in lms-site-metadata.ts's locale only.
        self.assertNotRegex(code, r'"ZA"|\'ZA\'|South Africa')
        self.assertNotIn("getBrandingSync", code)
        self.assertIn(
            'locale: "en_ZA"', code_of(os.path.join(LANDING, "lms-site-metadata.ts"))
        )

    def test_locale_region_under_node(self):
        code = code_of(HEADER_MENU)
        match = re.search(r"^export function localeRegion\(.*?^}\n", code, re.S | re.M)
        self.assertIsNotNone(match, "localeRegion must be a top-level function")
        fn = match.group(0)
        self.assertNotRegex(
            fn,
            r"^\s*import\s",
            "localeRegion must stay import-free so node runs it bare",
        )
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not installed")
        cases = {
            "en_ZA": "ZA",
            "en-ZA": "ZA",
            " en_za ": "ZA",
            "zh_Hant_TW": "TW",
            "pt_BR": "BR",
            "en": "",
            "es_419": "",
            "und_Latn": "",
            "": "",
        }
        driver = (
            fn
            + """
const cases = JSON.parse(process.argv[2]);
const out = {};
for (const [locale, want] of Object.entries(cases)) out[locale] = localeRegion(locale);
out["<null>"] = localeRegion(null);
out["<undefined>"] = localeRegion(undefined);
process.stdout.write(JSON.stringify(out));
"""
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "locale-region.ts")
            with open(path, "w", encoding="utf-8") as f:
                f.write(driver)
            run = subprocess.run(
                [
                    node,
                    "--experimental-strip-types",
                    "--no-warnings",
                    path,
                    json.dumps(cases),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(run.returncode, 0, run.stderr)
        got = json.loads(run.stdout)
        for locale, want in cases.items():
            with self.subTest(locale=locale):
                self.assertEqual(got[locale], want)
        self.assertEqual(got["<null>"], "")
        self.assertEqual(got["<undefined>"], "")

    def test_manifest_and_changelog_name_the_base_floor_that_draws_the_tile(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        self.assertIn("1.28.0", notes["about"])
        # The header that draws the tile is 1.28.0's; the registry's floor
        # moved on to 1.29.0 with the stem rule (TestBrandString).
        # 1.26.0 moved the registry's floor on again, to 1.36.0 (TestHeaderGroups).
        # 1.29.0 moved the header's floor on to 1.40.0, the stem wordmark's
        # hook (TestHeaderStemWordmark), and 1.31.0 on to 1.41.0, the suffix
        # hook (TestFooterDownloads); the tile's 1.28.0 stays in the note.
        floors = {
            "components/custom/landing/header-menu.ts": "1.36.0",
            "components/custom/header.tsx": "1.41.0",
        }
        for key, floor in floors.items():
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                self.assertTrue(
                    notes[key].startswith(f"installed by base_sdk >= {floor}"),
                    notes[key],
                )
        self.assertIn(
            "Before that: installed by base_sdk >= 1.28.0",
            notes["components/custom/header.tsx"],
        )
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        self.assertIn("base_sdk >= 1.28.0", changelog.split("## 1.18.0")[0])


class TestHeaderGroups(unittest.TestCase):
    """1.23.0 (Ray, 2026-09-10: "some of menus in header i think there
    should have gone to mega menu"): the bar reads `[Explore v]  Pricing
    FAQ`. 1.26.0 (Ray, 2026-09-10: "header app links first. if possible
    put mobile apps in one row since supa dont have much menu"): the panel
    is Get the app (lead, one row), Explore, Platform, and the trigger's
    word is declared (base_sdk 1.36.0's megaLabel) so the bar is unchanged."""

    def setUp(self):
        self.menu = lift_header_menu()

    def test_groups_are_apps_explore_platform_in_that_order(self):
        self.assertEqual(
            [g["id"] for g in self.menu["groups"]], ["apps", "explore", "platform"]
        )
        self.assertEqual(
            [g["label"] for g in self.menu["groups"]],
            ["Get the app", "Explore", "Platform"],
        )

    def test_the_trigger_is_still_explore_through_mega_label(self):
        # base 1.36.0 draws the declared megaLabel as the bar's one trigger,
        # whichever group leads the panel.
        self.assertEqual(self.menu["megaLabel"], "Explore")
        self.assertNotEqual(self.menu["groups"][0]["label"], "Explore")

    def test_the_apps_lead_in_one_row(self):
        lead = self.menu["groups"][0]
        self.assertEqual(lead["id"], "apps")
        self.assertEqual(lead["layout"], "row")
        self.assertNotIn("badge", lead)
        for group in self.menu["groups"][1:]:
            with self.subTest(group=group["id"]):
                self.assertNotIn("layout", group)

    def test_explore_column_is_sessions_subjects_tutors_by_anchor(self):
        explore = self.menu["groups"][1]
        self.assertEqual(explore["label"], "Explore")
        self.assertEqual(
            explore["items"],
            [{"anchor": "sessions"}, {"anchor": "subjects"}, {"anchor": "tutors"}],
        )
        self.assertNotIn("badge", explore)

    def test_platform_column_is_features_then_partners_by_anchor(self):
        platform = self.menu["groups"][2]
        self.assertEqual(
            platform["items"], [{"anchor": "features"}, {"anchor": "partners"}]
        )

    def test_section_items_carry_no_label_and_no_badge_of_their_own(self):
        """Labels and badges are the sections' meta.nav: partners' "new" is
        lms-partners-section.tsx's, resolved by base, never restated here."""
        for group in self.menu["groups"][1:]:
            for item in group["items"]:
                with self.subTest(group=group["id"], item=item):
                    self.assertEqual(set(item), {"anchor"})
        self.assertIn(
            'nav: [{ id: "partners", label: "Partners", badge: "new" }]',
            read(PARTNERS_SECTION),
        )
        code = code_of(HEADER_MENU)
        self.assertNotIn('"new"', code)
        for word in (
            "Sessions",
            "Subjects",
            "Tutors",
            "Features",
            "Partners",
            "Pricing",
            "FAQ",
        ):
            self.assertNotIn(f'"{word}"', code)

    def test_apps_items_are_unchanged_and_now_first(self):
        apps = self.menu["groups"][0]
        self.assertEqual(apps["id"], "apps")
        self.assertEqual(
            [a["id"] for a in apps["items"]], [a["id"] for a in lift_apps(shown=True)]
        )
        for item in apps["items"]:
            with self.subTest(item=item["id"]):
                self.assertTrue(
                    item.get("description") or item.get("icon"), "an app is a card"
                )

    def test_flat_links_are_pricing_faq_then_about_and_nothing_else(self):
        """Two anchors and, since 1.31.1, ONE fixed route link (About, to
        corporate_sdk's /about; TestCompanyLinks has the ruling). No
        actions: sign-in and sign-up are the host header's own."""
        self.assertEqual(self.menu["anchors"], ["pricing", "faq"])
        self.assertEqual(
            self.menu["links"], [{"id": "about", "label": "About", "href": "/about"}]
        )
        self.assertNotIn("actions", self.menu)

    def test_pricing_is_still_dropped_when_no_plan_renders(self):
        """The rule is lms-pricing.tsx's `renders` predicate, which base asks
        before it lists a nav entry; the menu links the id and nothing else."""
        pricing = read(os.path.join(CUSTOM, "lms-pricing.tsx"))
        self.assertIn("renders: ({ plans }) => showsPricing(plans),", pricing)
        self.assertNotIn("pricing", json.dumps(self.menu["groups"]))

    def test_every_section_is_linked_exactly_once(self):
        ids = list(self.menu["anchors"])
        for group in self.menu["groups"][1:]:
            ids += [item["anchor"] for item in group["items"]]
        self.assertEqual(
            sorted(ids),
            sorted(
                [
                    "sessions",
                    "subjects",
                    "tutors",
                    "features",
                    "partners",
                    "pricing",
                    "faq",
                ]
            ),
        )
        self.assertEqual(len(ids), len(set(ids)))

    def test_manifest_and_changelog_record_the_fold(self):
        manifest = load_manifest()
        self.assertIn("Since 1.23.0", manifest["_comment"]["about"])
        entry = next(
            i
            for i in manifest["installs"]
            if i["to"] == "components/custom/landing/lms-header-menu.ts"
        )
        self.assertIn("Since 1.23.0", entry["_comment"])
        self.assertIn("[Explore v]  Pricing  FAQ", entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.22.0")[0]
        self.assertIn("## 1.23.0", changelog)
        self.assertIn("mega menu", changelog)

    def test_manifest_and_changelog_record_apps_first_and_the_floor(self):
        """1.26.0: the two base fields ship in base_sdk 1.36.0, so the
        registry and the panel partials both floor there."""
        manifest = load_manifest()
        # 1.26.0 or any later release: the apps-first layout and the floor stay.
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 26, 0)
        )
        notes = manifest["_comment"]
        for key in (
            "components/custom/landing/header-menu.ts",
            "components/custom/header-menu.tsx",
        ):
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                self.assertTrue(
                    notes[key].startswith("installed by base_sdk >= 1.36.0"), notes[key]
                )
                self.assertIn("1.26.0", notes[key])
        entry = next(
            i
            for i in manifest["installs"]
            if i["to"] == "components/custom/landing/lms-header-menu.ts"
        )
        self.assertIn("Since 1.26.0", entry["_comment"])
        self.assertIn('megaLabel: "Explore"', entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.25.0")[0]
        self.assertIn("## 1.26.0", changelog)
        self.assertIn("base_sdk floor is 1.36.0", changelog)
        self.assertIn('layout: "row"', changelog)
        source = code_of(HEADER_MENU)
        self.assertIn('megaLabel: "Explore",', source)
        self.assertIn('layout: "row",', source)
        self.assertEqual(source.count("layout:"), 1)


class TestBrandString(unittest.TestCase):
    """1.21.0 (Ray, 2026-09-10): the brand string is "supacharge.school",
    lowercase, wherever it is written as the brand. base_sdk 1.28.0's
    HeaderBrand has no name field - the wordmark text is the host's
    PLATFORM_NAME - so the name this SDK supplies is the site metadata's
    siteName, and the footer wordmark's accessible name says the same.

    1.22.0 (Ray, 2026-09-10): the landing HERO shows the name's STEM, never
    ".school" - derived from whatever name the shell renders ("we not hard
    coding but saying if value of x has a dot, do this") through base_sdk
    1.29.0's brandStemOf, the one stem rule the header already folds by.
    Metadata, <title>, canonical, og and the header keep the full name.

    1.24.0: base_sdk 1.32.0 renders that stem itself, on the server, when
    the hero copy declares `brand: "stem"` - so the copy declares it, the
    1.22.0 client rewrite is gone, and what this SDK still derives is the
    stem's character COUNT for the size rule, by the same brandStemOf."""

    # base_sdk 1.29.0's brandStemOf (components/custom/landing/header-menu.ts),
    # restated for the bare-node run: the composed build imports the real
    # one, which this SDK's tree does not carry. Same semantics, same edge
    # cases as base's header-brand.test.mts.
    BASE_BRAND_STEM_OF = """
const brandStemOf = (name) => {
  const trimmed = name?.trim() ?? "";
  const dot = trimmed.indexOf(".");
  if (dot <= 0) return null;
  return trimmed.slice(0, dot);
};
"""

    def hero_chars_under_node(self, names):
        code = code_of(THEME_TSX)
        match = re.search(
            r"^export function heroWordmarkChars\(.*?^}\n", code, re.S | re.M
        )
        self.assertIsNotNone(match, "heroWordmarkChars must be a top-level function")
        fn = match.group(0).replace("export function", "function", 1)
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not installed")
        driver = (
            self.BASE_BRAND_STEM_OF
            + fn
            + """
const names = JSON.parse(process.argv[2]);
const out = {};
for (const name of names) out[name] = heroWordmarkChars(name);
process.stdout.write(JSON.stringify(out));
"""
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "hero-chars.ts")
            with open(path, "w", encoding="utf-8") as f:
                f.write(driver)
            run = subprocess.run(
                [
                    node,
                    "--experimental-strip-types",
                    "--no-warnings",
                    path,
                    json.dumps(names),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_hero_copy_declares_the_stem(self):
        """base_sdk 1.32.0's HeroConfig.brand: "stem" renders
        brandStemOf(PLATFORM_NAME) in the hero on the server, the full name
        on the element's aria-label and title. The copy declares it and
        spells no name of its own for the wordmark."""
        code = code_of(HERO_COPY)
        self.assertIn('brand: "stem",', code)
        self.assertNotRegex(code, r'brand:\s*"name"')
        self.assertNotRegex(code, r'(name|wordmark|text):\s*"[Ss]upacharge')

    def test_no_client_rewrite_of_the_hero_wordmark_remains(self):
        """1.22.0's lms-hero-wordmark.ts (a MutationObserver that rewrote
        the frame's brand span to the stem after the sections loaded) is
        gone: no module, no install, no watch, no attribute it keyed on."""
        self.assertFalse(os.path.exists(HERO_WORDMARK), HERO_WORDMARK)
        theme = code_of(THEME_TSX)
        self.assertNotIn("watchHeroWordmark", theme)
        self.assertNotIn("lms-hero-wordmark", theme)
        self.assertNotIn("textContent", theme)
        self.assertNotRegex(theme, r"observe\(root\.body")
        self.assertNotIn("data-sc-brand-name", read(THEME_CSS))
        manifest = load_manifest()
        froms = [i["from"] for i in manifest["installs"]]
        self.assertNotIn(
            "templates/components/custom/landing/lms-hero-wordmark.ts", froms
        )
        for root, _dirs, files in os.walk(TEMPLATES):
            for name in files:
                if name.endswith((".ts", ".tsx", ".css")):
                    with self.subTest(file=name):
                        self.assertNotIn(
                            "data-sc-brand-name", read(os.path.join(root, name))
                        )

    def test_hero_chars_read_the_stem_rule_from_base_and_write_no_brand(self):
        """The count follows the very name base renders (PLATFORM_NAME) by
        the very rule base derives the stem with (brandStemOf, imported -
        not restated), so the size can never follow a different text."""
        code = code_of(THEME_TSX)
        self.assertIn('import { PLATFORM_NAME } from "@/app/config/platform";', code)
        self.assertIn(
            'import { brandStemOf } from "@/components/custom/landing/header-menu";',
            code,
        )
        self.assertRegex(code, r"return \(brandStemOf\(name\) \?\? name\)\.length;")
        self.assertNotRegex(code, r"(?i)supacharge")
        self.assertNotRegex(
            code,
            r'indexOf\("\."\)|split\("\."\)',
            "the dot rule belongs to base's brandStemOf",
        )

    def test_hero_chars_under_node(self):
        got = self.hero_chars_under_node(
            ["supacharge.school", "a.b.c", "x.", "  padded.name  ", "rokct", ".x", ""]
        )
        self.assertEqual(got["supacharge.school"], 10)
        self.assertEqual(got["a.b.c"], 1)
        self.assertEqual(got["x."], 1)
        self.assertEqual(got["  padded.name  "], 6)
        # No stem: the whole name is drawn, as base draws it (untrimmed).
        self.assertEqual(got["rokct"], 5)
        self.assertEqual(got[".x"], 2)
        self.assertEqual(got[""], 0)

    def test_hero_chars_are_in_the_first_html(self):
        """LmsTheme renders one <style> rule putting --hero-chars on the
        token class - a build constant, the same on the server and the
        client, so hydration has nothing to reconcile - and no effect
        sets it."""
        code = code_of(THEME_TSX)
        self.assertIn('HERO_CHARS_VAR = "--hero-chars"', code)
        self.assertRegex(
            code,
            r"return `\.\$\{LMS_THEME_CLASS\}\{\$\{HERO_CHARS_VAR\}:\$\{heroWordmarkChars\(name\)\}\}`;",
        )
        self.assertIn("return <style>{heroCharsRule(PLATFORM_NAME)}</style>;", code)
        self.assertNotIn("style.setProperty", code)

    def test_hero_size_rule_is_keyed_on_the_span_base_renders(self):
        """base fits the stem to its own 250px slot; the derived size stays
        here, on the one span base's frame renders under brand: "stem"
        (hero > column > brand row > slot > padding div > span), reading
        --hero-chars with the large size as the no-count fallback. The
        1.21.0 clamp for a client-rewritten full name is gone."""
        css = read(THEME_CSS)
        selector = ".sc-landing #hero > div > div:first-child > div > div:last-child > div > span"
        rules = re.findall(re.escape(selector) + r" \{([^}]*)\}", css)
        self.assertEqual(len(rules), 1, rules)
        self.assertRegex(
            rules[0],
            r"font-size:\s*min\(72px, calc\(\(100vw - 32px\) / \(var\(--hero-chars, 1\) \* 0\.\d+\)\)\) !important;",
        )
        self.assertIn("font-family: var(--sc-font-brand) !important;", rules[0])
        self.assertIn("color: var(--sc-ink) !important;", rules[0])
        self.assertNotIn("clamp(28px, 8.5vw, 72px)", css)
        self.assertNotIn("span > span", css)

    def test_manifest_and_changelog_retire_the_rewrite_and_name_the_floor(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        self.assertIn(
            "Since 1.22.0 the hero wordmark shows the site name's STEM", notes["about"]
        )
        self.assertIn(
            "Since 1.24.0 the theme class and the hero stem are in the FIRST HTML",
            notes["about"],
        )
        self.assertIn(
            "lms-hero-wordmark.ts and the watch lms-theme.tsx started - is gone",
            notes["about"],
        )
        self.assertIn("base_sdk floor is 1.32.0 since 1.24.0", notes["about"])
        self.assertIn("brandStemOf", notes["components/custom/landing/header-menu.ts"])
        self.assertIn("app/config/platform.ts", manifest["requires"])
        self.assertIn("PLATFORM_NAME", notes["app/config/platform.ts"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = changelog.split("## 1.23.0")[0]
        self.assertIn("base_sdk >= 1.32.0", head)
        self.assertIn('`brand: "stem"`', head)
        self.assertIn("`lms-hero-wordmark.ts`", head)
        self.assertIn("`heroWordmarkChars`", head)

    def test_site_name_is_the_brand_string(self):
        code = code_of(SITE_METADATA)
        self.assertIn('siteName: "supacharge.school",', code)
        self.assertRegex(code, r'title: "supacharge\.school — ')
        # The url #285 set stays, and the prose fields are not the brand.
        self.assertIn('url: "https://supacharge.school",', code)
        # 1.26.0 (Ray, 2026-09-10: the .app domain is dropped entirely and
        # must never be written into code again): the site url is the
        # .school host, and it is the only host this module's code writes.
        self.assertEqual(
            re.findall(r"https?://([A-Za-z0-9.-]+)", code), ["supacharge.school"]
        )
        self.assertIn('locale: "en_ZA"', code)
        self.assertRegex(code, r'description:\s*"Supacharge is the tutoring app')

    def test_wordmark_accessible_name_is_the_brand_string(self):
        code = code_of(WORDMARK)
        self.assertIn('title = "supacharge.school",', code)
        self.assertIn("aria-label={title}", code)

    def test_footer_wordmark_traces_no_registered_mark(self):
        """1.26.0 (Ray, 2026-09-10: "footer supa name has (r)"; the brand
        string is supacharge.school, never decorated): the traced ® that
        used to end LMS_WORDMARK_PATH is gone from the component and from
        the two installed svg files, and the viewBox ends just past the
        "e" instead of past the mark. The name's glyphs are untouched."""
        code = code_of(WORDMARK)
        path = re.search(r'const LMS_WORDMARK_PATH =\s*"([^"]+)";', code)
        self.assertIsNotNone(path)
        subpaths = [s for s in re.split(r"(?=M)", path.group(1)) if s.strip()]
        # The name is 10 glyphs; "a", "p", "e" carry counters, so the trace
        # has more sub-paths than letters, but every one starts inside the
        # name's width - nothing starts right of the "e" (x 658.1).
        self.assertEqual(len(subpaths), 18, len(subpaths))
        starts = [float(re.match(r"M(-?\d+\.?\d*)", s).group(1)) for s in subpaths]
        self.assertLess(max(starts), 660, starts)
        self.assertNotIn("M673.1 38.1", path.group(1))
        self.assertNotIn("M662.5", path.group(1))
        self.assertIn('export const LMS_WORDMARK_VIEWBOX = "0 0 660 124";', code)
        self.assertIn("Math.round((height * 660) / 124)", code)
        for name in ("supacharge-wordmark.svg", "supacharge-wordmark-ink.svg"):
            with self.subTest(file=name):
                svg = read(os.path.join(TEMPLATES, "public", "brand", name))
                self.assertIn('viewBox="0 0 660 124" width="660" height="124"', svg)
                self.assertNotIn("M673.1 38.1", svg)
                d = re.search(r' d="([^"]+)"', svg).group(1)
                self.assertEqual(
                    d, path.group(1), f"{name} is not the component's trace"
                )
        for src in (code, read(FOOTER_SECTION)):
            self.assertNotIn("\u00ae", src)
            self.assertNotIn("&reg;", src)
            self.assertNotIn("00ae", src)

    def test_header_supplies_no_second_spelling(self):
        # No name field exists on base's HeaderBrand; the brand line is as
        # 1.20.0 declared it, and the name is read from site metadata.
        code = code_of(HEADER_MENU)
        self.assertIn(
            'brand: { logo: "none", collapse: { delayMs: 1500, code: marketCode } },',
            code,
        )
        self.assertNotRegex(code, r'(name|text|label|wordmark):\s*"[Ss]upacharge')

    def test_no_other_casing_of_the_brand_is_written(self):
        # Rendered code only (the comments quote the ruling, spellings and all).
        for path in (SITE_METADATA, WORDMARK, HEADER_MENU, FOOTER_SECTION):
            with self.subTest(path=os.path.basename(path)):
                code = code_of(path)
                self.assertNotRegex(code, r"Supacharge School|Supacharge\.school")
        manifest = load_manifest()
        self.assertIn('siteName "supacharge.school"', manifest["_comment"]["about"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        self.assertIn("`supacharge.school`", changelog.split("## 1.20.0")[0])

    def test_hero_wordmark_renders_no_registered_mark(self):
        """1.21.0 (Ray, 2026-09-10: "hero dont show (R) for now i want to
        check if there is any trademark"): the hero wordmark's ::after rule
        is kept but switched off - `content: none` generates no box, so no ®
        and no margin gap after the name - until the trademark check lands.
        Since 1.24.0 it sits on the span base renders."""
        css = read(THEME_CSS)
        blocks = re.findall(r"div:last-child > div > span::after \{([^}]*)\}", css)
        self.assertEqual(len(blocks), 1, blocks)
        self.assertIn("content: none;", blocks[0])
        self.assertNotRegex(blocks[0], r'content:\s*"')
        self.assertNotIn("00ae", blocks[0])
        self.assertNotIn("\u00ae", blocks[0])


class TestServerHooks(unittest.TestCase):
    """1.24.0: base_sdk 1.32.0 renders the landing on the server, and the
    theme class reaches the first HTML through PageSectionMeta.rootClass
    (joined onto the landing root by base) instead of only through the
    client effect that put it on <html> after mount - so the no-JS render
    is themed. The effect stays for what only <html> can carry."""

    def test_theme_section_declares_the_root_class(self):
        code = code_of(THEME_SECTION)
        self.assertIn("rootClass: LMS_ROOT_CLASS,", code)
        self.assertRegex(
            code,
            # 1.31.3 adds `frame: true` after rootClass (TestSiteFrameAndHeroLogo).
            r"export const meta: PageSectionMeta = \{\s*order: -2,\s*nav: \[\],\s*rootClass: LMS_ROOT_CLASS,(\s*//[^\n]*)*\s*frame: true,\s*\};",
        )
        self.assertIn(
            'import { LMS_ROOT_CLASS } from "@/components/custom/landing/lms-theme-classes";',
            code,
        )
        self.assertIn(
            'import { LmsTheme } from "@/components/custom/landing/lms-theme";', code
        )

    def test_meta_and_its_class_come_from_server_readable_modules(self):
        """base reads meta in the server render; a "use client" module's
        exports are client references there whose properties read as
        undefined (Next compiles each to registerClientReference). So the
        section and the classes module carry no directive, the component
        it renders stays the client one, and the manifest installs the
        classes module."""
        for path in (THEME_SECTION, THEME_CLASSES):
            with self.subTest(path=os.path.basename(path)):
                self.assertNotIn("use client", code_of(path))
        self.assertIn('"use client";', code_of(THEME_TSX))
        classes = code_of(THEME_CLASSES)
        self.assertIn('import { lmsBrand, lmsSans } from "./lms-fonts";', classes)
        self.assertNotIn("useEffect", classes)
        manifest = load_manifest()
        pairs = {i["from"]: i["to"] for i in manifest["installs"]}
        self.assertEqual(
            pairs.get("templates/components/custom/landing/lms-theme-classes.ts"),
            "components/custom/landing/lms-theme-classes.ts",
        )

    def test_root_class_and_effect_share_one_list(self):
        """The server's list and the effect's list are the same constant:
        the token class and the two next/font variables, joined for base."""
        code = code_of(THEME_CLASSES)
        self.assertIn('LMS_THEME_CLASS = "sc-landing"', code)
        self.assertRegex(
            code,
            r"LMS_THEME_CLASSES: readonly string\[\] = \[\s*LMS_THEME_CLASS,\s*lmsSans\.variable,\s*lmsBrand\.variable,\s*\];",
        )
        self.assertIn('LMS_ROOT_CLASS = LMS_THEME_CLASSES.join(" ")', code)
        theme = code_of(THEME_TSX)
        self.assertIn(
            'import { LMS_THEME_CLASS, LMS_THEME_CLASSES } from "./lms-theme-classes";',
            theme,
        )
        self.assertNotRegex(theme, r'LMS_THEME_CLASS = "')

    def test_effect_is_idempotent_with_the_server_class(self):
        """<html> gets only the classes it lacks, and only those come off on
        unmount; the mode default and the mirror are unchanged."""
        code = code_of(THEME_TSX)
        self.assertIn(
            "const added = LMS_THEME_CLASSES.filter((name) => !root.classList.contains(name));",
            code,
        )
        self.assertIn("added.forEach((name) => root.classList.add(name));", code)
        self.assertIn("added.forEach((name) => root.classList.remove(name));", code)
        self.assertIn('if (defaulted) root.classList.add("dark");', code)
        self.assertIn('attributeFilter: ["class"]', code)

    def test_stylesheet_paints_the_root_and_lands_the_light_set_on_it(self):
        css = read(THEME_CSS)
        self.assertIn(".sc-landing body,\n.sc-landing:not(html) {", css)
        self.assertIn("html.sc-landing:not(.dark),\nhtml.light .sc-landing {", css)

    def test_manifest_and_changelog_name_the_floor(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        # 1.24.0 or any later release: the floor named here stays.
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 24, 0)
        )
        for key in (
            "components/custom/landing/page-sections.ts",
            "components/custom/landing/hero-config.ts",
        ):
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                self.assertIn("base_sdk >= 1.32.0", notes[key])
        self.assertIn("rootClass", notes["components/custom/landing/page-sections.ts"])
        self.assertIn(
            "HeroConfig.brand", notes["components/custom/landing/hero-config.ts"]
        )
        pairs = {i["from"]: i for i in manifest["installs"]}
        self.assertIn(
            "rootClass",
            pairs["templates/components/custom/lms-theme-section.tsx"]["_comment"],
        )
        self.assertIn(
            'brand: "stem"',
            pairs["templates/components/custom/landing/lms-hero-copy.ts"]["_comment"],
        )
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = changelog.split("## 1.23.0")[0]
        self.assertTrue(head.startswith("# Changelog\n\n## "))
        self.assertIn("\n## 1.24.0\n", head)
        self.assertIn("Requires base_sdk >= 1.32.0", head)
        self.assertIn("`PageSectionMeta.rootClass`", head)


class TestVersion(unittest.TestCase):
    def setUp(self):
        self.manifest = load_manifest()

    def test_changelog_leads_with_the_manifest_version(self):
        heads = re.findall(
            r"^## (\d+\.\d+\.\d+)$", read(os.path.join(SDK_ROOT, "CHANGELOG.md")), re.M
        )
        self.assertTrue(heads)
        self.assertEqual(heads[0], self.manifest["version"])

    def test_footer_advertises_the_manifest_version(self):
        match = re.search(r'LMS_LANDING_VERSION = "([^"]+)"', read(FOOTER_CHROME))
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1), self.manifest["version"])

    def test_manifest_names_the_base_floor_that_draws_the_cards(self):
        notes = self.manifest["_comment"]
        for key in (
            "components/custom/landing/header-menu.ts",
            "components/custom/header-menu.tsx",
        ):
            with self.subTest(key=key):
                self.assertIn(key, self.manifest["requires"])
                self.assertIn("1.18.0", notes[key])

    def test_manifest_names_the_base_floor_that_reads_the_brand(self):
        """The brand declaration is base_sdk 1.21.0's; the registry that
        types it and the header that reads it are required at that floor."""
        notes = self.manifest["_comment"]
        for key in (
            "components/custom/landing/header-menu.ts",
            "components/custom/header.tsx",
        ):
            with self.subTest(key=key):
                self.assertIn(key, self.manifest["requires"])
                self.assertIn("base_sdk >= 1.21.0", notes[key])

    def test_manifest_names_the_base_floor_that_ships_the_marks(self):
        """1.17.0: the mark files are base_sdk 1.26.0's, so the floor is
        1.26.0 - stated in the manifest, on the hero-config note and at the
        head of the changelog."""
        notes = self.manifest["_comment"]
        self.assertIn("1.26.0", notes["about"])
        self.assertIn(
            "components/custom/landing/hero-config.ts", self.manifest["requires"]
        )
        self.assertIn(
            "base_sdk >= 1.26.0", notes["components/custom/landing/hero-config.ts"]
        )
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        self.assertIn("base_sdk >= 1.26.0", changelog.split("## 1.16.0")[0])


def dart_founder():
    """The `founder_ray_thompson` tutor as the lms demo fixture
    (api.lms.tutors.json) carries it, keyed the way the TS entry is."""
    import json

    def rows(node):
        if isinstance(node, dict):
            if node.get("id") == "founder_ray_thompson":
                yield node
            for v in node.values():
                yield from rows(v)
        elif isinstance(node, list):
            for v in node:
                yield from rows(v)

    row = next(rows(json.loads(read(DART_CATALOG))))
    return {
        "id": row["id"],
        "name": row["display_name"],
        "title": row["title"],
        "subject": row["subject"],
        "bio": row["bio"],
        "photo": row["photo"],
        "introVideoRef": row["intro_video_ref"],
    }


def ts_founder():
    """The one LMS_FOUNDERS entry as lms-founders.ts writes it."""
    source = code_of(FOUNDERS)
    block = source[source.index("export const LMS_FOUNDERS") :]
    block = block[: block.index("];")]
    return dict(re.findall(r'(\w+):\s*\n?\s*"((?:[^"\\]|\\.)*)"', block))


class TestFounderCard(unittest.TestCase):
    """1.27.0 (Ray, 2026-09-10: corporate_sdk owns /about and /team as
    renderers; Supacharge's about page reuses lms's existing founder
    card). The Flutter founder card, ported unchanged in look and copy:
    every string is the Dart catalogue's, the badge and "Hear more" words
    are the card's, the section names the about page and never the
    landing, and the base floor is the page slot's."""

    def test_every_string_is_the_dart_catalogues(self):
        dart = dart_founder()
        ts = ts_founder()
        self.assertEqual(ts["id"], dart["id"])
        for field in ("name", "title", "subject", "bio"):
            with self.subTest(field=field):
                self.assertEqual(ts[field], dart[field], field)
        self.assertEqual(dart["name"], "Ray Thompson")
        self.assertEqual(dart["title"], "To the next level")
        self.assertEqual(dart["subject"], "Supacharge")
        # The portrait and the video are the same persona folder the Dart
        # half vendors (assets/team/founders/Ray_Thompson), served by the
        # shell at /team/...: the Dart path's tail is the web path's tail.
        self.assertEqual(ts["slug"], "founders/Ray_Thompson")
        self.assertTrue(
            dart["photo"].endswith(
                "/Ray_Thompson/appearance/renders/card_1080x1440.webp"
            ),
            dart["photo"],
        )
        self.assertTrue(
            dart["introVideoRef"].endswith("/Ray_Thompson/appearance/intro.mp4"),
            dart["introVideoRef"],
        )
        self.assertEqual(
            ts["introVideo"], "/team/founders/Ray_Thompson/appearance/intro.mp4"
        )
        # No other prose is written: the entry has exactly these fields.
        self.assertEqual(
            set(ts), {"id", "name", "title", "subject", "bio", "slug", "introVideo"}
        )

    def test_the_portrait_is_already_shipped_and_listed(self):
        assets = read(TEAM_ASSETS)
        self.assertIn('"founders/Ray_Thompson": [', assets)
        self.assertIn(
            '"/team/founders/Ray_Thompson/appearance/renders/card_1080x1440.webp",',
            assets,
        )
        self.assertTrue(
            os.path.isfile(
                os.path.join(
                    TEMPLATES,
                    "public",
                    "team",
                    "founders",
                    "Ray_Thompson",
                    "appearance",
                    "renders",
                    "card_1080x1440.webp",
                )
            )
        )
        founders = code_of(FOUNDERS)
        self.assertIn(
            'import { teamAssetsFor } from "@/components/custom/landing/team-assets";',
            founders,
        )
        self.assertIn(
            "return teamAssetsFor(founder.slug).includes(founder.introVideo) ? founder.introVideo : undefined;",
            founders,
        )

    def test_badge_and_hear_more_words_are_the_flutter_cards(self):
        """tutor_card.dart: 'founder' for exactly one founder, 'co-founder'
        once more join, 'hear_more' on the back; the card reads the three
        from CardLabels and writes none of them itself."""
        dart = read(DART_TUTOR_CARD)
        for key in ("'founder'", "'co-founder'", "'hear_more'"):
            self.assertIn(key, dart)
        config = code_of(CONFIG)
        self.assertIn('founder: "Founder",', config)
        self.assertIn('coFounder: "Co-Founder",', config)
        self.assertIn('hearMore: "Hear more",', config)
        for key in (
            "  founder: string;",
            "  coFounder: string;",
            "  hearMore: string;",
        ):
            self.assertIn(key, config)
        card = code_of(TUTOR_CARD)
        for word in ("Founder", "Co-Founder", "Hear more", "Tutor", "Assistant"):
            self.assertNotIn(f'"{word}"', card, f"the card writes {word} itself")
        self.assertIn("labels.coFounder", card)
        self.assertIn("labels.founder", card)
        self.assertIn("{labels.hearMore}", card)

    def test_card_founder_branch_mirrors_the_flutter_card(self):
        card = code_of(TUTOR_CARD)
        self.assertIn(
            'export type LmsTutorCardRole = "tutor" | "assistant" | "founder";', card
        )
        self.assertIn('const isFounder = role === "founder";', card)
        # No grade badge, whatever the persona lists; Co-Founder past one.
        self.assertIn(
            "const grade = isFounder ? null : gradeLabel(labels, tutor.grades);", card
        )
        self.assertIn("founderCount > 1", card)
        # The back: subject alone (the grade line is guarded by `grade`),
        # facts for tutors only, "Hear more" for founders only, disabled
        # with nothing wired, and the Start commitment for tutors only.
        self.assertRegex(
            card, r'\{isTutor && \(\s*<div className="flex flex-col gap-2">'
        )
        self.assertIn("{isFounder && !playing && (", card)
        self.assertIn("disabled={!onHearMore}", card)
        self.assertRegex(card, r"\{isTutor && \(\s*<Link")
        self.assertEqual(card.count("labels.startWith"), 1)
        # The video plays in the card, in place of the text, and ends back to it.
        self.assertIn("const playing = isFounder && introVideo !== undefined;", card)
        self.assertIn("onEnded={introVideo.onEnded}", card)
        # Tutor and assistant cards keep their data-card prefix.
        self.assertIn(
            'data-card={`${isFounder ? "founder" : "tutor"}:${persona.slug ?? name}`}',
            card,
        )

    def test_section_names_the_about_page_and_keeps_the_contract(self):
        entry = code_of(FOUNDER_SECTION)
        self.assertIsNone(USE_CLIENT_LINE_RE.search(entry))
        self.assertIn("export const meta: PageSectionMeta = {", entry)
        self.assertIn('  page: "about",', entry)
        self.assertIn("  nav: [],", entry)
        self.assertIn("  renders: () => true,", entry)
        self.assertIn('from "@/components/custom/lms-founder-section.client"', entry)
        client = code_of(FOUNDER_CLIENT)
        self.assertRegex(client.lstrip(), r'^"use client";')
        self.assertIn("useState<string | null>(null)", client)
        self.assertIn('role="founder"', client)
        self.assertIn("founderCount={founders.length}", client)
        self.assertIn(
            "onHearMore={video ? () => setPlaying(founder.id) : undefined}", client
        )
        self.assertIn('import "@/components/custom/landing/lms-theme.css";', client)
        self.assertIn("${LMS_ROOT_CLASS}", client)
        # The landing's own sections never render it, and nothing on the
        # landing links to a founders anchor.
        for path in (TUTORS_SECTION, TUTORS_CLIENT, HEADER_MENU):
            self.assertNotIn("founder", code_of(path).lower(), path)
        registered = dict(registered_sections())
        self.assertEqual(registered["lms-founder-section"], FOUNDER_SECTION)
        self.assertEqual(list(registered)[-1], "lms-founder-section")

    def test_manifest_and_changelog_name_the_floor(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        self.assertIn("1.27.0", notes["about"])
        self.assertIn("1.38.0", notes["about"])
        # 1.31.3 moved the registry's floor on to 1.47.0, the site frame
        # (TestSiteFrameAndHeroLogo); the page slot's 1.38.0 stays in the note.
        self.assertTrue(
            notes["components/custom/landing/page-sections.ts"].startswith(
                "installed by base_sdk >= 1.47.0"
            )
        )
        self.assertIn(
            "Before that: installed by base_sdk >= 1.38.0",
            notes["components/custom/landing/page-sections.ts"],
        )
        self.assertIn(
            "PageSectionMeta.page", notes["components/custom/landing/page-sections.ts"]
        )
        pairs = {i["from"]: i["to"] for i in manifest["installs"]}
        for name in (
            "landing/lms-founders.ts",
            "lms-founder-section.tsx",
            "lms-founder-section.client.tsx",
        ):
            self.assertEqual(
                pairs[f"templates/components/custom/{name}"],
                f"components/custom/{name}",
            )
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = changelog.split("## 1.26.0")[0]
        self.assertIn("\n## 1.27.0\n", head)
        self.assertIn("base_sdk >=\n  1.38.0", head)
        self.assertIn("`PageSectionMeta.page`", head)
        for line in head.splitlines():
            if line.startswith("#") and line != "# Changelog":
                self.assertRegex(line, r"^## \d+\.\d+\.\d+$", line)



class TestIntermediateHostPortraits(unittest.TestCase):
    """1.36.10: the Grades 4-6 hosts (Naledi, Chloe, Asanda) resolve portraits."""

    def test_hosts_have_renders(self):
        assets = read(TEAM_ASSETS)
        for slug in ("assistant_006", "assistant_007", "assistant_008"):
            for name in ("avatar_168.webp", "avatar_512.webp", "card_1080x1440.webp"):
                url = "/team/assistants/CAPS/%s/appearance/renders/%s" % (slug, name)
                self.assertIn('"%s"' % url, assets)
                self.assertTrue(os.path.isfile(os.path.join(SDK_ROOT, "templates/public" + url)), url)


def _base_sdk_root():
    """base_sdk's nextjs root: $ROKCT_BASE_SDK, else the sibling core clone."""
    env = os.environ.get("ROKCT_BASE_SDK")
    if env:
        return env
    return os.path.abspath(os.path.join(SDK_ROOT, os.pardir, os.pardir, os.pardir, "core", "base", "nextjs"))


class TestNoMadeUpCustomers(unittest.TestCase):
    """Nobody real has reviewed Supacharge yet, so the page shows no review
    and claims no customers (queue item 656)."""

    def test_the_section_stays_off_until_there_are_real_quotes(self):
        self.assertIn("  testimonials: null,", read(CONFIG))
        section = read(TESTIMONIALS_SECTION)
        self.assertIn("renders: showsTestimonials,", section)
        phrases = read(os.path.join(SDK_ROOT, "templates/app/lib/i18n/sdk/lms.json"))
        for name in ("Shireen", "Yusuf"):
            self.assertNotIn(name, read(CONFIG))
        self.assertNotIn("From students, parents and teachers", phrases)

    def test_no_claim_of_customers_or_live_lessons(self):
        hero = read(os.path.join(LANDING, "lms-hero-copy.ts"))
        self.assertNotIn("Trusted by learners", hero)
        self.assertNotIn("are live", read(CONFIG))


class TestSiteCredit(unittest.TestCase):
    """1.38.0: the footer ends with base_sdk 1.54.0's site credit,
    `© <year> Supacharge · Built with ♥ by ROKCT` (Ray, 2026-10-31: "all
    site will be copyright sitename then built with love (as heart) by
    ROKCT"), never the legal entity."""

    def setUp(self):
        with open(os.path.join(SDK_ROOT, "manifest.json"), encoding="utf-8") as f:
            self.manifest = json.load(f)

    def test_footer_chrome_names_no_legal_entity(self):
        chrome = read(FOOTER_CHROME)
        code = re.sub(r"^\s*//.*$", "", re.sub(r"/\*.*?\*/", "", chrome, flags=re.S), flags=re.M)
        body = code.split("export const LMS_FOOTER_CHROME: FooterChromeConfig = {", 1)[1].split("\n};", 1)[0]
        self.assertNotIn("copyrightHolder", body)
        self.assertNotIn("LMS_COPYRIGHT_HOLDER", body)
        self.assertNotIn("PTY", body)
        # base's FooterChromeConfig has no version any more, so a row that
        # passes one stops the website's build (queue item 656).
        self.assertNotRegex(body, r"\bversion\s*:")
        # No siteName override: the row names the host's PLATFORM_NAME.
        self.assertNotIn("siteName", body)
        # The footer section still ends with base's row, fed this config.
        section = read(FOOTER_SECTION)
        self.assertIn('import { FooterChromeRow } from "@/components/custom/footer-chrome";', section)
        self.assertIn(
            "config={{ ...LMS_FOOTER_CHROME, downloads: lmsFooterDownloads(apps), links: legalFooterLinks(terms) }}",
            section,
        )
        self.assertNotIn("©", re.sub(r"^\s*//.*$", "", section, flags=re.M))

    def test_manifest_names_the_base_floor_that_draws_the_credit(self):
        notes = self.manifest["_comment"]
        for key in ("components/custom/footer-chrome.tsx", "components/custom/landing/footer-chrome-config.ts"):
            with self.subTest(key=key):
                self.assertIn(key, self.manifest["requires"])
                self.assertTrue(notes[key].startswith("installed by base_sdk >= 1.54.0"), notes[key])
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.12")[0]
        self.assertIn("## 1.38.0", head)
        self.assertIn("Built with", head)

    def test_credit_line_reads_supacharge_built_with_love_by_cortex(self):
        """Executes base_sdk's own site-credit rules for this site's name
        (skips when no base_sdk >= 1.54.0 checkout is reachable)."""
        rules = os.path.join(_base_sdk_root(), "templates", "components", "custom", "landing", "site-credit.ts")
        node = shutil.which("node")
        if not os.path.isfile(rules) or not node:
            raise unittest.SkipTest("base_sdk >= 1.54.0 site-credit.ts or node not reachable (set ROKCT_BASE_SDK)")
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(rules, os.path.join(tmp, "site-credit.ts"))
            probe = os.path.join(tmp, "probe.mts")
            with open(probe, "w", encoding="utf-8") as f:
                f.write(
                    "import { siteCreditLine } from './site-credit.ts';\n"
                    "console.log(siteCreditLine('Supacharge', { year: 2026 }));\n"
                )
            run = subprocess.run(
                [node, "--experimental-strip-types", "--no-warnings", probe],
                capture_output=True, text=True, timeout=60, cwd=tmp,
            )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout.strip(), "\u00a9 2026 Supacharge \u00b7 Built with \u2665 by CORTEX")


if __name__ == "__main__":
    unittest.main()


SECTION_LINE_RE = re.compile(
    r'\{ id: "([^"]+)", load: \(\) => import\("@/components/custom/([^"]+)"\) \}'
)
USE_CLIENT_LINE_RE = re.compile(r'^\s*(?:"use client"|\'use client\');?\s*$', re.M)


def registered_sections():
    """(registry id, entry template path) for every page-sections line the
    manifest injects - the modules base loads on the server."""
    manifest = load_manifest()
    lines = [
        i
        for i in manifest["integrations"]
        if i["target"] == "components/custom/landing/page-sections.ts"
    ]
    out = []
    for line in lines:
        match = SECTION_LINE_RE.search(line["replacement"])
        assert match, line["replacement"]
        out.append((match.group(1), os.path.join(CUSTOM, match.group(2) + ".tsx")))
    return out


class TestServerSafeSections(unittest.TestCase):
    """1.24.0: base_sdk 1.32.0 loads every registered section on the server
    and reads its `meta` there, where a "use client" module's exports are
    client references whose properties read as undefined. So the ENTRY
    module of every section has no directive and exports `meta`; whatever
    needs the client lives in a sibling <name>.client.tsx that starts
    with "use client", is rendered by the entry and is installed by the
    manifest beside it."""

    def test_the_registry_names_every_section(self):
        ids = [i for i, _ in registered_sections()]
        self.assertEqual(
            ids,
            [
                "lms-theme-section",
                "lms-floating-nav",
                "lms-sessions-section",
                "lms-subjects-section",
                "lms-tutors-section",
                "lms-features-section",
                "lms-partners-section",
                "lms-pricing",
                "lms-faq-section",
                "lms-testimonials-section",
                "lms-footer-section",
                # 1.36.9: the team page's section, drawn on /team only
                # (meta.page "team"), never on the landing.
                "lms-team-section",
                # 1.36.16: the GSE milestone pill, before the hero (order -0.5).
                "lms-milestone-section",
                # 1.36.17: the GSE milestone band, before the footer (order 92).
                "lms-milestone-band-section",
                # 1.27.0: the founder card, registered here and drawn on /about
                # only (meta.page "about"), never on the landing.
                "lms-founder-section",
            ],
        )

    def test_every_landing_section_has_a_floating_nav_stop(self):
        """1.37.2 (Ray, 2026-10-16: "the floating nav on the side has no
        milestone section which make me think it is missing other
        sections"): every section drawn in the landing's flow (order >= 0,
        no `page`) lists a floating-nav entry, in page order, so each has a
        tick, a tooltip and an aria-label. The one exception is the footer
        section, which base's own "Footer" entry already ends the nav with.
        Overlays (a negative order) sit in the hero's tick."""
        flow = []
        for section_id, path in registered_sections():
            meta = re.search(
                r"export const meta: PageSectionMeta = \{(.*?)\n?\};", code_of(path), re.S
            )
            self.assertIsNotNone(meta, section_id)
            body = meta.group(1)
            if "page:" in body:
                continue
            order = float(re.search(r"order: (-?[\d.]+)", body).group(1))
            if order < 0:
                continue
            labels = re.findall(r"label: ([^,}\s]+)", body)
            flow.append((order, section_id, labels))
        flow.sort()
        self.assertEqual(
            [(section_id, labels) for _, section_id, labels in flow],
            [
                ("lms-sessions-section", ['"Sessions"']),
                ("lms-subjects-section", ['"Subjects"']),
                ("lms-tutors-section", ['"Tutors"']),
                ("lms-features-section", ['"Features"']),
                ("lms-partners-section", ['"Partners"']),
                ("lms-pricing", ['"Pricing"']),
                ("lms-faq-section", ['"FAQ"']),
                ("lms-testimonials-section", ['"Testimonials"']),
                ("lms-milestone-band-section", ["LMS_MILESTONE_NAV_LABEL"]),
                ("lms-footer-section", []),
            ],
        )
        # Every tick is a button with a name: "Scroll to <label>".
        nav = code_of(os.path.join(CUSTOM, "lms-floating-nav.client.tsx"))
        self.assertIn("aria-label={`Scroll to ${item.label}", nav)

    def test_every_entry_is_installed_has_no_directive_and_exports_meta(self):
        installed = {i["to"] for i in load_manifest()["installs"]}
        for section_id, path in registered_sections():
            with self.subTest(section=section_id):
                self.assertTrue(os.path.exists(path), path)
                self.assertIn(f"components/custom/{section_id}.tsx", installed)
                code = code_of(path)
                self.assertIsNone(
                    USE_CLIENT_LINE_RE.search(code),
                    f"{section_id}.tsx starts a client module",
                )
                self.assertRegex(code, r"export const meta: PageSectionMeta = ")
                self.assertRegex(code, r"export default ")
                for hook in (
                    "useState(",
                    "useEffect(",
                    "useMemo(",
                    "useMediaQuery(",
                    "framer-motion",
                    "window.",
                    "document.",
                ):
                    self.assertNotIn(
                        hook,
                        code,
                        f"{section_id}.tsx keeps {hook} out of the server-readable entry",
                    )

    def test_each_client_half_starts_with_the_directive_is_installed_and_rendered(self):
        manifest = load_manifest()
        pairs = {i["from"]: i["to"] for i in manifest["installs"]}
        halves = 0
        for section_id, path in registered_sections():
            client = path[:-4] + ".client.tsx"
            if not os.path.exists(client):
                continue
            halves += 1
            with self.subTest(section=section_id):
                code = code_of(client)
                self.assertRegex(
                    code.lstrip(),
                    r'^"use client";',
                    f"{section_id}.client.tsx must start with the directive",
                )
                self.assertNotIn("export const meta", code)
                self.assertEqual(
                    pairs.get(f"templates/components/custom/{section_id}.client.tsx"),
                    f"components/custom/{section_id}.client.tsx",
                )
                entry = code_of(path)
                self.assertIn(f'from "@/components/custom/{section_id}.client"', entry)
        self.assertEqual(
            halves,
            7,
            "floating nav, subjects (1.36.0), tutors, pricing, faq, the founder section and the team section (1.36.9) carry a client half",
        )

    def test_pricing_keeps_its_pure_rule_in_the_entry(self):
        entry = code_of(os.path.join(CUSTOM, "lms-pricing.tsx"))
        self.assertIn("const showsPricing = (plans: LandingPlan[]) =>", entry)
        self.assertIn("renders: ({ plans }) => showsPricing(plans),", entry)
        client = code_of(os.path.join(CUSTOM, "lms-pricing.client.tsx"))
        self.assertNotIn("showsPricing", client)
        self.assertIn("if (!config || plans.length === 0) return null;", client)

    def test_manifest_and_changelog_state_the_contract(self):
        about = load_manifest()["_comment"]["about"]
        self.assertIn("Since 1.24.0 every registered section ENTRY module", about)
        self.assertIn("<name>.client.tsx", about)
        self.assertIn(
            "`<name>.client.tsx`", read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        )


def lift_subjects():
    """LMS_LANDING_CONFIG.subjects as node reads it: the block lifted out of
    the config literal (strings and arrays only, so it evaluates bare)."""
    source = read(CONFIG)
    match = re.search(r"^  subjects: \{\n.*?^  \},$", source, re.S | re.M)
    if not match:
        raise AssertionError("subjects block not found in lms-landing-config.ts")
    literal = "const S = {\n" + match.group(0)[len("  subjects: {\n") : -1] + ";"
    script = literal + "\nconsole.log(JSON.stringify(S));\n"
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "subjects.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write(script)
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


class TestCurricula(unittest.TestCase):
    """1.25.0 - Ray, 2026-09-10: "add soon label in curriculum for
    cambridge". Cambridge joins the curriculum line as the third
    curriculum with base's MenuLabel pill after it; the subjects eyebrow
    and the Subjects feature card both render the one line."""

    def test_cambridge_is_the_last_curriculum_and_the_only_one_marked_soon(self):
        subjects = lift_subjects()
        self.assertEqual(subjects["eyebrow"], "Built for")
        self.assertEqual(
            [c["name"] for c in subjects["curricula"]], ["CAPS", "IEB", "Cambridge"]
        )
        self.assertEqual(
            subjects["curricula"][-1], {"name": "Cambridge", "badge": "soon"}
        )
        for c in subjects["curricula"][:-1]:
            with self.subTest(curriculum=c["name"]):
                self.assertNotIn("badge", c)

    def test_the_word_soon_is_never_written_in_copy(self):
        for path in (CONFIG, CURRICULA, SUBJECTS_SECTION, SUBJECTS_CLIENT, FEATURES_SECTION):
            with self.subTest(path=os.path.basename(path)):
                strings = re.findall(r'"([^"\n]*)"', code_of(path).replace("/lms-opening-soon", ""))
                for text in strings:
                    if re.search(r"\bsoon\b", text, re.I):
                        # 1.37.3: the one exception is the kids mode card's
                        # pill label (kidsMode.soonLabel), drawn only where
                        # the generated R-3 pack availability says so.
                        if path == CONFIG and text == "Coming soon":
                            continue
                        self.assertEqual(
                            text,
                            "soon",
                            f"'soon' only as the badge value, not copy: {text!r}",
                        )
        self.assertNotIn("Built for CAPS and IEB", code_of(CONFIG))

    def test_line_renders_the_pill_right_after_cambridge_and_nothing_disabled(self):
        source = code_of(CURRICULA)
        self.assertNotIn("use client", source)
        self.assertIn(
            'import { MenuLabel } from "@/components/custom/menu-label";', source
        )
        self.assertIn(
            'import type { Curriculum } from "@/components/custom/landing/lms-landing-config";',
            source,
        )
        # The name and its pill share one non-breaking span: the pill comes
        # right after the name, on the same line, and nothing else follows.
        # Since 1.30.0 the span is also the border-only rectangle
        # (TestCambridgeOutline): the class and the attribute ride it. Since
        # 1.36.0 the span can be asked for without a badge (a live phase's
        # tab, TestPhaseTabs), so the pill follows the badge alone.
        self.assertRegex(
            source,
            r'<span\s+className="[^"]*whitespace-nowrap[^"]*"\s+data-curriculum-outlined=""\s*>\s*\{item\.name\}\s*\{item\.badge \? <MenuLabel badge=\{item\.badge\} /> : null\}\s*</span>',
        )
        self.assertNotIn("aria-disabled", source)
        self.assertNotIn("<a", source)

    def test_separators_read_caps_comma_ieb_and_cambridge(self):
        fn = re.search(
            r"export function curriculumSeparator\(.*?\n\}", read(CURRICULA), re.S
        ).group(0)
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not installed")
        script = (
            fn + "\nconst names = ['CAPS', 'IEB', 'Cambridge'];\n"
            "console.log(JSON.stringify(names.map((n, i) => curriculumSeparator(i, names.length) + n).join('')));\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sep.mts")
            with open(path, "w", encoding="utf-8") as f:
                f.write(script)
            run = subprocess.run(
                [node, "--experimental-strip-types", "--no-warnings", path],
                capture_output=True,
                text=True,
                timeout=60,
            )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(
            json.loads(run.stdout.strip().splitlines()[-1]), "CAPS, IEB and Cambridge"
        )

    def test_eyebrow_and_subjects_card_both_render_the_one_line(self):
        subjects = code_of(SUBJECTS_SECTION)
        self.assertNotIn("use client", subjects)
        self.assertRegex(
            subjects, r'<p className="sc-eyebrow">\s*<LmsCurricula />\s*</p>'
        )
        self.assertNotIn("config.eyebrow", subjects)
        features = code_of(FEATURES_SECTION)
        self.assertNotIn("use client", features)
        self.assertIn(
            'import { LmsCurricula } from "@/components/custom/landing/lms-curricula";',
            features,
        )
        self.assertRegex(
            features,
            r'feature\.curricula \? \(\s*<li className="sc-feature-line">\s*<span>\s*<LmsCurricula />',
        )
        card = [it for it in lift_features()["items"] if it["name"] == "Subjects"][0]
        self.assertTrue(card.get("curricula"))
        # 1.36.0: the live phases' grades, one line each (TestPhaseTabs);
        # 1.36.1: the Senior Phase tab is Grades 7 to 9; the card merges
        # the live phases into one row.
        self.assertEqual(card["lines"], ["Grades 7 to 12"])
        for it in lift_features()["items"]:
            if it["name"] != "Subjects":
                with self.subTest(card=it["name"]):
                    self.assertNotIn("curricula", it)

    def test_manifest_and_changelog_record_cambridge(self):
        manifest = load_manifest()
        # 1.25.0 or any later release: the line stays.
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 25, 0)
        )
        entry = [
            e
            for e in manifest["installs"]
            if e["from"].endswith("landing/lms-curricula.tsx")
        ]
        self.assertEqual(len(entry), 1)
        self.assertEqual(entry[0]["to"], "components/custom/landing/lms-curricula.tsx")
        self.assertIn("Cambridge", entry[0]["_comment"])
        self.assertIn("components/custom/menu-label.tsx", manifest["requires"])
        self.assertIn("1.25.0", manifest["_comment"]["about"])
        self.assertIn(
            "Cambridge", manifest["_comment"]["components/custom/menu-label.tsx"]
        )
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = changelog.split("## 1.24.0")[0]
        self.assertIn("## 1.25.0", head)
        self.assertIn("Cambridge", head)
        self.assertIn("add soon label in curriculum for cambridge", head)
        # The footer advertises the manifest version (TestVersion); it moved on with 1.26.0.
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )


class TestHeaderStemWordmark(unittest.TestCase):
    """1.29.0 (Ray, 2026-09-11: on supacharge.school the "Supacharge"
    wordmark was in the right font in the hero and in the footer but not
    in the header): the header's stem wordmark - base's BrandStemWordmark,
    which base_sdk 1.40.0 marks `data-brand-wordmark="stem"`, the hook it
    also puts on the hero's span - takes the hero wordmark rule's face,
    style, weight and tracking from ONE rule in lms-theme.css, and nothing
    of the hero's size, line height, colour or transform."""

    HERO = ".sc-landing #hero > div > div:first-child > div > div:last-child > div > span"
    HEADER = '.sc-landing header [data-brand-wordmark="stem"]'
    SHARED = ("font-family", "font-style", "font-weight", "letter-spacing")

    @staticmethod
    def declarations(block):
        """`property: value` pairs of one rule body, `!important` stripped,
        so a declaration the hero forces over base's inline style and the
        header's plain one compare on their values."""
        found = {}
        for line in block.split(";"):
            if ":" not in line:
                continue
            prop, _, value = line.partition(":")
            found[prop.strip()] = " ".join(value.replace("!important", "").split())
        return found

    def rule(self, selector):
        css = read(THEME_CSS)
        rules = re.findall(re.escape(selector) + r" \{([^}]*)\}", css)
        self.assertEqual(len(rules), 1, (selector, rules))
        return self.declarations(rules[0])

    def test_header_rule_carries_the_hero_wordmarks_face_style_weight_and_tracking(self):
        hero = self.rule(self.HERO)
        header = self.rule(self.HEADER)
        for prop in self.SHARED:
            with self.subTest(prop=prop):
                self.assertIn(prop, hero)
                self.assertIn(prop, header)
                self.assertEqual(header[prop], hero[prop])
        # The face is the token both read, never a family written twice.
        self.assertEqual(header["font-family"], "var(--sc-font-brand)")
        self.assertEqual(header["font-style"], "italic")
        self.assertEqual(header["font-weight"], "900")
        self.assertNotIn("Montserrat", read(THEME_CSS).split(self.HEADER)[1].split("}")[0])

    def test_header_rule_leaves_the_heros_size_colour_and_the_code_alone(self):
        header = self.rule(self.HEADER)
        self.assertEqual(set(header), set(self.SHARED))
        css = read(THEME_CSS)
        # One header rule, keyed on base's hook, scoped through <header>;
        # the only other rule on the hook is 1.31.0's `tld` colour rule
        # (TestFooterDownloads), which never reaches the stem.
        self.assertEqual(css.count("[data-brand-wordmark"), 2)
        self.assertEqual(css.count('[data-brand-wordmark="stem"]'), 1)
        self.assertEqual(css.count(self.HEADER), 1)
        # The hero rule is untouched (TestBrandString holds its size).
        hero = self.rule(self.HERO)
        self.assertIn("font-size", hero)
        self.assertEqual(hero["line-height"], "1")
        self.assertEqual(hero["color"], "var(--sc-ink)")
        # No brand string anywhere near the rule: the hook is the key.
        for name in ("supacharge", "Supacharge"):
            self.assertNotIn(name, css.split("data-brand-wordmark")[1].split("}")[0])

    def test_manifest_and_changelog_floor_the_header_at_the_hook(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 29, 0)
        )
        notes = manifest["_comment"]
        self.assertIn("components/custom/header.tsx", manifest["requires"])
        note = notes["components/custom/header.tsx"]
        # 1.31.0 moved the floor on to 1.41.0 (the suffix hook); the stem
        # hook's 1.40.0 stays in the note as the floor before that.
        self.assertTrue(note.startswith("installed by base_sdk >= 1.41.0 ("), note)
        self.assertIn("Before that: installed by base_sdk >= 1.40.0 (", note)
        self.assertIn('data-brand-wordmark="stem"', note)
        self.assertIn("1.29.0", note)
        self.assertIn("base_sdk floor for components/custom/header.tsx is 1.40.0 since 1.29.0", notes["about"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.28.0")[0].split())
        self.assertIn("## 1.29.0", head)
        self.assertIn("base_sdk >= 1.40.0", head)
        self.assertIn('`.sc-landing header [data-brand-wordmark="stem"]`', head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.29.0", head)


class TestCambridgeOutline(unittest.TestCase):
    """1.30.0 (Ray, 2026-09-10: "i think cambridge and its label should be
    in a border only rectangle to give it distiction."): the badged
    curriculum and its pill sit in ONE border-only rectangle - the span
    lms-curricula.tsx already gives a badged name, now carrying
    `sc-curriculum-outlined` and `data-curriculum-outlined` - drawn by one
    rule in lms-theme.css with the primary token (Ray, 2026-09-11: "give
    the border primary color"), no fill and 10px corners. An unbadged name
    (CAPS, IEB) has no span and no outline."""

    RULE = ".sc-curriculum-outlined"

    def rule(self):
        css = read(THEME_CSS)
        rules = re.findall(re.escape(self.RULE) + r" \{([^}]*)\}", css)
        self.assertEqual(len(rules), 1, rules)
        return TestHeaderStemWordmark.declarations(rules[0])

    def test_only_the_badged_branch_wraps_and_the_wrapper_carries_the_hooks(self):
        source = code_of(CURRICULA)
        body = re.search(
            r"function CurriculumName\(.*?\n\}", source, re.S
        ).group(0)
        # The unbadged branch returns the bare name: no span, no class -
        # unless the caller asked for the rectangle (1.36.0, `outlined`: a
        # live phase's tab, TestPhaseTabs), which LmsCurricula never does.
        self.assertIn("if (!item.badge && !outlined) return <>{item.name}</>;", body)
        self.assertEqual(body.count("<span"), 1)
        self.assertEqual(body.count("sc-curriculum-outlined"), 1)
        self.assertEqual(body.count("data-curriculum-outlined"), 1)
        # Class and attribute are on the one span that holds name and pill;
        # the pill follows a badge and nothing else.
        self.assertRegex(
            body,
            r'<span\s+className="sc-curriculum-outlined [^"]*whitespace-nowrap[^"]*"\s+data-curriculum-outlined=""\s*>\s*\{item\.name\}\s*\{item\.badge \? <MenuLabel badge=\{item\.badge\} /> : null\}\s*</span>',
        )
        self.assertNotIn("outlined", re.search(r"export function LmsCurricula\(.*?\n\}", source, re.S).group(0))
        # Nothing else in the sheet or the landing markup takes the hook.
        self.assertEqual(code_of(CURRICULA).count("data-curriculum-outlined"), 1)
        for path in (SUBJECTS_SECTION, SUBJECTS_CLIENT, FEATURES_SECTION, CONFIG):
            with self.subTest(path=os.path.basename(path)):
                self.assertNotIn("sc-curriculum-outlined", code_of(path))
                self.assertNotIn("data-curriculum-outlined", code_of(path))
        # Cambridge is still the only badged curriculum, so the only outline.
        badged = [c["name"] for c in lift_subjects()["curricula"] if c.get("badge")]
        self.assertEqual(badged, ["Cambridge"])

    def test_the_rule_is_a_primary_border_only_rectangle_with_10px_corners(self):
        rule = self.rule()
        self.assertEqual(rule["border"], "1px solid var(--sc-primary)")
        self.assertEqual(rule["background"], "transparent")
        self.assertEqual(rule["border-radius"], "10px")
        self.assertEqual(rule["padding"], "2px 8px")
        self.assertEqual(
            set(rule), {"border", "background", "border-radius", "padding"}
        )
        css = read(THEME_CSS)
        self.assertEqual(css.count(self.RULE), 1)
        block = css.split(self.RULE + " {")[1].split("}")[0]
        self.assertNotIn("!important", block)
        self.assertNotIn("#", block)  # the token, never a hard-coded colour
        for name in ("supacharge", "Supacharge", "Cambridge", "CAIE"):
            self.assertNotIn(name, block)
        # The primary token the rule reads is the one .sc-chip-primary
        # borders with (one definition, both themes), never a hex here.
        self.assertRegex(css, r"--sc-primary:\s*#[0-9a-fA-F]{6};")
        chip_primary = css.split(".sc-chip-primary {")[1].split("}")[0]
        self.assertIn("border-color: var(--sc-primary);", chip_primary)

    def test_manifest_changelog_and_footer_say_1_30_0(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 30, 0)
        )
        notes = manifest["_comment"]
        self.assertIn("1.30.0", notes["about"])
        self.assertIn("border-only rectangle", notes["about"])
        self.assertIn("give the border primary color", notes["about"])
        entry = [
            e
            for e in manifest["installs"]
            if e["from"].endswith("landing/lms-curricula.tsx")
        ][0]
        self.assertIn("Since 1.30.0", entry["_comment"])
        self.assertIn("sc-curriculum-outlined", entry["_comment"])
        # The base floors are where 1.29.0 left them.
        self.assertIn("base_sdk >= 1.40.0", notes["components/custom/header.tsx"])
        self.assertIn("base_sdk >= 1.14.0", notes["components/custom/menu-label.tsx"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.29.0")[0].split())
        self.assertIn("## 1.30.0", head)
        self.assertIn("i think cambridge and its label should be in a border only rectangle", head)
        self.assertIn("`.sc-curriculum-outlined`", head)
        self.assertIn("give the border primary color", head)
        self.assertIn("`border: 1px solid var(--sc-primary)`", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.30.0", head)
        self.assertIn("No base_sdk floor moves", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )


TEAM = os.path.join(SDK_ROOT, os.pardir, "team")
ROSTER = os.path.join(TEAM, "tutors", "CAPS", "roster.json")
ASSISTANTS_ROSTER = os.path.join(TEAM, "assistants", "CAPS", "roster.json")
WEEKLY_GRID = os.path.join(TEAM, "schedule", "CAPS", "weekly_grid.json")


def lift_config_block(key):
    """LMS_LANDING_CONFIG.<key> as node reads it: the top-level block lifted
    out of the config literal (strings, numbers and arrays only, so it
    evaluates bare) - lift_subjects for any such block."""
    source = read(CONFIG)
    match = re.search(r"^  " + key + r": \{\n.*?^  \},$", source, re.S | re.M)
    if not match:
        raise AssertionError(f"{key} block not found in lms-landing-config.ts")
    literal = "const B = {\n" + match.group(0)[len(f"  {key}: {{\n") : -1] + ";"
    script = literal + "\nconsole.log(JSON.stringify(B));\n"
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, f"{key}.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write(script)
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


def run_client_functions(names, script, path=SUBJECTS_CLIENT):
    """Run `script` under node after the named exported functions of a
    client module (the subjects client half unless `path` says otherwise),
    lifted out of it as the curricula test lifts curriculumSeparator; the
    last stdout line, parsed as JSON."""
    source = read(path)
    fns = []
    for name in names:
        match = re.search(r"export function " + name + r"\(.*?\n\}", source, re.S)
        if not match:
            raise AssertionError(f"{name} not found in {os.path.basename(path)}")
        fns.append(match.group(0))
    node = shutil.which("node")
    if not node:
        raise unittest.SkipTest("node is not installed")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "tabs.mts")
        with open(path, "w", encoding="utf-8") as f:
            f.write("type Phase = { name: string; badge?: string };\n")
            f.write("\n".join(fns) + "\n" + script + "\n")
        run = subprocess.run(
            [node, "--experimental-strip-types", "--no-warnings", path],
            capture_output=True,
            text=True,
            timeout=60,
        )
    if run.returncode != 0:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout.strip().splitlines()[-1])


class TestPhaseTabs(unittest.TestCase):
    """1.36.0 (Ray, 2026-10-02, on the 1.35.2 section: "i think there has to
    be another for grade R-3 with its subjects and make those rectangle
    clickable with default to grade 8-9. i also think this section also
    need another soon with grade 4-7"): the subjects section is grade-phase
    tabs - one clickable rectangle per CAPS phase, in grade order, the two
    on their way with the soon pill, Grades 8 to 9 selected on first paint
    - and the grid below is the selected phase's own subjects, the live
    ones with the roster's tutor duos.

    1.36.1 (Ray, 2026-10-02, approving the regrouping): the tabs are the
    CAPS phases by subject set - Grades R to 3 and Grades 4 to 6 on their
    way, Grades 7 to 9 (the default; Grades 8 and 9 live, Grade 7 on the
    way as the phase's `pending` chip) and Grades 10 to 12 - and the row of
    tabs is landing/lms-grade-tabs.tsx."""

    FET_NAMES = {
        "maths": "Mathematics",
        "physical_sciences": "Physical Sciences",
        "accounting": "Accounting",
        "economics": "Economics",
        "geography": "Geography",
        "maths_literacy": "Mathematical Literacy",
    }

    def setUp(self):
        self.subjects = lift_subjects()
        self.phases = self.subjects["phases"]
        self.by_grades = {p["grades"]: p for p in self.phases}

    def tutor_names(self):
        """Roster id -> display name, through the tutors section's own entries."""
        return {t["slug"]: t["name"] for t in lift_config_block("tutors")["tutors"]}

    def test_the_four_phases_in_grade_order_two_on_their_way(self):
        self.assertEqual(
            [p["grades"] for p in self.phases],
            ["Grades R to 3", "Grades 4 to 6", "Grades 7 to 9", "Grades 10 to 12"],
        )
        self.assertEqual(
            [p["name"] for p in self.phases],
            ["Foundation Phase", "Intermediate Phase", "Senior Phase", "FET Phase"],
        )
        self.assertEqual(
            [p.get("badge") for p in self.phases], ["soon", "soon", None, None]
        )
        for p in self.phases:
            with self.subTest(phase=p["name"]):
                self.assertTrue(p["text"].strip())
                self.assertTrue(p["subjects"])
                # "soon" is only ever a badge value, never copy.
                for words in [p["name"], p["grades"], p["text"]] + [
                    s["name"] for s in p["subjects"]
                ] + [s.get("grades", "") for s in p["subjects"]] + [
                    p.get("pending", {}).get("grades", "")
                ]:
                    self.assertNotIn("soon", words.lower())
        # The fixed badge and its one grades line are gone from the config.
        self.assertNotIn("grades", set(self.subjects) - {"phases"})
        self.assertNotIn("subjects", self.subjects)

    def test_the_default_tab_is_grades_7_to_9_and_live(self):
        default = [p for p in self.phases if p["name"] == self.subjects["defaultPhase"]]
        self.assertEqual(len(default), 1)
        self.assertEqual(default[0]["grades"], "Grades 7 to 9")
        self.assertNotIn("badge", default[0])
        # The client picks it by name, falls back to the first live phase,
        # and never to a phase on its way while a live one exists.
        picked = run_client_functions(
            ["defaultPhaseOf"],
            "const phases = %s;\n"
            "console.log(JSON.stringify(["
            "defaultPhaseOf(phases, %s)?.name,"
            "defaultPhaseOf(phases, 'nowhere')?.name,"
            "defaultPhaseOf(phases.filter((p) => p.badge), 'nowhere')?.name,"
            "]));" % (json.dumps(self.phases), json.dumps(self.subjects["defaultPhase"])),
        )
        self.assertEqual(picked, ["Senior Phase", "Senior Phase", "Foundation Phase"])
        client = code_of(SUBJECTS_CLIENT)
        self.assertRegex(
            client,
            r"useState<string \| undefined>\(\s*\(\) => \(config \? defaultPhaseOf\(phases, config\.defaultPhase\)\?\.name : undefined\),?\s*\)",
        )

    def test_phases_on_their_way_name_subjects_and_the_rosters_cast(self):
        r3 = self.by_grades["Grades R to 3"]
        # 1.37.3: all four CAPS Foundation Phase subjects (TestR3Availability).
        self.assertEqual(
            [s["name"] for s in r3["subjects"]],
            [
                "Mathematics",
                "English Home Language",
                "Life Skills",
                "English First Additional Language",
            ],
        )
        self.assertIn("Kids mode", r3["text"])
        # 1.36.4: the Primer wording under the CAPS names, R to 3 only.
        # 1.37.1: the lines name only what the bundled Grade R Term 1 packs
        # teach (TestKidsModeCards checks them against the packs).
        self.assertEqual(
            [s.get("skills") for s in r3["subjects"]],
            [
                "Grade R, Term 1: the numbers 1 to 4, and circles, squares, triangles, rectangles and hearts",
                "Grade R, Term 1: the sounds a, v, g, m, j, k and i, and writing each letter",
                None,
                None,
            ],
        )
        for phase in self.by_grades.values():
            if phase is not r3:
                self.assertTrue(all("skills" not in s for s in phase["subjects"]))
        self.assertIn("one app a parent and child share", r3["text"])
        g46 = self.by_grades["Grades 4 to 6"]
        self.assertEqual(g46["name"], "Intermediate Phase")
        self.assertEqual(
            [(s["name"], s.get("grades")) for s in g46["subjects"]],
            [
                ("Mathematics", None),
                ("English Home Language", None),
                ("Natural Sciences and Technology", None),
                ("Social Sciences", None),
                ("Life Skills", None),
            ],
        )
        self.assertIn("Foundation Phase", g46["text"])
        self.assertIn("On the way", g46["text"])
        # Neither phase on its way has a part still to come: it all is.
        for phase in (r3, g46):
            self.assertNotIn("pending", phase)
        # 1.36.22 (Ray, 2026-10-09: "cards for grade4-6 subjects dont have
        # tutors"): Grades 4 to 6 name the roster's intermediate_phase duos
        # where it casts one and nobody where it does not; Grades R to 3
        # name the one kids mode tutor (assistants roster foundation_phase).
        with open(ROSTER, encoding="utf-8") as f:
            inter = json.load(f)["intermediate_phase"]
        names = self.tutor_names()
        expected = {
            inter["subject_names"][key]: [names[duo["expert"]], names[duo["simplifier"]]]
            for key, duo in inter["subjects"].items()
        }
        self.assertEqual(
            {s["name"]: s["tutors"] for s in g46["subjects"] if "tutors" in s}, expected
        )
        self.assertEqual(
            [s["name"] for s in g46["subjects"] if "tutors" not in s],
            ["English Home Language", "Life Skills"],
        )
        with open(os.path.join(TEAM, "assistants", "CAPS", "roster.json"), encoding="utf-8") as f:
            r3_tutor = json.load(f)["foundation_phase"]["tutor"]
        for subject in r3["subjects"]:
            with self.subTest(subject=subject["name"]):
                self.assertNotIn("tutors", subject)
                self.assertEqual(subject["tutor"], names[r3_tutor])
        self.assertIn('<dt className="text-[var(--sc-ink-2)]">{t("lms.tutor")}</dt>', read(SUBJECTS_CLIENT))

    def test_grades_7_to_9_are_the_rosters_senior_phase_duos(self):
        with open(ROSTER, encoding="utf-8") as f:
            senior = json.load(f)["senior_phase"]
        names = self.tutor_names()
        phase = self.by_grades["Grades 7 to 9"]
        self.assertEqual(phase["name"], "Senior Phase")
        self.assertNotIn("badge", phase)
        rows = {(s["name"], s.get("grades")): s["tutors"] for s in phase["subjects"]}
        self.assertEqual(senior["grades"], [8, 9])
        expected = {}
        for key, duo in senior["subjects"].items():
            subject = senior["subject_names"][key]
            if "grade_duos" in duo:
                for grade, g_duo in duo["grade_duos"].items():
                    expected[(subject, f"Grade {grade}")] = [
                        names[g_duo["expert"]],
                        names[g_duo["simplifier"]],
                    ]
            else:
                expected[(subject, None)] = [names[duo["expert"]], names[duo["simplifier"]]]
        self.assertEqual(rows, expected)
        self.assertEqual(
            [s["name"] for s in phase["subjects"]],
            [
                "Mathematics",
                "Natural Sciences",
                "Social Sciences",
                "Economic and Management Sciences",
                "Economic and Management Sciences",
                "Technology",
                "Technology",
            ],
        )
        # The text counts the weekly grid's evenings: five since Technology
        # took Thursday (2026-10-04), no free weekday.
        with open(WEEKLY_GRID, encoding="utf-8") as f:
            grid = json.load(f)
        for grade in ("8", "9"):
            with self.subTest(grade=grade):
                self.assertEqual(grid["student_live_sessions_per_week"][grade], 5)
                self.assertNotIn(grade, grid["free_weekday"])
        # Grade 7 (reused duos, 2026-10-04) adds Technology (1.36.13): five
        # evenings, no free weekday. The "Thursday free" copy names Grades 8
        # and 9, the live ones; Grade 7 is still listed as on its way, with
        # Technology coming soon.
        self.assertEqual(grid["student_live_sessions_per_week"]["7"], 5)
        self.assertNotIn("7", grid["free_weekday"])
        self.assertIn("Technology still to come", phase["text"])
        self.assertIn("every weekday evening", phase["text"])
        self.assertIn("Technology on Thursday still to come", phase["text"])
        # The tab is live; inside it, plain words for which grades are, and
        # the one still on its way as a chip with the pill, not the tab.
        self.assertIn("Grades 8 and 9: a subject on every weekday evening", phase["text"])
        # Supacharge is not open yet, so nothing on the page is live today.
        self.assertNotIn("live", phase["text"])
        self.assertIn("Grade 7 is on the way", phase["text"])
        self.assertEqual(phase["pending"], {"grades": "Grade 7", "badge": "soon"})
        # The subjects are the roster's, by its own names, and nothing
        # outside it - no Life Orientation anywhere (Technology is a roster
        # subject since 2026-10-04).
        self.assertEqual(
            {s["name"] for s in phase["subjects"]}, set(senior["subject_names"].values())
        )
        for p in self.phases:
            for gone in ("Life Orientation",):
                with self.subTest(phase=p["name"], gone=gone):
                    self.assertNotIn(gone, [s["name"] for s in p["subjects"]])
        client = code_of(SUBJECTS_CLIENT)
        self.assertRegex(
            client,
            r"\{selected\.pending \? \(\s*<span[^>]*>\s*<LmsPhaseGrades phase=\{selected\.pending\} />\s*</span>\s*\) : null\}",
        )

    def test_grades_10_to_12_are_the_rosters_fet_duos_as_before(self):
        with open(ROSTER, encoding="utf-8") as f:
            fet = json.load(f)["subjects"]
        names = self.tutor_names()
        phase = self.by_grades["Grades 10 to 12"]
        rows = {s["name"]: s["tutors"] for s in phase["subjects"]}
        self.assertEqual(
            rows,
            {
                self.FET_NAMES[key]: [names[duo["expert"]], names[duo["simplifier"]]]
                for key, duo in fet.items()
            },
        )
        self.assertEqual(
            [s["name"] for s in phase["subjects"]],
            [
                "Mathematics",
                "Physical Sciences",
                "Accounting",
                "Economics",
                "Geography",
                "Mathematical Literacy",
            ],
        )
        for subject in phase["subjects"]:
            self.assertNotIn("grades", subject)
        with open(WEEKLY_GRID, encoding="utf-8") as f:
            grid = json.load(f)
        self.assertEqual(grid["student_live_sessions_per_week"]["10"], 5)
        self.assertEqual(grid["paired_tracks"], ["maths", "maths_literacy"])
        self.assertIn("Six subjects", phase["text"])
        self.assertIn("Mathematics and Mathematical Literacy share an evening", phase["text"])

    def test_tabs_are_buttons_with_the_tabs_pattern_and_no_hover(self):
        # 1.36.1: the row of tabs is lms-grade-tabs.tsx, rendered here.
        tabs = code_of(GRADE_TABS)
        self.assertRegex(read(GRADE_TABS).lstrip(), r'^"use client";')
        self.assertIn('role="tablist"', tabs)
        self.assertIn("aria-label={label}", tabs)
        self.assertRegex(
            tabs,
            r'<button\s+key=\{tab\.name\}\s+ref=\{[^}]*\}\s*\}\s+type="button"\s+role="tab"\s+id=\{ids\.tab\}\s+aria-selected=\{isSelected\}\s+aria-controls=\{ids\.panel\}\s+tabIndex=\{isSelected \? 0 : -1\}\s+className=\{tab\.kidsMode \? "sc-phase-tab sc-phase-tab-kids" : "sc-phase-tab"\}\s+onClick=\{\(\) => onSelect\(tab\.name\)\}\s+onKeyDown=',
        )
        # The tab's only content is the rectangle lms-curricula.tsx draws,
        # asked for on every tab so a live one gets it too.
        self.assertRegex(
            tabs,
            r'onKeyDown=\{\(event\) => onKeyDown\(event, index\)\}\s*>\s*(?:\{\s*\}\s*)?<LmsPhaseGrades phase=\{tab\.kidsMode \? \{ \.\.\.tab, badge: undefined \} : tab\} outlined />\s*(?:\{\s*\}\s*)?\{tab\.kidsMode \? <LmsKidsButterfly /> : null\}\s*</button>',
        )
        self.assertEqual(tabs.count("<LmsPhaseGrades"), 1)
        self.assertNotIn("useState", tabs)
        client = code_of(SUBJECTS_CLIENT)
        self.assertRegex(read(SUBJECTS_CLIENT).lstrip(), r'^"use client";')
        self.assertIn(
            'import { LmsGradeTabs, gradeTabIds } from "@/components/custom/landing/lms-grade-tabs";',
            client,
        )
        self.assertRegex(
            client,
            r"<LmsGradeTabs\s+tabs=\{phases\}\s+selected=\{selected\.name\}\s+onSelect=\{setSelectedName\}\s+label=\{config\.heading\}\s+prefix=\{prefix\}\s*/>",
        )
        self.assertNotIn('role="tab"', client)
        self.assertNotIn("nextTabIndex", client)
        # The pending chip is the one other rectangle here.
        self.assertEqual(client.count("<LmsPhaseGrades"), 1)
        self.assertIn('role="tabpanel"', client)
        self.assertIn("id={ids.panel}", client)
        self.assertIn("aria-labelledby={ids.tab}", client)
        self.assertIn("const ids = gradeTabIds(prefix, selected.name);", client)
        # 1.37.1: the map picks KidsSubjectCard for a kidsMode phase.
        self.assertIn("{selected.subjects.map((subject, index) => {", client)
        self.assertIn("sc-row", client)
        for source, hovers in ((client, 1), (tabs, 0)):
            for word in ("onMouseEnter", "onMouseOver", "onPointerEnter", "hover:"):
                with self.subTest(word=word, hovers=hovers):
                    # The card's border tint on hover is the one hover in
                    # the client half, as the 1.35.2 grid had; nothing
                    # selects a tab on hover.
                    if word == "hover:":
                        self.assertEqual(source.count(word), hovers)
                    else:
                        self.assertNotIn(word, source)
            self.assertNotIn("useSearchParams", source)
            self.assertNotIn("localStorage", source)
        # Roving tabindex: the arrows and Home/End move along the list.
        moves = run_client_functions(
            ["nextTabIndex"],
            "console.log(JSON.stringify(["
            "nextTabIndex('ArrowRight', 3, 4), nextTabIndex('ArrowLeft', 0, 4),"
            "nextTabIndex('Home', 2, 4), nextTabIndex('End', 0, 4),"
            "nextTabIndex('ArrowDown', 1, 4), nextTabIndex('ArrowUp', 1, 4),"
            "nextTabIndex('Enter', 2, 4), nextTabIndex('a', 2, 4)]));",
            path=GRADE_TABS,
        )
        self.assertEqual(moves, [0, 3, 0, 3, 2, 0, 2, 2])
        ids = run_client_functions(
            ["slugOf", "gradeTabIds"],
            "console.log(JSON.stringify(gradeTabIds('subjects', 'Senior Phase')));",
            path=GRADE_TABS,
        )
        self.assertEqual(
            ids, {"tab": "subjects-tab-senior-phase", "panel": "subjects-panel-senior-phase"}
        )

    def test_entry_keeps_meta_and_the_heading_and_renders_the_client_half(self):
        entry = code_of(SUBJECTS_SECTION)
        self.assertIn(
            'import { LmsSubjectsPhases } from "@/components/custom/lms-subjects-section.client";',
            entry,
        )
        self.assertIn("<LmsSubjectsPhases id={id} />", entry)
        self.assertIn("if (!config || config.phases.length === 0) return null;", entry)
        for gone in ("sc-badge-primary", "config.grades", "config.subjects", "LmsPhaseGrades", "phase.text"):
            with self.subTest(gone=gone):
                self.assertNotIn(gone, entry)
        self.assertNotIn("sc-badge-primary", code_of(SUBJECTS_CLIENT))

    def test_the_sheet_fills_the_selected_rectangle_and_nothing_hovers(self):
        css = read(THEME_CSS)
        self.assertEqual(css.count(".sc-phase-tab {"), 1)
        tab = css.split(".sc-phase-tab {")[1].split("}")[0]
        self.assertIn("border: 0;", tab)
        self.assertIn("background: transparent;", tab)
        self.assertIn("cursor: pointer;", tab)
        selected = css.split('.sc-phase-tab[aria-selected="true"] > span {')[1].split("}")[0]
        self.assertIn("background: var(--sc-primary);", selected)
        self.assertIn("color: #ffffff;", selected)
        self.assertIn(".sc-phase-tab:focus-visible {", css)
        self.assertNotIn(".sc-phase-tab:hover", css)
        # The rectangle's own rule is still the one of TestCambridgeOutline.
        self.assertEqual(css.count(".sc-curriculum-outlined"), 1)

    def test_subjects_card_and_faq_name_the_live_and_the_coming_grades(self):
        card = [it for it in lift_features()["items"] if it["name"] == "Subjects"][0]
        live = [p["grades"] for p in self.phases if not p.get("badge")]
        self.assertEqual(
            card["lines"], [live[0].rsplit(" to ", 1)[0] + " to " + live[-1].rsplit(" to ", 1)[1]]
        )
        self.assertTrue(card.get("phases"))
        features = code_of(FEATURES_SECTION)
        self.assertRegex(
            features,
            r"\(LMS_LANDING_CONFIG\.subjects\?\.phases \?\? \[\]\)\.filter\(\(phase\) => phase\.badge\)",
        )
        answer = [
            q for q in lift_config_block("faq")["items"] if q["question"] == "Which subjects and grades?"
        ][0]["answer"]
        self.assertEqual(card["lines"], ["Grades 7 to 12"])
        self.assertEqual(
            [p["grades"] for p in self.phases if p.get("badge")],
            ["Grades R to 3", "Grades 4 to 6"],
        )
        for words in (
            "Grades 8 to 12, with the same tutors all the way through",
            "Grades 8 and 9: Mathematics, Natural Sciences, Social Sciences and Economic and Management Sciences",
            "Grades 10 to 12: Mathematics, Physical Sciences, Accounting, Economics, Geography and Mathematical Literacy",
            "On the way: Grade 7",
            "Grades 4 to 6, the Intermediate Phase",
            "Foundation Phase, Grades R to 3",
        ):
            with self.subTest(words=words):
                self.assertIn(words, answer)
        self.assertNotIn("soon", answer.lower())

    def test_manifest_changelog_and_footer_say_1_36_0(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 36, 0)
        )
        pairs = {i["from"]: i for i in manifest["installs"]}
        client = pairs["templates/components/custom/lms-subjects-section.client.tsx"]
        self.assertEqual(client["to"], "components/custom/lms-subjects-section.client.tsx")
        self.assertIn("Since 1.36.0", client["_comment"])
        self.assertIn("make those rectangle clickable with default to grade 8-9", client["_comment"])
        entry = pairs["templates/components/custom/lms-subjects-section.tsx"]
        self.assertIn("lms-subjects-section.client.tsx", entry["_comment"])
        about = manifest["_comment"]["about"]
        self.assertIn("Since 1.36.0", about)
        self.assertIn("subjects.defaultPhase", about)
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.35.2")[0].split())
        self.assertIn("## 1.36.0", head)
        self.assertIn("make those rectangle clickable with default to grade 8-9", head)
        self.assertIn("`lms-subjects-section.client.tsx`", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.36.0", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )

    def test_manifest_changelog_and_footer_say_1_36_1(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 36, 1)
        )
        pairs = {i["from"]: i for i in manifest["installs"]}
        tabs = pairs["templates/components/custom/landing/lms-grade-tabs.tsx"]
        self.assertEqual(tabs["to"], "components/custom/landing/lms-grade-tabs.tsx")
        self.assertIn("Since 1.36.1", tabs["_comment"])
        self.assertIn("Since 1.36.1", manifest["_comment"]["about"])
        self.assertIn("tutors.gradeFilters", manifest["_comment"]["about"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.36.0")[0].split())
        self.assertIn("## 1.36.1", head)
        self.assertIn('"Grades 4 to 6"', head)
        self.assertIn('"Grades 7 to 9"', head)
        self.assertIn('"All Grades"', head)
        self.assertIn("`landing/lms-grade-tabs.tsx`", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.36.1", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )


class TestFoundationSkills(unittest.TestCase):
    """1.36.4: the Grades R to 3 subjects carry a short skills line."""

    def test_card_draws_skills_and_versions_move(self):
        client = read(os.path.join(SDK_ROOT, "templates/components/custom/lms-subjects-section.client.tsx"))
        self.assertIn("{subject.skills}", client)
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        self.assertGreaterEqual(tuple(int(n) for n in manifest["version"].split(".")), (1, 39, 0))
        head = " ".join(read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.36.3")[0].split())
        self.assertIn('"Arithmetic, patterns, shapes, measuring"', head)
        self.assertIn('"Reading, writing, phonics"', head)
        self.assertRegex(read(FOOTER_CHROME), r'LMS_LANDING_VERSION = "1\.(37\.12|3[89]\.\d+|[4-9]\d\.\d+)"')


class TestKidsModeCards(unittest.TestCase):
    """1.37.1 (Ray, 2026-10-16: "make the card for grade r-3 in nextjs
    landing page be kids mode"): the Grades R to 3 subject cards wear the
    app's kids mode look, the R-3 library's fixed cream palette, and say
    only what the app ships for R-3 today."""

    DART = os.path.join(SDK_ROOT, os.pardir, "dart")
    R3_PAGES = os.path.join(DART, "lib", "src", "common", "presentation", "pages", "r3")
    PACKS = os.path.join(DART, "templates", "assets", "r3_packs")

    def setUp(self):
        self.phases = lift_subjects()["phases"]
        self.r3 = next(p for p in self.phases if p["grades"] == "Grades R to 3")

    def dart_colors(self):
        session = read(os.path.join(self.R3_PAGES, "r3_session_page.dart"))
        picture = read(os.path.join(self.R3_PAGES, "widgets", "r3_picture.dart"))
        bg = re.search(r"kR3Background = Color\(0xFF([0-9A-F]{6})\)", session).group(1)
        ink = re.search(r"kR3Ink = Color\(0xFF([0-9A-F]{6})\)", picture).group(1)
        block = re.search(r"kR3TileColors = \[(.*?)\];", picture, re.S).group(1)
        tiles = re.findall(r"Color\(0xFF([0-9A-F]{6})\)", block)
        return bg, ink, tiles

    def test_only_the_r3_phase_is_kids_mode(self):
        # 1.37.5: kidsMode also carries the parents' day (TestKidsDay).
        labels = {k: v for k, v in self.r3["kidsMode"].items() if k != "day"}
        self.assertEqual(
            labels,
            {"badge": "Kids mode", "tutorLabel": "AI tutor", "soonLabel": "Coming soon"},
        )
        for phase in self.phases:
            if phase is not self.r3:
                self.assertNotIn("kidsMode", phase)

    def test_text_is_honest_ai_tutor_and_a_profile_per_child(self):
        text = self.r3["text"]
        self.assertIn("AI tutor", text)
        self.assertIn("a parent sets up a profile for each child", text)
        # R-3 is pre-recorded, never live (lesson_models.dart kR3TutorPersona).
        self.assertNotIn("live", text)

    def test_skills_name_only_what_the_bundled_packs_teach(self):
        with open(os.path.join(self.PACKS, "index.json"), encoding="utf-8") as f:
            packs = json.load(f)["packs"]
        # Grade R Term 1 is all the app bundles; nothing past it is named.
        self.assertTrue(all("/gradeR/term1/" in p for p in packs))
        # 1.37.3: a subject without packs has no skills line at all.
        with_packs = {p.split("/", 1)[0] for p in packs}
        for subject in self.r3["subjects"]:
            if subject["key"] in with_packs:
                self.assertTrue(subject["skills"].startswith("Grade R, Term 1: "))
            else:
                self.assertNotIn("skills", subject)
        maths = [p for p in packs if p.startswith("maths/")]
        for word in ("one", "two", "three", "four", "circle", "square", "triangle", "rectangle", "heart"):
            self.assertTrue(any(word in p for p in maths), word)
        english = [p for p in packs if p.startswith("english_home_language/")]
        for letter in ("a", "v", "g", "m_j", "k_i"):
            self.assertTrue(any(p.endswith(f"_sound_{letter}.json") for p in english), letter)
            self.assertTrue(any(p.endswith(f"_write_{letter}.json") for p in english), letter)

    def test_css_is_the_r3_librarys_palette_and_fixed(self):
        bg, ink, tiles = self.dart_colors()
        css = read(THEME_CSS)
        self.assertIn(f"--sc-kids-bg: #{bg.lower()};", css)
        self.assertIn(f"--sc-kids-ink: #{ink.lower()};", css)
        for i, tile in enumerate(tiles, start=1):
            self.assertIn(f"--sc-kids-tile-{i}: #{tile.lower()};", css)
        # Fixed: no theme rule restyles a kids class.
        for line in css.splitlines():
            if "sc-kids" in line and line.rstrip().endswith("{"):
                self.assertNotIn(".dark", line)
                self.assertNotIn(".light", line)

    def test_client_mirrors_the_tiles_and_draws_the_kids_card(self):
        _, _, tiles = self.dart_colors()
        client = code_of(SUBJECTS_CLIENT)
        block = re.search(r"KIDS_TILE_COLORS = \[(.*?)\] as const", client, re.S).group(1)
        self.assertEqual(re.findall(r'"#([0-9A-F]{6})"', block), tiles)
        self.assertIn("selected.kidsMode ?", client)
        self.assertIn("<KidsSubjectCard", client)
        self.assertIn("{labels.badge}", client)
        self.assertIn("{labels.tutorLabel}", client)
        self.assertIn('data-kids-card=""', client)

    def test_version_and_changelog(self):
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        self.assertGreaterEqual(tuple(int(n) for n in manifest["version"].split(".")), (1, 39, 0))
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.0")[0]
        self.assertIn("## 1.37.1", head)
        self.assertIn("kids mode", head)
        self.assertRegex(read(FOOTER_CHROME), r'LMS_LANDING_VERSION = "1\.(37\.12|3[89]\.\d+|[4-9]\d\.\d+)"')


R3_AVAILABILITY = os.path.join(LANDING, "lms-r3-availability.ts")
R3_GENERATOR = os.path.join(SDK_ROOT, "scripts", "gen_r3_availability.py")
R3_INDEX = os.path.join(
    SDK_ROOT, os.pardir, "dart", "templates", "assets", "r3_packs", "index.json"
)


def load_r3_generator():
    """scripts/gen_r3_availability.py as a module, so the tests render the
    file exactly as the script would."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("gen_r3_availability", R3_GENERATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def r3_subjects_with_packs():
    """R3_SUBJECTS_WITH_PACKS as the committed generated file lists it."""
    match = re.search(
        r"R3_SUBJECTS_WITH_PACKS: readonly string\[\] = (\[.*?\]);",
        read(R3_AVAILABILITY),
    )
    return json.loads(match.group(1))


class TestR3Availability(unittest.TestCase):
    """1.37.3 (Ray, 2026-10-16: "i think show all but if we add soon will it
    change on its own when lessons for the third is available?"): the
    Grades R to 3 tab names all four CAPS Foundation Phase subjects, and the
    "Coming soon" pill on a kids card is derived from the app's shipped R-3
    packs (r3_packs/index.json, through the generated lms-r3-availability.ts),
    never typed into the config."""

    KEYS = {
        "Mathematics": "maths",
        "English Home Language": "english_home_language",
        "Life Skills": "life_skills",
        "English First Additional Language": "english_first_additional_language",
    }

    def setUp(self):
        phases = lift_subjects()["phases"]
        self.r3 = next(p for p in phases if p["grades"] == "Grades R to 3")
        self.subjects = self.r3["subjects"]

    def soon_of(self, keys, with_packs):
        return run_client_functions(
            ["kidsSubjectSoon"],
            "const keys = %s;\nconst withPacks = %s;\n"
            "console.log(JSON.stringify(keys.map((k) => kidsSubjectSoon(k ?? undefined, withPacks))));"
            % (json.dumps(keys), json.dumps(with_packs)),
        )

    def test_the_four_foundation_phase_subjects_in_order_with_pack_keys(self):
        self.assertEqual(
            [(s["name"], s["key"]) for s in self.subjects], list(self.KEYS.items())
        )
        for s in self.subjects:
            with self.subTest(subject=s["name"]):
                self.assertEqual(s["tutor"], "Kavitha")
                self.assertNotIn("soon", s)
                self.assertNotIn("badge", s)

    def test_fal_is_grades_1_to_3_and_the_rest_the_whole_phase(self):
        grades = {s["name"]: s.get("grades") for s in self.subjects}
        self.assertEqual(grades.pop("English First Additional Language"), "Grades 1 to 3")
        self.assertEqual(set(grades.values()), {None})
        client = code_of(SUBJECTS_CLIENT)
        kids = client[client.index("function KidsSubjectCard"):]
        self.assertIn("{subject.grades}", kids[: kids.index("export function LmsSubjectsPhases")])

    def test_soon_is_derived_from_the_shipped_packs(self):
        keys = [s["key"] for s in self.subjects]
        with_packs = r3_subjects_with_packs()
        self.assertEqual(with_packs, ["english_home_language", "maths"])
        self.assertEqual(self.soon_of(keys, with_packs), [False, False, True, True])
        # The flip: once Life Skills packs ship, its pill comes off by itself.
        self.assertEqual(
            self.soon_of(keys, with_packs + ["life_skills"]), [False, False, False, True]
        )
        # No key, no claim either way.
        self.assertEqual(self.soon_of([None], []), [False])
        client = code_of(SUBJECTS_CLIENT)
        self.assertIn(
            'import { R3_SUBJECTS_WITH_PACKS } from "@/components/custom/landing/lms-r3-availability";',
            client,
        )
        self.assertIn("kidsSubjectSoon(subject.key, R3_SUBJECTS_WITH_PACKS)", client)
        self.assertIn("{labels.soonLabel}", client)
        self.assertIn('data-kids-soon=""', client)
        self.assertIn(".sc-kids-badge-upcoming {", read(THEME_CSS))

    def test_every_subject_with_packs_has_a_card(self):
        keys = {s["key"] for s in self.subjects}
        for subject in r3_subjects_with_packs():
            with self.subTest(subject=subject):
                self.assertIn(subject, keys)

    def test_generated_file_is_fresh(self):
        gen = load_r3_generator()
        with open(R3_INDEX, encoding="utf-8") as f:
            packs = json.load(f)["packs"]
        self.assertEqual(
            read(R3_AVAILABILITY),
            gen.render(packs),
            "lms-r3-availability.ts is stale: run python3 lms/nextjs/scripts/gen_r3_availability.py",
        )
        self.assertNotIn("\r", read(R3_AVAILABILITY))

    def test_generator_picks_up_a_new_subject(self):
        gen = load_r3_generator()
        extra = ["life_skills/gradeR/term1/w01_my_body.json", "maths/grade1/term2/w01_x.json"]
        data = gen.availability(load_r3_generator().load_packs() + extra)
        self.assertEqual(data["life_skills"], ["gradeR/term1"])
        self.assertEqual(data["maths"], ["gradeR/term1", "grade1/term2"])
        self.assertIn('"life_skills"', gen.render(gen.load_packs() + extra))
        with self.assertRaises(ValueError):
            gen.availability(["not-a-pack.json"])

    def test_installed_versioned_and_logged(self):
        manifest = load_manifest()
        self.assertGreaterEqual(tuple(int(n) for n in manifest["version"].split(".")), (1, 39, 0))
        self.assertIn("_comment_version_1_37_3", manifest)
        pairs = {i["from"]: i["to"] for i in manifest["installs"]}
        self.assertEqual(
            pairs["templates/components/custom/landing/lms-r3-availability.ts"],
            "components/custom/landing/lms-r3-availability.ts",
        )
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.2")[0]
        self.assertIn("## 1.37.3", head)
        self.assertIn("gen_r3_availability.py", head)
        self.assertRegex(read(FOOTER_CHROME), r'LMS_LANDING_VERSION = "1\.(37\.12|3[89]\.\d+|[4-9]\d\.\d+)"')


class TestGradeFilters(unittest.TestCase):
    """1.36.1 (Ray, 2026-10-02, approving the tutor and host grade tabs):
    the tutors section's two rosters - the tutors and the session
    assistants - each wear the subjects section's grade tabs as a filter:
    All Grades (selected on first paint), Grades 7 to 9, Grades 10 to 12.
    1.36.5 (Ray, 2026-10-03): Grades R to 3 (Kavitha, the kids mode tutor)
    and Grades 4 to 6 join; a row draws only the tabs someone in it meets.
    A tutor shows under a phase when the grades they teach meet it, an
    assistant under the phase of their own grade, a persona without grades
    under All Grades only."""

    FILTER_FNS = [
        "inGradeFilter",
        "defaultGradeFilterOf",
        "gradeFilterTabs",
        "rowFilters",
        "assistantGrades",
    ]

    def setUp(self):
        self.tutors = lift_config_block("tutors")
        self.filters = self.tutors["gradeFilters"]
        self.phases = lift_subjects()["phases"]

    def run_filters(self, script):
        return run_client_functions(self.FILTER_FNS, script, path=TUTORS_CLIENT)

    def members(self, personas, grades_of):
        """{filter name: [persona names]} as the client's inGradeFilter has it."""
        rows = [[p["name"], grades_of(p)] for p in personas]
        return self.run_filters(
            "const filters = %s; const rows = %s;\n"
            "console.log(JSON.stringify(Object.fromEntries(filters.map((f) => ["
            "f.name, rows.filter(([, g]) => inGradeFilter(g ?? undefined, f)).map(([n]) => n)]))));"
            % (json.dumps(self.filters), json.dumps(rows))
        )

    def test_the_tab_set_is_all_grades_then_every_phase(self):
        # 1.36.5 (Ray, 2026-10-03): Grades R to 3 and 4 to 6 joined.
        tabs = self.run_filters(
            "console.log(JSON.stringify(gradeFilterTabs(%s, %s)));"
            % (json.dumps(self.filters), json.dumps(self.phases))
        )
        self.assertEqual(
            [t["grades"] for t in tabs],
            ["All Grades", "Grades R to 3", "Grades 4 to 6", "Grades 7 to 9", "Grades 10 to 12"],
        )
        self.assertEqual(
            [t["name"] for t in tabs],
            ["All Grades", "Foundation Phase", "Intermediate Phase", "Senior Phase", "FET Phase"],
        )
        for tab in tabs:
            self.assertNotIn("badge", tab)
        # A phase filter is named for its subjects phase and its range is
        # that phase's grades (Grade R as 0); All Grades has no range.
        by_name = {p["name"]: p for p in self.phases}
        self.assertEqual(self.filters[0], {"name": "All Grades", "grades": "All Grades"})
        for f in self.filters[1:]:
            with self.subTest(filter=f["name"]):
                phase = by_name[f["name"]]
                self.assertNotIn("grades", f)
                first, last = f["range"]
                self.assertEqual(phase["grades"], f"Grades {first or 'R'} to {last}")

    def test_a_row_draws_only_the_tabs_someone_in_it_falls_under(self):
        tutor_grades = [t.get("grades") for t in self.tutors["tutors"]]
        rows = self.run_filters(
            "const filters = %s;\n"
            "console.log(JSON.stringify([rowFilters(filters, %s).map((f) => f.name),"
            "rowFilters(filters, %s.map(assistantGrades)).map((f) => f.name)]));"
            % (
                json.dumps(self.filters),
                json.dumps(tutor_grades),
                json.dumps(self.tutors["assistants"]),
            )
        )
        # 1.36.6: Kavitha, the kids mode tutor, brings the R to 3 tab;
        # 1.36.11: the Grade 4 to 6 duos bring the 4 to 6 tab.
        self.assertEqual(
            rows[0],
            ["All Grades", "Foundation Phase", "Intermediate Phase", "Senior Phase", "FET Phase"],
        )
        self.assertEqual(
            rows[1],
            # Owner, 2026-10-03: in R-3 Kavitha is the tutor, not a host, so
            # the hosts row has no R-3 tab.
            ["All Grades", "Intermediate Phase", "Senior Phase", "FET Phase"],
        )

    def test_all_grades_is_selected_on_first_paint(self):
        self.assertEqual(self.tutors["defaultGradeFilter"], "All Grades")
        picked = self.run_filters(
            "const filters = %s;\n"
            "console.log(JSON.stringify([defaultGradeFilterOf(filters, %s)?.name,"
            "defaultGradeFilterOf(filters, 'nowhere')?.name]));"
            % (json.dumps(self.filters), json.dumps(self.tutors["defaultGradeFilter"]))
        )
        self.assertEqual(picked, ["All Grades", "All Grades"])
        client = code_of(TUTORS_CLIENT)
        self.assertRegex(
            client,
            r"useState<string \| undefined>\(\s*\(\) => defaultGradeFilterOf\(filters, defaultFilter\)\?\.name,?\s*\)",
        )
        self.assertEqual(client.count("defaultFilter={config.defaultGradeFilter}"), 2)

    def test_tutor_grades_are_the_rosters(self):
        with open(ROSTER, encoding="utf-8") as f:
            roster = json.load(f)
        # Every grade block (senior_phase, intermediate_phase and, since the
        # Grade 7 reuse, grade_7) adds its grades to its duos; the FET map
        # adds Grades 10 to 12. A tutor's grades are the union.
        expected = {}
        for duo in roster["subjects"].values():
            for slug in (duo["expert"], duo["simplifier"]):
                expected.setdefault(slug, set()).update(roster["fet_grades"])
        for key in ("senior_phase", "intermediate_phase", "grade_7"):
            for entry in roster[key]["subjects"].values():
                for d in entry.get("grade_duos", {"": entry}).values():
                    for slug in (d["expert"], d["simplifier"]):
                        expected.setdefault(slug, set()).update(roster[key]["grades"])
        for tutor in self.tutors["tutors"]:
            with self.subTest(tutor=tutor["name"]):
                if tutor["slug"].startswith("assistant_"):
                    # 1.36.6: the kids mode tutor is a host persona, cast by
                    # the assistants roster's foundation_phase.tutor.
                    with open(ASSISTANTS_ROSTER, encoding="utf-8") as f:
                        fp = json.load(f)["foundation_phase"]
                    self.assertEqual(tutor["slug"], fp["tutor"])
                    self.assertEqual(tutor["grades"], [0 if g == "R" else g for g in fp["grades"]])
                    continue
                self.assertEqual(tutor["grades"], sorted(expected[tutor["slug"]]))
        # Grade 7 reuses existing tutors (Ray, 2026-10-04): every roster
        # tutor is cast, and no tutor_019 to tutor_026 remains.
        cast = {t["slug"] for t in self.tutors["tutors"]}
        self.assertEqual(set(expected), cast - {"assistant_005"})
        self.assertFalse({f"tutor_{n:03d}" for n in range(19, 27)} & cast)

    def test_tutors_show_under_the_phases_their_grades_meet(self):
        members = self.members(self.tutors["tutors"], lambda t: t.get("grades"))
        # 1.36.6: Kavitha, the kids mode tutor, is the R to 3 tab alone.
        self.assertEqual(members["Foundation Phase"], ["Kavitha"])
        # 1.36.11: every tutor is cast. Grade 7 reuses the Grade 4 to 6 duos
        # (maths, NS, SS) and the Economics duo (EMS), so those show under
        # Senior Phase too.
        g = lambda t: t.get("grades") or []
        # 1.36.13: the maths duo is Grades 4 to 6 only; Grade 7 maths is the
        # Maths Literacy duo's.
        inter = [t["name"] for t in self.tutors["tutors"] if g(t) == [4, 5, 6, 7]]
        self.assertEqual(len(inter), 4)
        # Grade 8-9 Technology (2026-10-04) is the maths duo's too.
        self.assertFalse([t for t in self.tutors["tutors"] if g(t) == [4, 5, 6]])
        self.assertEqual(
            len([t for t in self.tutors["tutors"] if g(t) == [4, 5, 6, 8, 9]]), 2)
        self.assertEqual(
            len([t for t in self.tutors["tutors"] if g(t) == [7, 10, 11, 12]]), 2)
        self.assertFalse([t for t in self.tutors["tutors"] if g(t) == [7]])
        primary = [t["name"] for t in self.tutors["tutors"] if g(t) in ([4, 5, 6, 8, 9], [4, 5, 6, 7])]
        self.assertEqual(members["Intermediate Phase"], primary)
        self.assertEqual(members["All Grades"], [t["name"] for t in self.tutors["tutors"]])
        everyone = [
            t["name"] for t in self.tutors["tutors"]
            if t["name"] != "Kavitha" and t["name"] not in primary
        ]
        maths_lit = [
            t["name"] for t in self.tutors["tutors"] if t["subject"] == "Mathematical Literacy"
        ]
        self.assertEqual(maths_lit, ["Priya Pillay", "Joe September"])
        self.assertEqual(members["FET Phase"], everyone)
        # 1.36.13: the Maths Literacy duo teaches Grade 7 maths, so it shows
        # under Senior Phase; the Grade 4 to 6 maths duo is back there for
        # Grade 8-9 Technology (2026-10-04).
        self.assertEqual(
            members["Senior Phase"], [t["name"] for t in self.tutors["tutors"]
                                      if set(g(t)) & {7, 8, 9}]
        )
        self.assertEqual(len(members["Senior Phase"]), 18)

    def test_hosts_show_under_the_phase_of_their_grade(self):
        assistants = self.tutors["assistants"]
        for a in assistants:
            with self.subTest(assistant=a["name"]):
                self.assertEqual(a["role"], f"Grade {a['grade']} session assistant")
                # `grade`, never `grades`: the card draws no grade badge on
                # an assistant.
                self.assertNotIn("grades", a)
        grades = lambda a: ([a["grade"]] if "grade" in a else []) + a.get("recordedGrades", []) or None
        members = self.members(assistants, grades)
        self.assertEqual(
            members,
            {
                "All Grades": [
                    "Naledi", "Chloe", "Asanda", "Yusra", "Lerato", "Kavitha", "Thandi", "Bianca", "Mandy",
                ],
                "Foundation Phase": [],
                "Intermediate Phase": ["Naledi", "Chloe", "Asanda"],
                "Senior Phase": ["Yusra", "Lerato", "Kavitha"],
                "FET Phase": ["Thandi", "Bianca", "Mandy"],
            },
        )
        kavitha = next(a for a in assistants if a["name"] == "Kavitha")
        self.assertEqual(kavitha["slug"], "assistant_005")
        # Owner, 2026-10-03: in R-3 Kavitha is the tutor, not a host.
        self.assertNotIn("recordedGrades", kavitha)
        with open(ASSISTANTS_ROSTER, encoding="utf-8") as f:
            roster = json.load(f)
        self.assertEqual(roster["foundation_phase"]["tutor"], "assistant_005")
        for a in assistants:
            with self.subTest(host=a["name"]):
                self.assertEqual(roster["by_grade"][str(a["grade"])], a["slug"])

    def test_a_persona_without_grades_shows_under_all_grades_only(self):
        members = self.members(
            [{"name": "Ray Thompson"}, {"name": "No one"}], lambda p: None
        )
        self.assertEqual(
            members,
            {
                "All Grades": ["Ray Thompson", "No one"],
                "Foundation Phase": [],
                "Intermediate Phase": [],
                "Senior Phase": [],
                "FET Phase": [],
            },
        )

    def test_both_rows_wear_the_shared_tabs_as_filters(self):
        client = code_of(TUTORS_CLIENT)
        self.assertRegex(read(TUTORS_CLIENT), r'(?m)^"use client";')
        self.assertIn(
            'import { LmsGradeTabs, gradeTabIds } from "@/components/custom/landing/lms-grade-tabs";',
            client,
        )
        self.assertEqual(client.count("<LmsGradeTabs"), 1)
        self.assertEqual(client.count("<GradeFiltered"), 2)
        self.assertIn("prefix={`${prefix}-tutors`}", client)
        self.assertIn("prefix={`${prefix}-assistants`}", client)
        self.assertIn("label={config.gradeFiltersLabel}", client)
        self.assertIn("label={config.assistantsGradeFiltersLabel}", client)
        self.assertRegex(
            client,
            r'<div role="tabpanel" id=\{ids\.panel\} aria-labelledby=\{ids\.tab\}',
        )
        self.assertIn("inGradeFilter(tutor.grades, filter)", client)
        self.assertIn("inGradeFilter(assistantGrades(assistant), filter)", client)
        self.assertIn("filters={rowFilters(filters, config.assistants.map(assistantGrades))}", client)
        # The roster under a tab is remounted per filter.
        self.assertIn("<React.Fragment key={selected.name}>", client)
        for word in ("onMouseEnter", "onMouseOver", "onPointerEnter", "hover:", "useSearchParams", "localStorage"):
            with self.subTest(word=word):
                self.assertNotIn(word, client)
        # No icon library came with the tabs.
        for lib in ("lucide-react", "@mui/", "material"):
            with self.subTest(lib=lib):
                self.assertNotIn(lib, client)
                self.assertNotIn(lib, code_of(GRADE_TABS))
        self.assertTrue(self.tutors["gradeFiltersLabel"])
        self.assertTrue(self.tutors["assistantsGradeFiltersLabel"])
        # The entry is still the server-readable half.
        self.assertNotIn("use client", code_of(TUTORS_SECTION))


class TestHeroHeadline(unittest.TestCase):
    """1.31.1 (Ray, 2026-09-11, 20:39:47Z: `hero drop "with suparcharge"`):
    the hero headline is the rotating word alone. The copy's headlineSuffix
    is empty, no headline string ends with "with", and nothing in the
    headline names the brand or asks base for a wordmark; the wordmark
    SLOT above the headline (`brand: "stem"`, 1.24.0) is a different
    element and stays."""

    WORD_RE = re.compile(r'\{\s*text:\s*"([^"]*)",\s*verb:\s*"([^"]*)"\s*\}')

    def headline(self):
        code = code_of(HERO_COPY)
        block = code.split("headlineWords: [", 1)[1].split("],", 1)[0]
        words = self.WORD_RE.findall(block)
        suffix = re.search(r'headlineSuffix:\s*"([^"]*)",', code)
        self.assertIsNotNone(suffix, "no headlineSuffix declared")
        return words, suffix.group(1)

    def test_the_suffix_is_empty_and_no_headline_string_ends_with_with(self):
        words, suffix = self.headline()
        self.assertEqual(suffix, "")
        self.assertEqual(len(words), 3, words)
        strings = [suffix] + [part for word in words for part in word]
        for text in strings:
            with self.subTest(text=text):
                self.assertNotRegex(text, r"(?i)\bwith\s*$")
        # The three words themselves are unchanged.
        self.assertEqual(
            [text for text, _ in words],
            ["Learn faster", "Pass with confidence", "Find your tutor"],
        )
        self.assertEqual([verb for _, verb in words], ["", "", ""])

    def test_the_headline_names_no_brand_and_requests_no_wordmark(self):
        words, suffix = self.headline()
        code = code_of(HERO_COPY)
        for text in [suffix] + [part for word in words for part in word]:
            with self.subTest(text=text):
                self.assertNotRegex(text, r"(?i)supacharge")
                self.assertNotIn(".school", text)
        self.assertNotRegex(code, r"(?i)with supacharge")
        # No wordmark is asked for in the headline: the one `brand` key in
        # the copy is the slot's, and it is still "stem" (TestBrandString).
        self.assertEqual(len(re.findall(r"^\s*brand:", code, re.M)), 1)
        self.assertIn('brand: "stem",', code)
        self.assertNotIn("data-brand-wordmark", code)

    def test_manifest_and_changelog_quote_the_ruling(self):
        ruling = 'hero drop "with suparcharge"'
        manifest = load_manifest()
        self.assertIn(ruling, manifest["_comment"]["about"])
        entry = [e for e in manifest["installs"] if e["from"].endswith("/lms-hero-copy.ts")][0]
        self.assertIn("Since 1.31.1", entry["_comment"])
        self.assertIn(ruling, entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.31.0")[0].split())
        self.assertIn("## 1.31.1", head)
        self.assertIn(ruling, head)
        self.assertIn("20:39:47Z", head)
        self.assertIn('`headlineSuffix: ""`', head)


class TestFooterDownloads(unittest.TestCase):
    """1.31.0 (Ray, 2026-09-11: "also site name the .school get primary
    color in nextjs"; "footer has  download links let them be platform
    icons buttons"; "this nextjs has install, it does show on mobile
    though i havent seen it in desktop i think it installs as pwa but i
    think it should check the platform and offer app of that platform"):
    the footer's downloads are FooterChromeConfig.downloads entries base
    draws as icon buttons and its InstallOffer reads, one per shown app,
    each keyed by base's DownloadPlatform with a real BRAND_MARKS key; and
    the text links are gone from the section. 1.31.0 also drew the name's
    suffix after the footer's traced wordmark on base's `tld` hook; 1.31.1
    took it out again (Ray, 2026-09-11, 20:33:16Z: "i dont think i told
    you to add .school to footer" - the 07:34:03Z ruling covered the site
    name in the header only), so the footer wordmark stands alone and the
    `tld` rule in lms-theme.css reaches the header's suffix only."""

    # base_sdk 1.41.0's DownloadPlatform and 1.26.0's BrandMarkId,
    # restated: the unions lms-landing-config.ts declares locally must be
    # these members and no other.
    PLATFORMS = {"ios", "android", "huawei", "macos", "windows", "linux", "web"}
    MARKS = {"googlePlay", "appGallery", "appStore", "windows", "chromeWebStore"}
    EXPECTED = {
        "android": ("android", "googlePlay"),
        "huawei": ("huawei", "appGallery"),
        "desktop": ("windows", "windows"),
        "ios": ("ios", "appStore"),
    }
    TLD_RULE = '.sc-landing [data-brand-wordmark="tld"]'

    @staticmethod
    def union(name):
        code = code_of(CONFIG)
        match = re.search(
            r"^export type " + name + r" =\n((?:\s*\|\s*\"[a-zA-Z]+\"\n?)+);",
            code,
            re.M,
        )
        assert match, name
        return set(re.findall(r'"([a-zA-Z]+)"', match.group(1)))

    def test_every_app_names_a_download_platform_and_a_real_mark(self):
        apps = lift_apps()
        self.assertEqual({app["id"] for app in apps}, set(self.EXPECTED))
        for app in apps:
            with self.subTest(app=app["id"]):
                platform, mark = self.EXPECTED[app["id"]]
                self.assertEqual(app["downloadPlatform"], platform)
                self.assertEqual(app["mark"], mark)
                self.assertIn(app["downloadPlatform"], self.PLATFORMS)
                self.assertIn(app["mark"], self.MARKS)
                # The display name is untouched beside the new key.
                self.assertIsInstance(app["platform"], str)
                self.assertNotEqual(app["platform"], app["downloadPlatform"])
        # The local unions are base's, member for member.
        self.assertEqual(self.union("DownloadPlatform"), self.PLATFORMS)
        self.assertEqual(self.union("DownloadMark"), self.MARKS)
        code = code_of(CONFIG)
        self.assertIn("downloadPlatform: DownloadPlatform;", code)
        self.assertIn("mark: DownloadMark;", code)
        # Shown: android, huawei, desktop - ios stays demoted, so no button.
        shown = lift_apps(shown=True)
        self.assertEqual(
            [(a["downloadPlatform"], a["mark"]) for a in shown],
            [("android", "googlePlay"), ("huawei", "appGallery"), ("windows", "windows")],
        )

    def test_footer_chrome_maps_the_shown_list_into_the_downloads_field(self):
        code = code_of(FOOTER_CHROME)
        # 1.39.0: the section hands in the release-checked apps.
        self.assertNotRegex(code, r"\bLMS_APPS\b")
        self.assertIn("export function lmsFooterDownloads(", code)
        body = code.split("return apps.map((app) => ({")[1].split("}));")[0]
        for field in (
            "id: app.id",
            "platform: app.downloadPlatform",
            "label: app.label",
            "href: app.href",
            "external: app.external",
            "title: app.description",
            "mark: app.mark",
        ):
            with self.subTest(field=field):
                self.assertIn(field, body)
        # No hand-written entry: the store URL, the route and the words all
        # come through the shown list.
        self.assertNotIn("/download/", code)
        self.assertNotRegex(code, r"[\"']ios[\"']")
        chrome = code.split("export const LMS_FOOTER_CHROME: FooterChromeConfig = {")[1]
        self.assertIn("downloads: [],", chrome)
        self.assertIn(
            "downloads: lmsFooterDownloads(apps),", code_of(FOOTER_SECTION)
        )

    def test_footer_section_prints_no_text_download_link(self):
        code = code_of(FOOTER_SECTION)
        self.assertNotIn("LMS_SHOWN_APPS", code)
        self.assertNotRegex(code, r"\bLMS_APPS\b")
        self.assertNotIn("app.label", code)
        self.assertNotIn("app.href", code)
        self.assertNotIn("{LMS_", code.split("<nav")[1].split("</nav>")[0])
        # Sign in and Create an account stay; the row still ends the page
        # with the chrome config that carries the downloads.
        self.assertIn("Sign in", code)
        self.assertIn("Create an account", code)
        self.assertIn("<FooterChromeRow", code)
        # Since 1.31.2 the config is spread, with base's Legal group beside it.
        self.assertIn("config={{ ...LMS_FOOTER_CHROME,", code)
        # Nothing here draws a button or an offer of its own: base does. The
        # one mention of downloads is the release-checked list it hands in.
        self.assertNotIn("InstallOffer", code)
        self.assertEqual(code.count("downloads"), 1)
        self.assertIn("downloads: lmsFooterDownloads(apps),", code)

    def test_footer_wordmark_stands_alone_with_no_tld_or_suffix_node(self):
        """1.31.1: the footer renders the traced SVG wordmark and nothing
        after it - no suffix span, no `tld` hook, no derivation of a suffix
        from the site name - the markup 1.30.0 had."""
        code = code_of(FOOTER_SECTION)
        self.assertNotIn("data-brand-wordmark", code)
        self.assertNotIn("suffix", code)
        self.assertNotIn("tld", code.lower())
        self.assertNotIn("brandStemOf", code)
        self.assertNotIn("PLATFORM_NAME", code)
        self.assertNotIn("TLD_FONT_SIZE", code)
        self.assertNotIn("TLD_BASELINE_LIFT", code)
        # Never the suffix written by hand either.
        self.assertNotIn(".school", code)
        self.assertNotIn('"school"', code)
        # The wordmark is drawn once, self-closed, and the next element
        # after it is the motto - nothing sits between the two.
        marks = re.findall(r"<LmsWordmark\b[^>]*/>", code)
        self.assertEqual(len(marks), 1, marks)
        self.assertIn("height={WORDMARK_HEIGHT}", marks[0])
        self.assertIn("const WORDMARK_HEIGHT = 34;", code)
        after = code.split(marks[0], 1)[1]
        self.assertRegex(
            after,
            r"^\s*<p className=\"text-xl font-semibold text-\[var\(--sc-primary\)\]\">",
            "something renders between the wordmark and the motto",
        )
        # The hook appears in none of this SDK's markup: the header's
        # suffix span is base's own.
        for folder in (CUSTOM, LANDING):
            for name in sorted(os.listdir(folder)):
                path = os.path.join(folder, name)
                if not os.path.isfile(path) or not name.endswith((".ts", ".tsx")):
                    continue
                with self.subTest(file=name):
                    self.assertNotIn("data-brand-wordmark", code_of(path))

    def test_1_31_1_manifest_and_changelog_quote_the_footer_ruling(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 31, 1)
        )
        notes = manifest["_comment"]
        ruling = "i dont think i told you to add .school to footer"
        self.assertIn("1.31.1", notes["about"])
        self.assertIn(ruling, notes["about"])
        entry = [
            e for e in manifest["installs"] if e["from"].endswith("/lms-footer-section.tsx")
        ][0]
        self.assertIn("Since 1.31.1", entry["_comment"])
        self.assertIn(ruling, entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.31.0")[0].split())
        self.assertIn("## 1.31.1", head)
        self.assertIn(ruling, head)
        self.assertIn("20:33:16Z", head)
        # The ruling that DID land, named as the header's only.
        self.assertIn("07:34:03Z", head)
        self.assertIn("header", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.1", head)
        self.assertIn("No base_sdk floor moves", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )
        for word in ("APK", "demo", "sample", "example", "lorem", "CAIE"):
            with self.subTest(word=word):
                self.assertNotRegex(head, r"(?i)\b" + word + r"\b")

    def test_the_tld_rule_is_the_primary_colour_and_nothing_else(self):
        css = read(THEME_CSS)
        rules = re.findall(re.escape(self.TLD_RULE) + r" \{([^}]*)\}", css)
        self.assertEqual(len(rules), 1, rules)
        rule = TestHeaderStemWordmark.declarations(rules[0])
        self.assertEqual(rule, {"color": "var(--sc-primary)"})
        block = css.split(self.TLD_RULE + " {")[1].split("}")[0]
        self.assertNotIn("!important", block)
        self.assertNotIn("#", block)
        for name in ("supacharge", "Supacharge", "school"):
            self.assertNotIn(name, block)
        # The hook is in the sheet exactly twice: the stem rule and this one.
        self.assertEqual(css.count("[data-brand-wordmark"), 2)
        self.assertEqual(css.count(self.TLD_RULE), 1)
        # Beside the header stem rule, after it.
        self.assertLess(
            css.index('.sc-landing header [data-brand-wordmark="stem"] {'),
            css.index(self.TLD_RULE + " {"),
        )
        self.assertLess(css.index(self.TLD_RULE + " {"), css.index(".sc-deck"))

    def test_manifest_changelog_and_footer_say_1_31_0_and_floor_base_at_1_41_0(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 31, 0)
        )
        notes = manifest["_comment"]
        self.assertIn("1.31.0", notes["about"])
        for ruling in (
            "also site name the .school get primary color in nextjs",
            "footer has  download links let them be platform icons buttons",
            "it should check the platform and offer app of that platform",
        ):
            with self.subTest(ruling=ruling[:30]):
                self.assertIn(ruling, notes["about"])
        for key in (
            "components/custom/footer-chrome.tsx",
            "components/custom/landing/footer-chrome-config.ts",
            "components/custom/header.tsx",
        ):
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                # 1.38.0 moved the footer row's floor on to 1.54.0 (the site
                # credit, TestSiteCredit); 1.41.0 stays in its history.
                self.assertRegex(notes[key], r"^installed by base_sdk >= 1\.(41|54)\.0 \(")
                self.assertIn("installed by base_sdk >= 1.41.0 (", notes[key])
                self.assertIn("Before that: installed by base_sdk >= 1.", notes[key])
        self.assertIn(
            "base_sdk floor for components/custom/footer-chrome.tsx, components/custom/landing/footer-chrome-config.ts and components/custom/header.tsx is 1.41.0 since 1.31.0",
            notes["about"],
        )
        for name in ("lms-footer-chrome.ts", "lms-footer-section.tsx", "lms-landing-config.ts"):
            with self.subTest(install=name):
                entry = [e for e in manifest["installs"] if e["from"].endswith("/" + name)][0]
                self.assertIn("Since 1.31.0", entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.30.0")[0].split())
        self.assertIn("## 1.31.0", head)
        for ruling in (
            "also site name the .school get primary color in nextjs",
            "footer has  download links let them be platform icons buttons",
            "this nextjs has install, it does show on mobile though i havent seen it in desktop i think it installs as pwa but i think it should check the platform and offer app of that platform",
        ):
            with self.subTest(ruling=ruling[:30]):
                # The changelog quotes the ruling verbatim, double space and
                # all; `head` is whitespace-collapsed, so compare it so.
                self.assertIn(ruling, changelog)
                self.assertIn(" ".join(ruling.split()), head)
        self.assertIn("base_sdk >= 1.41.0", head)
        self.assertIn("`.sc-landing [data-brand-wordmark=\"tld\"]`", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.0", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )
        # Never the file format, the demo words or the other curriculum name.
        for word in ("APK", "demo", "sample", "example", "lorem", "CAIE"):
            with self.subTest(word=word):
                self.assertNotRegex(head, r"(?i)\b" + word + r"\b")


FOOTER_LINK_RE = re.compile(r'\{\s*label:\s*"([^"]*)",\s*href:\s*"([^"]*)"\s*\}')


def lift_footer_links():
    """LMS_LANDING_CONFIG.footer.links as (label, href) pairs, in order,
    lifted from the literal in lms-landing-config.ts with comments
    stripped, so a route named in a note is never read as a link."""
    code = code_of(CONFIG)
    block = code.split("\n  footer: {", 1)[1].split("links: [", 1)[1].split("],", 1)[0]
    return FOOTER_LINK_RE.findall(block)


class TestCompanyLinks(unittest.TestCase):
    """1.31.1 (Ray, 2026-09-11, 20:44:16Z: "https://supacharge.school/about
    we have no way to get here and its so disconnected to the rest of the
    site"): the company pages corporate_sdk 1.1.0 installs, app/about and
    app/team, are linked from the school. The header carries About as its
    one fixed link; the footer nav carries About and Team after the section
    anchors. Those two routes and no other: nothing here invents a page."""

    RULING = (
        "https://supacharge.school/about we have no way to get here and its "
        "so disconnected to the rest of the site"
    )
    COMPANY_ROUTES = ("/about", "/team")

    def test_header_links_about_and_only_about(self):
        menu = lift_header_menu()
        links = menu["links"]
        self.assertEqual(links, [{"id": "about", "label": "About", "href": "/about"}])
        # A route, not a section: not in anchors, not in any group.
        self.assertNotIn("about", menu["anchors"])
        self.assertNotIn("/about", json.dumps(menu["groups"]))
        self.assertNotIn("/team", json.dumps(menu))

    def test_footer_links_end_with_about_then_team(self):
        links = lift_footer_links()
        self.assertEqual(links[-2:], [("About", "/about"), ("Team", "/team")])
        # Everything before them is a section of the landing, by its full
        # address: the footer also ends /about, /team and /legal, where a
        # bare "#sessions" goes nowhere.
        for label, href in links[:-2]:
            with self.subTest(label=label):
                self.assertTrue(href.startswith("/landing#"), href)
        # Each route linked once.
        hrefs = [href for _, href in links]
        self.assertEqual(len(hrefs), len(set(hrefs)))

    def test_no_route_beyond_the_two_corporate_pages_is_linked(self):
        """corporate_sdk 1.1.0 installs templates/app/about and
        templates/app/team; every non-anchor href in the header menu and the
        footer nav is one of those two."""
        routes = {href for _, href in lift_footer_links() if not href.startswith("/landing#")}
        menu = lift_header_menu()
        routes |= {link["href"] for link in menu["links"]}
        self.assertEqual(routes, set(self.COMPANY_ROUTES))
        # The footer section renders the config list as it did; no route is
        # written into the component itself.
        section = code_of(FOOTER_SECTION)
        self.assertIn("config.links.map((link) => (", section)
        for route in self.COMPANY_ROUTES:
            with self.subTest(route=route):
                self.assertNotIn(f'"{route}"', section)

    def test_manifest_and_changelog_quote_the_ruling(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        self.assertIn("20:44:16Z", notes["about"])
        self.assertIn(self.RULING, notes["about"])
        self.assertIn("corporate_sdk 1.1.0", notes["about"])
        for name in ("lms-header-menu.ts", "lms-landing-config.ts"):
            with self.subTest(install=name):
                entry = [
                    e for e in manifest["installs"] if e["from"].endswith("/" + name)
                ][0]
                self.assertIn("Since 1.31.1", entry["_comment"])
                self.assertIn(self.RULING, entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.31.0")[0].split())
        self.assertIn("## 1.31.1", head)
        self.assertIn("20:44:16Z", head)
        self.assertIn(self.RULING, head)
        self.assertIn("`About` -> `/about`", head)
        self.assertIn("`Team` -> `/team`", head)
        self.assertIn("corporate_sdk 1.1.0", head)
        self.assertIn("`TestCompanyLinks`", head)


class TestFooterLegalLinks(unittest.TestCase):
    """1.31.2 (Ray, 2026-09-11, 20:36:37Z: "still no legal pages in supa,
    even rokct they still #"): the footer's copyright row carries base_sdk's
    Legal link group. base's FooterChromeRow draws link groups only from
    `config.links`, and LMS_FOOTER_CHROME declared none, so no legal link
    ever rendered. The section - a server component - now awaits base's
    guest read and spreads the group over the chrome config. Nothing here
    authors a document, a title or a route: the words are the documents'
    and the pages are corporate_sdk's."""

    RULING = "still no legal pages in supa, even rokct they still #"
    ACTION_IMPORT = 'import { listPublicTerms } from "@/app/actions/base/legal";'
    LINKS_IMPORT = (
        'import { legalFooterLinks } from "@/components/custom/landing/legal-links";'
    )
    ROW = "config={{ ...LMS_FOOTER_CHROME, downloads: lmsFooterDownloads(apps), links: legalFooterLinks(terms) }}"

    def test_section_imports_the_read_and_the_rule_from_base(self):
        section = code_of(FOOTER_SECTION)
        self.assertIn(self.ACTION_IMPORT, section)
        self.assertIn(self.LINKS_IMPORT, section)
        # Base's paths, each once; nothing of this SDK restates them.
        self.assertEqual(section.count("listPublicTerms"), 2)
        self.assertEqual(section.count("legalFooterLinks"), 2)
        self.assertNotIn("legal-links", section.replace(self.LINKS_IMPORT, ""))

    def test_section_awaits_the_list_on_the_server(self):
        section = code_of(FOOTER_SECTION)
        self.assertIn("export async function LmsFooterSection(", section)
        self.assertIn(
            "const [terms, apps] = await Promise.all([listPublicTerms(), loadAvailableApps()]);",
            section,
        )
        # The await sits inside the component, after the config guard and
        # before the markup.
        body = section.split("export async function LmsFooterSection(", 1)[1]
        self.assertLess(body.index("if (!config) return null;"), body.index("await Promise.all([listPublicTerms()"))
        self.assertLess(body.index("await Promise.all([listPublicTerms()"), body.index("<footer"))
        # Still a server module: base reads meta in the server render (1.24.0).
        self.assertNotIn('"use client"', section)
        self.assertFalse(read(FOOTER_SECTION).lstrip().startswith('"use client"'))

    def test_row_spreads_the_chrome_config_and_passes_links(self):
        section = code_of(FOOTER_SECTION)
        self.assertIn(self.ROW, section)
        self.assertEqual(section.count("<FooterChromeRow"), 1)
        # The bare config is no longer passed; the spread is the one use.
        self.assertNotIn("config={LMS_FOOTER_CHROME}", section)
        # The chrome config itself declares no links: the group is the
        # read's, never a hard-coded list.
        chrome = code_of(FOOTER_CHROME)
        self.assertNotIn("links", chrome)
        self.assertNotIn("legal", chrome.lower())

    def test_section_names_no_legal_route_or_title(self):
        section = code_of(FOOTER_SECTION)
        body = section.replace(self.ACTION_IMPORT, "").replace(self.LINKS_IMPORT, "")
        for word in ('"/legal', "Terms and", "Privacy", "Policy", "Legal", "legal"):
            with self.subTest(word=word):
                self.assertNotIn(word, body.replace("legalFooterLinks", ""))
        # The nav is untouched: the config list, then the two auth links.
        self.assertIn("config.links.map((link) => (", section)
        self.assertIn("Sign in", section)
        self.assertIn("Create an account", section)

    def test_manifest_and_changelog_quote_the_ruling(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 31, 2)
        )
        notes = manifest["_comment"]
        self.assertIn("Since 1.31.2", notes["about"])
        self.assertIn("20:36:37Z", notes["about"])
        self.assertIn(self.RULING, notes["about"])
        for key in ("app/actions/base/legal.ts", "components/custom/landing/legal-links.ts"):
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                self.assertTrue(
                    notes[key].startswith("installed by base_sdk >= 1.37.0 ("), notes[key]
                )
                self.assertIn("1.31.2", notes[key])
        self.assertIn("base_sdk 1.45.0", notes["app/actions/base/legal.ts"])
        entry = [
            e for e in manifest["installs"] if e["from"].endswith("/lms-footer-section.tsx")
        ][0]
        self.assertIn("Since 1.31.2", entry["_comment"])
        self.assertIn(self.RULING, entry["_comment"])
        self.assertIn("listPublicTerms()", entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.31.1")[0].split())
        self.assertIn("## 1.31.2", head)
        self.assertIn("20:36:37Z", head)
        self.assertIn(self.RULING, head)
        self.assertIn("`listPublicTerms()`", head)
        self.assertIn("`legalFooterLinks`", head)
        self.assertIn("base_sdk 1.45.0", head)
        self.assertIn("no base_sdk floor moves", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.2", head)
        self.assertIn("`TestFooterLegalLinks`", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )
        for word in ("APK", "demo", "sample", "example", "lorem", "CAIE"):
            with self.subTest(word=word):
                self.assertNotRegex(head, r"(?i)\b" + word + r"\b")


class TestSiteFrameAndHeroLogo(unittest.TestCase):
    """1.31.3: two declarations base_sdk switches on. The hero copy says
    `logo: "none"` (base_sdk 1.46.0's HeroConfig.logo) so base draws no host
    logo tile beside the wordmark slot the traced wordmark already fills
    (Ray, 2026-09-11, 20:39:12Z: "login register page, no s, full supacharge
    without .school"), and the theme and footer sections say `frame: true`
    (base_sdk 1.47.0's PageSectionMeta.frame) so base's site frame draws them
    around corporate_sdk's composed pages (Ray, 2026-09-11, 20:44:16Z:
    "https://supacharge.school/about we have no way to get here and its so
    disconnected to the rest of the site"). Nothing here adds a link, a
    colour or a brand string."""

    RULING_LOGO = "login register page, no s, full supacharge without .school"
    RULING_FRAME = (
        "https://supacharge.school/about we have no way to get here and its so "
        "disconnected to the rest of the site"
    )
    FLOOR = "1.47.0"
    FLOORED = (
        "components/custom/landing/page-sections.ts",
        "components/custom/landing/hero-config.ts",
    )

    def meta_of(self, path):
        code = code_of(path)
        match = re.search(r"export const meta: PageSectionMeta = \{(.*?)\};", code, re.S)
        self.assertIsNotNone(match, path)
        return match.group(1)

    def test_theme_meta_marks_the_frame(self):
        meta = self.meta_of(THEME_SECTION)
        self.assertIn("frame: true", meta)
        self.assertEqual(meta.count("frame:"), 1)
        # Everything 1.24.0 declared is still there, in its order.
        self.assertLess(meta.index("order: -2"), meta.index("nav: []"))
        self.assertLess(meta.index("nav: []"), meta.index("rootClass: LMS_ROOT_CLASS"))
        self.assertLess(meta.index("rootClass: LMS_ROOT_CLASS"), meta.index("frame: true"))
        # Still a server module: base reads meta in the server render.
        self.assertNotIn('"use client"', code_of(THEME_SECTION))

    def test_footer_meta_marks_the_frame(self):
        meta = self.meta_of(FOOTER_SECTION)
        self.assertIn("frame: true", meta)
        self.assertEqual(meta.count("frame:"), 1)
        for field in ("order: 95", "nav: []", 'anchor: "site-footer"'):
            with self.subTest(field=field):
                self.assertIn(field, meta)
        self.assertNotIn('"use client"', code_of(FOOTER_SECTION))
        # Only the meta changes: the markup, the links and the copy are as
        # 1.31.2 left them.
        section = code_of(FOOTER_SECTION)
        self.assertIn("config.links.map((link) => (", section)
        self.assertIn("Sign in", section)
        self.assertIn("Create an account", section)
        self.assertEqual(section.count("<FooterChromeRow"), 1)

    def test_no_other_section_marks_the_frame(self):
        """The frame is the theme and the footer: no other registered section
        of this SDK declares the field."""
        manifest = load_manifest()
        registered = [
            re.search(r'import\("@/(components/custom/[^"]+)"\)', i["replacement"]).group(1)
            for i in manifest["integrations"]
            if i["target"] == "components/custom/landing/page-sections.ts"
        ]
        framed = []
        for module in registered:
            code = code_of(os.path.join(TEMPLATES, module + ".tsx"))
            if re.search(r"\bframe:\s*true\b", code):
                framed.append(module)
        self.assertEqual(
            sorted(framed),
            ["components/custom/lms-footer-section", "components/custom/lms-theme-section"],
        )

    def test_hero_copy_declares_no_logo_tile(self):
        code = code_of(HERO_COPY)
        self.assertIn('logo: "none",', code)
        self.assertEqual(len(re.findall(r"^\s*logo:", code, re.M)), 1)
        # Declared on the copy object itself, after the wordmark slot's brand.
        body = code.split("const LMS_HERO_COPY: HeroCopy = {", 1)[1].split("};", 1)[0]
        self.assertIn('logo: "none",', body)
        self.assertLess(body.index('brand: "stem",'), body.index('logo: "none",'))
        # The wordmark slot and the headline are as 1.31.1 left them.
        self.assertIn('brand: "stem",', code)
        self.assertIn('headlineSuffix: "",', code)
        self.assertNotIn('logo: "tile"', code)

    def test_manifest_floors_both_files_at_the_frame(self):
        manifest = load_manifest()
        self.assertGreaterEqual(
            tuple(int(n) for n in manifest["version"].split(".")), (1, 31, 3)
        )
        notes = manifest["_comment"]
        for key in self.FLOORED:
            with self.subTest(key=key):
                self.assertIn(key, manifest["requires"])
                self.assertTrue(
                    notes[key].startswith(f"installed by base_sdk >= {self.FLOOR} ("),
                    notes[key],
                )
                self.assertIn("1.31.3", notes[key])
                self.assertIn("Before that: installed by base_sdk >= ", notes[key])
        self.assertIn("PageSectionMeta.frame", notes[self.FLOORED[0]])
        self.assertIn(self.RULING_FRAME, notes[self.FLOORED[0]])
        self.assertIn("HeroConfig.logo", notes[self.FLOORED[1]])
        self.assertIn(self.RULING_LOGO, notes[self.FLOORED[1]])
        # The requires list itself is a flat list of paths, unchanged in shape.
        self.assertTrue(all(isinstance(r, str) for r in manifest["requires"]))

    def test_manifest_and_changelog_quote_both_rulings(self):
        manifest = load_manifest()
        notes = manifest["_comment"]
        self.assertIn("Since 1.31.3", notes["about"])
        for stamp, ruling in (
            ("20:39:12Z", self.RULING_LOGO),
            ("20:44:16Z", self.RULING_FRAME),
        ):
            with self.subTest(stamp=stamp):
                self.assertIn(stamp, notes["about"])
                self.assertIn(ruling, notes["about"])
        for name, ruling in (
            ("landing/lms-hero-copy.ts", self.RULING_LOGO),
            ("lms-theme-section.tsx", self.RULING_FRAME),
            ("lms-footer-section.tsx", self.RULING_FRAME),
        ):
            with self.subTest(install=name):
                entry = [
                    e for e in manifest["installs"] if e["from"].endswith("/" + name)
                ][0]
                self.assertIn("Since 1.31.3", entry["_comment"])
                self.assertIn(ruling, entry["_comment"])
        changelog = read(os.path.join(SDK_ROOT, "CHANGELOG.md"))
        head = " ".join(changelog.split("## 1.31.2")[0].split())
        self.assertIn("## 1.31.3", head)
        self.assertIn("20:39:12Z", head)
        self.assertIn(self.RULING_LOGO, head)
        self.assertIn("20:44:16Z", head)
        self.assertIn(self.RULING_FRAME, head)
        self.assertIn('`logo: "none"`', head)
        self.assertIn("`frame: true`", head)
        self.assertIn(f"base_sdk >= {self.FLOOR}", head)
        self.assertIn("`LMS_LANDING_VERSION` in `lms-footer-chrome.ts` goes to 1.31.3", head)
        self.assertIn("`TestSiteFrameAndHeroLogo`", head)
        self.assertIn(
            f'LMS_LANDING_VERSION = "{manifest["version"]}"', read(FOOTER_CHROME)
        )


class TestAboutFounderLayout(unittest.TestCase):
    """1.36.7: the about page's founder section wears the landing's design system."""

    def test_section_uses_landing_header_container_and_card(self):
        client = read(os.path.join(SDK_ROOT, "templates/components/custom/lms-founder-section.client.tsx"))
        self.assertIn('"container mx-auto px-4 xl:px-0 max-w-6xl"', client)
        self.assertIn('className="sc-eyebrow"', client)
        self.assertIn("text-[32px] md:text-[48px] font-extrabold", client)
        self.assertIn("sc-card", client)
        self.assertIn('from "@remixicon/react"', client)
        self.assertNotIn("lucide-react", client)
        self.assertIn("{founder.bio}", client)


class TestAboutIsThePlatform(unittest.TestCase):
    """1.36.8 (Ray, 2026-10-03: "about is not about the founder"): the
    about page is the platform, how it works and the company, with the
    founder as one section last - and every claim is the landing's."""

    def setUp(self):
        self.client = code_of(FOUNDER_CLIENT)

    def test_sections_in_order_founder_last(self):
        order = [
            self.client.index('data-about="platform"'),
            self.client.index('data-about="how"'),
            self.client.index('data-about="company"'),
            self.client.index('data-lms-founders=""'),
        ]
        self.assertEqual(order, sorted(order))
        self.assertIn('founder: { eyebrow: "Founder" }', self.client)

    def test_claims_are_read_off_the_landing_not_written(self):
        for ref in (
            "LMS_SITE_METADATA.description",
            "{subjects.blurb}",
            "subjects.phases.map",
            "{phase.badge}",
            "sessions.heading",
            "sessions.blurb",
            'fact("Doors open, doors close")',
            "partners?.boundary",
            "tutors?.blurb",
            "{LMS_COPYRIGHT_HOLDER}",
        ):
            self.assertIn(ref, self.client, ref)
        config = code_of(CONFIG)
        self.assertIn('title: "Doors open, doors close"', config)
        # Ray, 2026-10-09: the site does not say how lessons are made.
        site = config + code_of(os.path.join(CUSTOM, "landing", "lms-site-metadata.ts")) + self.client
        for word in ("whiteboard", "voice track", "not video"):
            self.assertNotIn(word, site.lower(), word)
        # No numbers, users or awards: no digit in the authored copy.
        copy = self.client[self.client.index("const ABOUT_COPY") : self.client.index("} as const;")]
        self.assertIsNone(re.search(r"\d", copy), copy)
        self.assertIn('teamHref: "/team"', copy)

    def test_remixicon_only(self):
        self.assertIn('from "@remixicon/react"', self.client)
        self.assertNotIn("lucide", self.client)


class TestGseMilestone(unittest.TestCase):
    """1.36.16 (Ray, 2026-10-08): the GSE selection on the landing and the
    About page - a selection, never an award or a partnership, and only the
    announcement's own facts."""

    COPY = os.path.join(CUSTOM, "landing", "lms-milestone.ts")
    SECTION = os.path.join(CUSTOM, "lms-milestone-section.tsx")
    URL = "https://www.linkedin.com/pulse/global-startup-ecosystem-announces-200-entrepreneurs-selected-ntim-iikme/"

    def test_copy_says_selection_only(self):
        copy = code_of(self.COPY)
        self.assertIn(self.URL, copy)
        for word in ("award", "partner", "endorse", "winner", "funding", "#178"):
            self.assertNotIn(word, copy.lower(), word)

    BAND = os.path.join(CUSTOM, "lms-milestone-band-section.tsx")

    def test_pill_registered_before_the_hero_linking_to_the_band(self):
        section = code_of(self.SECTION)
        self.assertNotIn('"use client"', section)
        self.assertIn("order: -0.5", section)
        self.assertNotIn("anchor: LMS_MILESTONE.anchor", section)
        self.assertIn('href={`#${m.anchor}`}', section)
        manifest = read(os.path.join(SDK_ROOT, "manifest.json"))
        self.assertIn('import(\\"@/components/custom/lms-milestone-section\\")', manifest)
        self.assertIn('"templates/components/custom/landing/lms-milestone.ts"', manifest)

    def test_band_sits_at_the_bottom_with_its_anchor(self):
        # 1.36.17 (Ray, 2026-10-09): the big block moves to the bottom,
        # after the testimonials (90) and before the footer (95).
        band = code_of(self.BAND)
        self.assertNotIn('"use client"', band)
        self.assertIn("order: 92", band)
        self.assertIn('target="_blank"', band)
        self.assertIn('rel="noopener noreferrer"', band)
        self.assertIn("md:grid-cols-", band)
        self.assertIn("anchor: LMS_MILESTONE_ANCHOR", band)
        manifest = read(os.path.join(SDK_ROOT, "manifest.json"))
        self.assertIn('import(\\"@/components/custom/lms-milestone-band-section\\")', manifest)
        self.assertIn('"templates/components/custom/lms-milestone-band-section.tsx"', manifest)

    def test_milestones_slide_left_once_there_are_two(self):
        # 1.36.18 (Ray, 2026-10-09): "that milestone section will auto
        # scroll to left when more milestones are added".
        copy = code_of(self.COPY)
        self.assertIn("export const LMS_MILESTONES: readonly Milestone[]", copy)
        band = code_of(self.BAND)
        self.assertIn("<LmsMilestoneCarousel", band)
        self.assertIn("LMS_MILESTONES.map(", band)
        slider = read(os.path.join(CUSTOM, "lms-milestone-carousel.client.tsx"))
        self.assertIn('"use client"', slider)
        self.assertIn("if (count < 2) return <>{slides}</>;", slider)
        self.assertIn("prefers-reduced-motion: reduce", slider)
        self.assertIn("translateX(-${index * 100}%)", slider)
        manifest = read(os.path.join(SDK_ROOT, "manifest.json"))
        self.assertIn('"templates/components/custom/lms-milestone-carousel.client.tsx"', manifest)

    def test_share_card_is_the_milestone_image(self):
        # 1.36.19 (Ray, 2026-10-09): the WhatsApp link preview highlights
        # the milestone - a ready-made 1200x630 PNG base serves as og:image.
        meta = read(os.path.join(CUSTOM, "landing", "lms-site-metadata.ts"))
        self.assertIn('ogImage: "/brand/social-milestone.png"', meta)
        png = os.path.join(SDK_ROOT, "templates", "public", "brand", "social-milestone.png")
        with open(png, "rb") as f:
            head = f.read(24)
        self.assertEqual(head[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(int.from_bytes(head[16:20], "big"), 1200)
        self.assertEqual(int.from_bytes(head[20:24], "big"), 630)
        self.assertLess(os.path.getsize(png), 300 * 1024)

    def test_banner_is_a_solid_rectangle_by_scheme(self):
        # 1.36.21 (Ray, 2026-10-09): white/black in dark mode, primary/white
        # in light mode, no border.
        section = code_of(self.SECTION)
        self.assertIn('className="sc-milestone-banner', section)
        self.assertNotIn("sc-chip", section)
        css = read(os.path.join(CUSTOM, "landing", "lms-theme.css"))
        rule = css[css.index(".sc-milestone-banner {"):]
        self.assertIn("border: 0;", rule[:400])
        self.assertIn("background: #ffffff;", rule[:400])
        self.assertIn("color: #111111;", rule[:400])
        self.assertIn("html.sc-landing:not(.dark) .sc-milestone-banner", css)
        light = css[css.index("html.light .sc-landing .sc-milestone-banner {"):]
        self.assertIn("background: var(--sc-primary);", light[:200])
        self.assertIn("color: #ffffff;", light[:200])

    def test_banner_loops_between_rectangle_and_bolt_circle(self):
        # 1.37.2 (Ray, 2026-10-16): "it needs to collapse to a pilll or a
        # circle with a lightning icon. this collapse and expand need to
        # keep animating but taking longer".
        section = code_of(self.SECTION)
        self.assertNotIn('"use client"', section)
        self.assertIn("RiFlashlightFill", section)
        self.assertIn('<RiFlashlightFill className="sc-milestone-icon" aria-hidden="true" />', section)
        # The words stay in the DOM in both states: the link's name.
        self.assertIn('className="sc-milestone-text"', section)
        self.assertIn("{m.pill.label}", section)
        self.assertIn("{m.pill.text}", section)
        css = read(THEME_CSS)
        banner = css[css.index(".sc-milestone-banner {"):]
        banner = banner[: banner.index("}")]
        self.assertIn("height: 2.25rem;", banner)
        self.assertIn("animation: sc-milestone-cycle-box 11.4s ease-in-out infinite;", banner)
        text = css[css.index(".sc-milestone-text {"):]
        text = text[: text.index("}")]
        self.assertIn("display: inline-grid;", text)
        self.assertIn("animation: sc-milestone-cycle-text 11.4s ease-in-out infinite;", text)
        # 6s open, 1.2s folding, 3s a circle, 1.2s opening: 11.4s.
        for name in ("sc-milestone-cycle-box", "sc-milestone-cycle-text"):
            frames = css[css.index("@keyframes %s {" % name):]
            frames = frames[: frames.index("\n}\n")]
            for stop in ("0%,\n  52.63% {", "63.16%,\n  89.47% {", "100% {"):
                self.assertIn(stop, frames, (name, stop))
        self.assertAlmostEqual(6 / 11.4 * 100, 52.63, places=2)
        self.assertAlmostEqual(7.2 / 11.4 * 100, 63.16, places=2)
        self.assertAlmostEqual(10.2 / 11.4 * 100, 89.47, places=2)
        box = css[css.index("@keyframes sc-milestone-cycle-box {"):]
        collapsed = box[box.index("63.16%"): box.index("100%")]
        # The circle: sides (2.25rem - 1rem icon) / 2, corners half the height.
        self.assertIn("padding-left: 0.625rem;", collapsed)
        self.assertIn("border-radius: 1.125rem;", collapsed)
        words = css[css.index("@keyframes sc-milestone-cycle-text {"):]
        folded = words[words.index("63.16%"): words.index("100%")]
        self.assertIn("grid-template-columns: minmax(0, 0fr);", folded)
        self.assertIn("opacity: 0;", folded)
        # Clipped, never removed from the accessibility tree.
        for rule in (".sc-milestone-text {", ".sc-milestone-words {"):
            body = css[css.index(rule):]
            body = body[: body.index("}")]
            self.assertNotIn("display: none", body)
            self.assertNotIn("visibility", body)

    def test_banner_holds_open_for_reduced_motion_hover_and_focus(self):
        css = read(THEME_CSS)
        reduced = re.search(
            r"@media \(prefers-reduced-motion: reduce\) \{\s*"
            r"\.sc-milestone-banner,\s*\.sc-milestone-text \{\s*animation: none;",
            css,
        )
        self.assertIsNotNone(reduced, "no reduced-motion rule holds the banner open")
        self.assertIn(".sc-milestone-banner:focus-visible .sc-milestone-text", css)
        self.assertIn(".sc-milestone-banner:hover .sc-milestone-text", css)

    def test_banner_sits_on_the_wordmark(self):
        # 1.37.2 (Ray, 2026-10-16): "too much space gaps. the milestone
        # rectable need to come close to the brandname". The hero's top
        # padding and the brand row's top margin are cut from outside.
        css = read(THEME_CSS)
        hero = css[css.index("The hero's spacing (1.37.2"):]
        self.assertIn(".sc-landing #hero {\n  padding-top: 0.75rem !important;", hero)
        self.assertIn(
            ".sc-landing #hero > div > div:first-child {\n  margin-top: 0 !important;", hero
        )
        self.assertIn(
            ".sc-landing #hero > div > div:first-child + div {\n  margin-bottom: 0 !important;", hero
        )
        section = code_of(self.SECTION)
        self.assertIn('className="sc-milestone-slot ', section)
        self.assertNotIn(" pt-4 ", section)

    def test_band_is_a_floating_nav_stop(self):
        # 1.37.2 (Ray, 2026-10-16): "the floating nav on the side has no
        # milestone section". Its DOM id stays the pill's target.
        band = code_of(self.BAND)
        self.assertIn("nav: [{ id: LMS_MILESTONE_ANCHOR, label: LMS_MILESTONE_NAV_LABEL }]", band)
        self.assertIn('export const LMS_MILESTONE_NAV_LABEL = "Milestone";', code_of(self.COPY))

    def test_no_session_fact_ticker(self):
        # 1.36.17 (Ray, 2026-10-09): the ticker under the band is out.
        for path in (self.SECTION, self.BAND):
            code = code_of(path)
            self.assertNotIn("LmsMarquee", code)
            self.assertNotIn("sessions?.facts", code)

    def test_about_strip_sits_before_the_founder(self):
        client = code_of(FOUNDER_CLIENT)
        self.assertLess(client.index('data-about="programmes"'), client.index('data-lms-founders=""'))
        self.assertIn("LMS_MILESTONE.about.badge", client)
        self.assertIn('rel="noopener noreferrer"', client)


class TestTeamCount(unittest.TestCase):
    """1.36.9 (Ray, 2026-10-03: "Team [45]", the number in a rectangle
    beside the /team title): the team section states on its wrapper how
    many cards it draws (data-team-count), corporate_sdk 1.3.0's title sums
    it into the badge. The stated number is computed from the same arrays
    the cards are mapped from - every tutor, every host/assistant, every
    founder - never written down."""

    TEAM_CLIENT = os.path.join(CUSTOM, "lms-team-section.client.tsx")

    def test_the_badge_count_is_the_number_of_rendered_cards(self):
        tutors = lift_config_block("tutors")
        founders = len(re.findall(r'^    id: "founder_', read(FOUNDERS), re.M))
        self.assertGreater(founders, 0)
        # Ray, 2026-10-09: the founder cards are off while
        # LMS_FOUNDER_CARDS_SHOWN is false; the badge counts what is drawn.
        if "export const LMS_FOUNDER_CARDS_SHOWN = false;" in read(FOUNDERS):
            founders = 0
        expected = len(tutors["tutors"]) + len(tutors["assistants"]) + founders
        code = code_of(self.TEAM_CLIENT)
        fn = re.search(r"^export function teamCardCount\(.*?^\}", code, re.S | re.M)
        self.assertIsNotNone(fn, "teamCardCount not found")
        script = (
            "const LMS_LANDING_CONFIG = { tutors: %s };\n"
            "const LMS_SHOWN_FOUNDERS = Array.from({ length: %d }, (_, i) => ({ id: String(i) }));\n"
            "%s\nconsole.log(JSON.stringify(teamCardCount()));\n"
            % (json.dumps(tutors), founders, fn.group(0).replace("export function", "function", 1))
        )
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "count.mts")
            with open(path, "w", encoding="utf-8") as f:
                f.write(script)
            run = subprocess.run([node, "--experimental-strip-types", "--no-warnings", path],
                                 capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), expected)
        # The cards are drawn from exactly those arrays, each in full under
        # All Grades: the tutors and assistants rosters, then the founders.
        tutors_client = code_of(TUTORS_CLIENT)
        self.assertIn("{config.tutors\n", tutors_client)
        self.assertIn("{config.assistants\n", tutors_client)
        self.assertEqual(tutors_client.count("<LmsTutorCard"), 2)
        self.assertEqual(code.count("<LmsTutorCard"), 1)
        self.assertIn("{founders.map((founder) => {", code)
        self.assertIn("data-team-count={teamCardCount(founders)}", code)


class TestKidsTabAndMotion(unittest.TestCase):
    """1.37.4 (Ray, 2026-10-16: "that tab I click to switch to that grade
    R-3 should be in kids mode colors", then "elements of the kids mode
    cards should be animating or reactive"): the kids mode phase's tab wears
    the kids palette in both tab rows, and the kids cards move - with all of
    it off under prefers-reduced-motion."""

    def test_the_kids_phase_tab_carries_the_kids_class(self):
        tabs = code_of(GRADE_TABS)
        self.assertIn(
            'className={tab.kidsMode ? "sc-phase-tab sc-phase-tab-kids" : "sc-phase-tab"}', tabs
        )
        self.assertIn("kidsMode?: KidsModeLabels;", read(CONFIG).split("export interface GradeTab")[1])
        # The tutors filter named for the kids phase copies its kidsMode.
        tabs = run_client_functions(
            ["gradeFilterTabs"],
            "console.log(JSON.stringify(gradeFilterTabs(%s, %s)));"
            % (json.dumps(lift_config_block("tutors")["gradeFilters"]), json.dumps(lift_subjects()["phases"])),
            path=TUTORS_CLIENT,
        )
        kids = [t["name"] for t in tabs if t.get("kidsMode")]
        self.assertEqual(kids, ["Foundation Phase"])

    def test_the_kids_tab_sheet_uses_the_kids_palette(self):
        css = read(THEME_CSS)
        tab = css.split(".sc-phase-tab-kids[data-kids-landed] > span {")[1].split("}")[0]
        self.assertIn("background: var(--sc-kids-bg);", tab)
        self.assertIn("color: var(--sc-kids-ink);", tab)
        selected = css.split('.sc-phase-tab-kids[data-kids-landed][aria-selected="true"] > span {')[1].split("}")[0]
        self.assertIn("background: var(--sc-kids-tile-1);", selected)
        self.assertIn("color: var(--sc-kids-ink);", selected)
        self.assertNotIn(".sc-phase-tab-kids:hover", css)

    def test_the_cards_move_and_reduced_motion_stills_them(self):
        css = read(THEME_CSS)
        for frames in ("sc-kids-pop", "sc-kids-bob", "sc-kids-hop", "sc-kids-breathe"):
            with self.subTest(frames=frames):
                self.assertIn("@keyframes %s {" % frames, css)
        # The pop must not hold its end state, or it would pin the hover lift.
        self.assertIn("sc-kids-pop 420ms cubic-bezier(0.34, 1.56, 0.64, 1) backwards;", css)
        reduced = css.split("@media (prefers-reduced-motion: reduce) {\n  .sc-kids-card,")[1].split("\n}\n")[0]
        self.assertIn("animation: none;", reduced)
        self.assertIn(".sc-kids-card .sc-kids-tile,", reduced)
        self.assertIn(".sc-kids-card .sc-kids-badge-upcoming {", reduced)
        self.assertIn('style={{ "--sc-kids-i": index } as React.CSSProperties}', code_of(SUBJECTS_CLIENT))


class TestKidsDay(unittest.TestCase):
    """1.37.5 (Ray, 2026-10-16: "below that subject card section if grade
    R-3 is selected a kind of your day, sorted section should show in kids
    mode but not talking to kids but parents")."""

    def setUp(self):
        self.kids = [p for p in lift_subjects()["phases"] if p.get("kidsMode")]

    def test_only_the_kids_phase_has_a_parents_day(self):
        self.assertEqual([p["name"] for p in self.kids], ["Foundation Phase"])
        day = self.kids[0]["kidsMode"]["day"]
        self.assertEqual(day["heading"], "Their day, sorted.")
        self.assertIn("parents", day["blurb"].lower())
        self.assertEqual(len(day["items"]), 6)
        for item in day["items"]:
            with self.subTest(item=item["name"]):
                # Written to the parent: about "your child", never "you" as the learner.
                self.assertTrue(item["name"] and item["text"])
                self.assertNotIn("soon", item["text"].lower())
        self.assertTrue(any("your child" in i["text"] for i in day["items"]))

    def test_the_panel_draws_it_under_the_kids_cards(self):
        code = code_of(SUBJECTS_CLIENT)
        self.assertIn(
            "{selected.kidsMode?.day ? <KidsDaySection day={selected.kidsMode.day} /> : null}", code
        )
        self.assertLess(code.index("<KidsSubjectCard"), code.index("<KidsDaySection day="))
        self.assertIn("export function KidsDaySection({ day }: { day: KidsDay })", code)
        self.assertIn("sc-kids-step sc-kids-tile-${tile}", code)

    def test_the_step_motion_is_off_under_reduced_motion(self):
        css = read(THEME_CSS)
        self.assertIn(".sc-kids-step {", css)
        gated = css.split("@media (prefers-reduced-motion: no-preference) {")[1].split("\n}\n")[0]
        self.assertIn(".sc-kids-card .sc-kids-step {", gated)
        self.assertNotIn("animation", css.split(".sc-kids-step {")[1].split("}")[0])


class TestKidsTabNoSoon(unittest.TestCase):
    """1.37.6 (Ray, 2026-10-16: "in landing tab for grade R-3 need to loose
    soon", "that tab is the only change", "cards will have soon")."""

    def test_the_kids_tab_draws_no_badge_and_nothing_else_moves(self):
        tabs = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-grade-tabs.tsx"))
        self.assertIn("<LmsPhaseGrades phase={tab.kidsMode ? { ...tab, badge: undefined } : tab} outlined />", tabs)
        config = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-landing-config.ts"))
        # The phase keeps its badge (features card, default-tab fallback) ...
        self.assertIn('badge: "soon",\n        kidsMode: {', config)
        # ... and the cards keep their pill.
        self.assertIn('soonLabel: "Coming soon"', config)

    def test_the_features_card_r3_rectangle_drops_soon_and_wears_kids_colours(self):
        # Ray, 2026-10-16: "also at Your day, sorted. grade r-3 rectangle
        # loses soon and gain kids mode colors".
        features = code_of(os.path.join(SDK_ROOT, "templates/components/custom/lms-features-section.tsx"))
        self.assertRegex(
            features,
            r'phase\.kidsMode \? \(\s*<span className="sc-feature-phase-kids">\s*'
            r'<LmsPhaseGrades phase=\{\{ \.\.\.phase, badge: undefined \}\} outlined />',
        )
        # The other badged phase keeps its pill.
        self.assertIn("<LmsPhaseGrades phase={phase} />", features)
        theme = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-theme.css"))
        rule = re.search(r"\.sc-feature-phase-kids\[data-kids-landed\] > span \{([^}]*)\}", theme)
        self.assertIsNotNone(rule)
        self.assertIn("background: var(--sc-kids-bg);", rule.group(1))
        self.assertIn("color: var(--sc-kids-ink);", rule.group(1))
        self.assertIn("border: 2px solid var(--sc-kids-tile-1);", rule.group(1))

    def test_the_partners_section_draws_one_button(self):
        # Ray, 2026-10-16: "i think one button is needed".
        section = code_of(os.path.join(SDK_ROOT, "templates/components/custom/lms-partners-section.tsx"))
        self.assertRegex(
            section,
            r"\{config\.join \? \(\s*<LmsSponsorCard join=\{config\.join\} />\s*\) : \(",
        )
        self.assertEqual(section.count("{config.cta.label}"), 1)
        # The sponsor card's button (white since 1.37.8) and the fallback CTA.
        self.assertEqual(section.count('className="sc-btn sc-btn-primary"'), 1)
        self.assertEqual(section.count('className="sc-btn sc-sponsor-btn"'), 1)
        config = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-landing-config.ts"))
        self.assertIn('button: { label: "Become a partner", href: "/partner/signup" }', config)

    def test_versioned_and_logged(self):
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        self.assertIn("_comment_version_1_37_6", manifest)
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.5")[0]
        self.assertIn("## 1.37.6", head)
        self.assertIn("need to loose soon", head)
        self.assertIn("gain kids mode colors", head)
        self.assertIn("i think one button is", head)


class TestKidsButterfly(unittest.TestCase):
    """1.37.7 (Ray, 2026-10-16: "on those tabs its possible to have a bird
    or a butterfly to come and rest on it then fly away?")."""

    def test_the_two_kids_rectangles_draw_it_and_nothing_else_does(self):
        landing = os.path.join(SDK_ROOT, "templates/components/custom")
        tabs = code_of(os.path.join(landing, "landing/lms-grade-tabs.tsx"))
        self.assertIn("{tab.kidsMode ? <LmsKidsButterfly /> : null}", tabs)
        features = code_of(os.path.join(landing, "lms-features-section.tsx"))
        self.assertRegex(
            features,
            r'<span className="sc-feature-phase-kids">\s*<LmsPhaseGrades[^>]*/>\s*(?:\{\s*\}\s*)?<LmsKidsButterfly later />',
        )
        bfly = code_of(os.path.join(landing, "landing/lms-kids-butterfly.tsx"))
        # An <i>, so the `> span` kids rectangle rules never reach it.
        self.assertIn("<i", bfly)
        self.assertIn('aria-hidden="true"', bfly)
        self.assertNotIn("<img", bfly)

    def test_it_visits_quietly_and_respects_reduced_motion(self):
        theme = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-theme.css"))
        rule = re.search(r"\.sc-kids-butterfly \{([^}]*)\}", theme).group(1)
        self.assertIn("pointer-events: none;", rule)
        self.assertIn("animation: sc-kids-butterfly-visit 14s ease-in-out infinite;", rule)
        for frames in ("visit", "beat-near", "beat-far", "breathe", "show-fly", "show-rest"):
            self.assertIn("@keyframes sc-kids-butterfly-" + frames, theme)

    def test_it_is_a_side_view_monarch(self):
        # Ray, 2026-10-17: "i should be seeing it from the sides like a
        # twitter bird", "dont butterfly have giant wings compared to body?"
        bfly = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-kids-butterfly.tsx"))
        self.assertIn('<g className="sc-kids-butterfly-fly">', bfly)
        self.assertIn('<g className="sc-kids-butterfly-rest">', bfly)
        self.assertIn('<g className="sc-kids-butterfly-legs"', bfly)
        theme = code_of(os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-theme.css"))
        self.assertIn("--sc-kids-wing-1: #ff9a2e;", theme)
        self.assertIn("--sc-kids-wing-far: #d9701a;", theme)
        self.assertRegex(
            theme,
            r"@media \(prefers-reduced-motion: reduce\) \{\s*\.sc-kids-butterfly \{ display: none; \}",
        )

    def test_versioned_and_logged(self):
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        self.assertGreaterEqual(tuple(int(n) for n in manifest["version"].split(".")), (1, 39, 0))
        self.assertIn("_comment_version_1_37_7", manifest)
        self.assertRegex(read(FOOTER_CHROME), r'LMS_LANDING_VERSION = "1\.(37\.12|3[89]\.\d+|[4-9]\d\.\d+)"')
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.6")[0]
        self.assertIn("## 1.37.7", head)
        self.assertIn("rest on it then fly", head)

class TestButterflyLandsKidsMode(unittest.TestCase):
    """1.37.11 (Ray, 2026-10-17: "those grader-3 tabs and rectangle they
    should be normal then when a butterfly lands on them they become kids
    mode and stay kids mode")."""

    BFLY = os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-kids-butterfly.tsx")
    THEME = os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-theme.css")

    def test_the_kids_palette_waits_for_the_landing(self):
        theme = code_of(self.THEME)
        # No kids colour reaches either rectangle without the mark.
        for rule in re.finditer(r"([^{}]+)\{([^}]*)\}", theme):
            selector, body = rule.group(1), rule.group(2)
            if "--sc-kids-bg" in body or "--sc-kids-tile-1" in body:
                for part in selector.split(","):
                    if "sc-phase-tab-kids" in part or "sc-feature-phase-kids" in part:
                        with self.subTest(selector=part.strip()):
                            self.assertIn("[data-kids-landed]", part)

    LANDING = os.path.join(SDK_ROOT, "templates/components/custom/landing/lms-kids-butterfly-landing.ts")

    def test_the_butterfly_marks_its_rectangle_on_landing_and_never_unmarks(self):
        bfly = code_of(self.BFLY)
        self.assertRegex(bfly.lstrip(), r'^"use client";')
        self.assertIn("ref.current", bfly)
        self.assertIn("butterfly?.parentElement", bfly)
        self.assertIn('rectangle.setAttribute("data-kids-landed", "")', bfly)
        self.assertNotIn("removeAttribute", bfly)
        # Reduced motion hides the butterfly, so the mark goes on at once.
        self.assertIn('matchMedia?.("(prefers-reduced-motion: reduce)")', bfly)

    def test_the_mark_follows_the_animation_in_view_not_a_timer(self):
        """1.39.0 (Ray, 2026-10-31: "there is a butterfly in landing that
        lands on a button and rectangle, those need to be normal until it
        lands on them"): 1.37.11's timer from mount marked every rectangle
        below the fold before anyone saw it. The mark now follows the visit
        animation on the browser's timeline while the rectangle is on
        screen."""
        bfly = code_of(self.BFLY)
        self.assertNotIn("setTimeout", bfly)
        self.assertNotIn("VISIT_MS", bfly)
        self.assertIn('const VISIT = "sc-kids-butterfly-visit";', bfly)
        self.assertIn(".getAnimations()", bfly)
        self.assertIn("getComputedTiming().progress", bfly)
        self.assertIn("new IntersectionObserver(", bfly)
        self.assertIn("requestAnimationFrame(tick)", bfly)
        self.assertIn("watch = watchLanding(watch, visible, visitProgress(butterfly));", bfly)
        self.assertIn("@keyframes sc-kids-butterfly-visit", code_of(self.THEME))
        self.assertIn("14% { transform: translate(0, 0) rotate(0deg); }", code_of(self.THEME))
        self.assertIn("50% { opacity: 1; transform: translate(0, 0) rotate(0deg); }", code_of(self.THEME))
        self.assertNotRegex(code_of(self.LANDING), r"^\s*import\s", "import-free so node runs it bare")
        installs = {e["from"] for e in load_manifest()["installs"]}
        self.assertIn("templates/components/custom/landing/lms-kids-butterfly-landing.ts", installs)

    def test_watch_landing_under_node(self):
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node is not installed")
        frames = {
            # [visible, progress] per frame, from LANDING_START.
            "seen_touchdown": [[True, 0.05], [True, 0.10], [True, 0.139], [True, 0.141]],
            "offscreen_touchdown": [[False, 0.05], [False, 0.141], [False, 0.3]],
            "scrolled_in_resting": [[False, 0.1], [True, 0.2], [True, 0.3], [True, 0.45]],
            "scrolled_in_resting_then_next_visit": [[True, 0.3], [True, 0.7], [True, 0.99], [True, 0.02], [True, 0.15]],
            "left_view_before_touchdown": [[True, 0.1], [False, 0.12], [True, 0.15]],
            "skipped_past_the_rest": [[True, 0.1], [True, 0.55]],
            "no_animation_yet": [[True, None], [True, None]],
            "stays_landed": [[True, 0.1], [True, 0.2], [False, 0.7], [True, 0.9], [False, None]],
        }
        driver = (
            'import { LANDING_START, LIFTOFF, TOUCHDOWN, watchLanding } from "./landing.ts";\n'
            "const frames = JSON.parse(process.argv[2]);\n"
            "const out = { TOUCHDOWN, LIFTOFF };\n"
            "for (const [name, list] of Object.entries(frames)) {\n"
            "  let w = LANDING_START; const trail = [];\n"
            "  for (const [v, p] of list) { w = watchLanding(w, v, p); trail.push(w.landed); }\n"
            "  out[name] = trail;\n"
            "}\n"
            "console.log(JSON.stringify(out));\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(self.LANDING, os.path.join(tmp, "landing.ts"))
            with open(os.path.join(tmp, "driver.ts"), "w", encoding="utf-8") as f:
                f.write(driver)
            run = subprocess.run(
                [node, "--experimental-strip-types", "--no-warnings", "driver.ts", json.dumps(frames)],
                capture_output=True, text=True, timeout=60, cwd=tmp,
            )
        self.assertEqual(run.returncode, 0, run.stderr)
        out = json.loads(run.stdout.strip().splitlines()[-1])
        self.assertEqual(out["TOUCHDOWN"], 0.14, "the visit's 14% keyframe")
        self.assertEqual(out["LIFTOFF"], 0.5, "the visit's 50% keyframe")
        self.assertEqual(out["seen_touchdown"], [False, False, False, True])
        self.assertEqual(out["offscreen_touchdown"], [False, False, False], "normal until seen")
        self.assertEqual(out["scrolled_in_resting"], [False, False, False, False], "a resting butterfly was not seen landing")
        self.assertEqual(out["scrolled_in_resting_then_next_visit"], [False, False, False, False, True])
        self.assertEqual(out["left_view_before_touchdown"], [False, False, False])
        self.assertEqual(out["skipped_past_the_rest"], [False, False])
        self.assertEqual(out["no_animation_yet"], [False, False])
        self.assertEqual(out["stays_landed"], [False, True, True, True, True])

    def test_nothing_beside_the_rectangle_moves(self):
        theme = code_of(self.THEME)
        before = re.search(r"\.sc-phase-tab-kids > span,\s*\.sc-feature-phase-kids > span \{([^}]*)\}", theme)
        self.assertIsNotNone(before)
        self.assertIn("margin: 1px;", before.group(1))
        after = re.search(
            r"\.sc-phase-tab-kids\[data-kids-landed\] > span,\s*\.sc-feature-phase-kids\[data-kids-landed\] > span \{([^}]*)\}",
            theme,
        )
        self.assertIsNotNone(after)
        self.assertIn("margin: 0;", after.group(1))

    def test_versioned_and_logged(self):
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        self.assertGreaterEqual(tuple(int(n) for n in manifest["version"].split(".")), (1, 39, 0))
        self.assertIn("_comment_version_1_37_11", manifest)
        self.assertRegex(read(FOOTER_CHROME), r'LMS_LANDING_VERSION = "1\.(37\.12|3[89]\.\d+|[4-9]\d\.\d+)"')
        head = read(os.path.join(SDK_ROOT, "CHANGELOG.md")).split("## 1.37.8")[0]
        self.assertIn("## 1.37.11", head)
        self.assertIn("when a butterfly lands on them", head)
        # 1.39.0: normal until the visitor sees it land.
        self.assertIn("those need to be normal until it lands on them", head.split("## 1.37.12")[0])

