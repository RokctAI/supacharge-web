# Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, version 3.
"""The front page until the doors open (lms-opening-soon.ts): what it leaves out, and that the full page waits unchanged."""

import json
import os
import re
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CUSTOM = os.path.join(HERE, "..", "templates", "components", "custom")
SOON = os.path.join(CUSTOM, "landing", "lms-opening-soon.ts")
PHRASES = os.path.join(HERE, "..", "templates", "app", "lib", "i18n", "sdk", "lms.json")
SAME_IN_BOTH = {"CAPS", "FAQ"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def soon():
    """What the file exports, as node reads it."""
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "soon.mts"), "w", encoding="utf-8") as f:
            f.write(re.sub(r"^import type .*$", "", read(SOON), flags=re.M) + "\nconsole.log(JSON.stringify("
                    "{OPENING_SOON, SOON_SECTIONS, SOON_LINKS, SOON_HEADLINE, SOON_METADATA, SOON_ANCHORS, SOON_CSS}));\n")
        done = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", f.name], capture_output=True, text=True, timeout=60)
    assert not done.returncode, done.stderr
    return json.loads(done.stdout)


def maths_first():
    """The full page as it opens, as node reads it."""
    landing = os.path.dirname(SOON)
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "first.mts"), "w", encoding="utf-8") as f:
            f.write(re.sub(r"^import type .*$", "", read(os.path.join(landing, "lms-maths-first.ts")), flags=re.M) + """
const phase = (name, badge) => ({ name, grades: name, text: "t", badge, pending: { grades: "Grade 7" }, subjects: [{ name: "Mathematics", tutors: ["a", "b"] }, { name: "Accounting", tutors: ["c", "d"] }] });
const full = {
  subjects: { phases: [{ ...phase("Foundation Phase"), kidsMode: {} }, phase("Intermediate Phase", "soon"), phase("Senior Phase"), phase("FET Phase")], defaultPhase: "Senior Phase" },
  tutors: { tutors: [{ name: "a", subject: "Mathematics", grades: [8, 12] }, { name: "z", subject: "Mathematics", grades: [4, 5] }, { name: "c", subject: "Accounting", grades: [12] }],
            assistants: [{ name: "e", grade: 9 }, { name: "f", grade: 10 }], gradeFilters: [{ name: "All Grades" }, { name: "FET Phase" }] },
  features: { items: [{ name: "Subjects", lines: ["Grades 7 to 12"] }, { name: "Library" }] },
  pricing: { heading: "h", blurb: "b" },
  faq: { items: [{ question: "Which subjects and grades?", answer: "all" }] },
};
console.log(JSON.stringify({ page: mathsFirst(full as never), words: MATHS_FIRST_WORDS, more: MATHS_FIRST_QUESTIONS }));
""")
        done = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", f.name], capture_output=True, text=True, timeout=60)
    assert not done.returncode, done.stderr
    return json.loads(done.stdout)


def words(value, key=""):
    """Every text a visitor reads."""
    if isinstance(value, dict):
        return [w for k, v in value.items() for w in words(v, k)]
    if isinstance(value, list):
        return [w for v in value for w in words(v, key)]
    return [value] if isinstance(value, str) and key not in ("href", "defaultPhase") else []


class OpeningSoon(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = soon()
        cls.text = " ".join(words(cls.page["SOON_SECTIONS"]) + words(cls.page["SOON_METADATA"]) + words(cls.page["SOON_LINKS"], "x"))

    def test_nothing_is_sold_named_or_promised_yet(self):
        for gone in ("tutors", "features", "pricing"):
            self.assertIsNone(self.page["SOON_SECTIONS"][gone], gone)
        for word in (r"\blive\b", r"\bR\d", "download", "recording", "sign up", "real tutors", "Trusted", "Grades? [R4-9]"):
            self.assertIsNone(re.search(word, self.text, re.I), word)
        self.assertEqual([p["grades"] for p in self.page["SOON_SECTIONS"]["subjects"]["phases"]], ["Grades 10 to 12"])
        self.assertIn("Both tutors are AI.", self.text)
        self.assertIn("No, they are AI.", self.text)

    def test_no_way_to_log_in_or_sign_up(self):
        self.assertNotRegex(json.dumps(self.page["SOON_LINKS"]), "login|register|signup")
        for link in ('header a[href="/login"]', 'a[href^="/register"]'):  # the bar's, and on the log-in page its own two
            self.assertIn(".sc-landing " + link, self.page["SOON_CSS"])
        self.assertIn("{OPENING_SOON && <style>{SOON_CSS}</style>}", read(os.path.join(CUSTOM, "site-shell.tsx")))
        for name, button in (("lms-footer-section.tsx", "loginUrl}"), ("lms-sessions-section.tsx", "signupUrl}\n")):
            part = read(os.path.join(CUSTOM, name))
            self.assertLess(part.index("{!OPENING_SOON && ("), part.index("href={" + button), name)
        self.assertNotIn("cta", self.page["SOON_SECTIONS"]["partners"])
        self.assertNotIn("join", self.page["SOON_SECTIONS"]["partners"])

    def test_nobody_signs_up_by_typing_the_address(self):
        """/register goes to the log-in page when its config says no (auth_sdk), and a sponsor's sign-up to the front page."""
        self.assertIn("enabled: !OPENING_SOON", read(os.path.join(CUSTOM, "supacharge-auth", "supacharge-register.ts")))
        with open(os.path.join(HERE, "..", "manifest.json"), encoding="utf-8") as f:
            entries = [i["replacement"] for i in json.load(f)["integrations"] if i["target"].endswith("/register-registry.ts")]
        self.assertEqual(len(entries), 1)
        self.assertIn("supacharge-auth/supacharge-register", entries[0])
        page = read(os.path.join(HERE, "..", "templates", "app", "partner", "signup", "page.tsx"))
        self.assertIn('if (OPENING_SOON) redirect("/landing");', page)

    def test_every_link_in_the_bar_and_the_foot_has_its_section(self):
        shown = {k for k, v in self.page["SOON_SECTIONS"].items() if v}
        self.assertLessEqual(set(self.page["SOON_ANCHORS"]), shown)
        self.assertLessEqual({l["href"].split("#")[1] for l in self.page["SOON_LINKS"] if "#" in l["href"]}, shown)

    def test_it_reads_in_afrikaans_too(self):
        af = read(PHRASES)
        known = {k for d in walk(json.loads(af)["af"]) for k in d}
        missing = [w for w in words(self.page["SOON_SECTIONS"]) + [l["label"] for l in self.page["SOON_LINKS"]] + [self.page["SOON_HEADLINE"]]
                   if w not in known | SAME_IN_BOTH]
        self.assertEqual(missing, [])


class MathsFirst(unittest.TestCase):
    """Ray, 2026-12-23: "Yes, Maths first"."""

    @classmethod
    def setUpClass(cls):
        out = maths_first()
        cls.page, cls.said = out["page"], words(out["words"]) + words(out["more"])

    def test_only_mathematics_in_grades_10_to_12_is_offered(self):
        phases = self.page["subjects"]["phases"]
        self.assertEqual(self.page["subjects"]["defaultPhase"], "FET Phase")
        self.assertEqual([p.get("badge") for p in phases], [None, "soon", "soon", None])
        self.assertTrue(all("pending" not in p for p in phases[2:3]))
        self.assertEqual(phases[0]["text"], "t")  # kids mode speaks for itself
        self.assertEqual(phases[3]["subjects"], [{"name": "Mathematics", "tutors": ["a", "b"]}, {"name": "Accounting", "badge": "soon"}])
        self.assertEqual([(t["name"], t["grades"]) for t in self.page["tutors"]["tutors"]], [("a", [12])])
        self.assertEqual([a["name"] for a in self.page["tutors"]["assistants"]], ["f"])
        self.assertEqual(self.page["features"]["items"][0]["lines"], ["Mathematics, Grades 10 to 12"])
        self.assertIn("on the way", self.page["faq"]["items"][0]["answer"])

    def test_new_subjects_join_at_no_extra_cost(self):
        """Ray, 2026-12-23: the price stays; no subject and no date is promised beside it."""
        blurb = self.page["pricing"]["blurb"]
        self.assertIn("no extra cost", blurb)
        self.assertFalse(re.search("Science|Account|Econom|Geograph|2027|January", blurb), blurb)

    def test_it_says_that_the_tutors_are_ai_and_that_a_parent_says_yes(self):
        text = " ".join(self.said)
        self.assertIn("No, they are AI.", text)
        self.assertIn("Say yes before their first lesson.", text)

    def test_the_page_uses_it_and_the_names_are_the_pages_own(self):
        config = read(os.path.join(os.path.dirname(SOON), "lms-landing-config.ts"))
        self.assertIn("} else {\n  Object.assign(LMS_LANDING_CONFIG, mathsFirst(LMS_LANDING_CONFIG));\n}", config)
        for name in ('name: "FET Phase"', 'question: "Which subjects and grades?"', 'subject: "Mathematics"'):
            self.assertIn(name, config)

    def test_opening_soon_says_the_same(self):
        text = " ".join(words(soon()["SOON_SECTIONS"]))
        self.assertIn("Mathematics opens first", text)
        self.assertIn("We start with Mathematics in Grades 10 to 12.", text)

    def test_it_reads_in_afrikaans_too(self):
        known = {k for d in walk(json.loads(read(PHRASES))["af"]) for k in d}
        self.assertEqual([w for w in self.said if w not in known and w not in ("Mathematics", "FET Phase")], [])


def walk(value):
    if isinstance(value, dict):
        yield value
        for v in value.values():
            yield from walk(v)


if __name__ == "__main__":
    unittest.main()
