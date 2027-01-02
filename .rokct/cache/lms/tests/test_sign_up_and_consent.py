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
"""Queue item 663: a pupil and a parent sign up on supacharge.school, and a
pupil under 18 opens lessons once a parent or guardian said yes. The rules run
under node; the wiring is read here; the server's half is
lms/pulsar/cmds_tests/test_signing_up_on_the_website.py."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SDK_ROOT = os.path.abspath(os.path.join(HERE, os.pardir))
APP = os.path.join(SDK_ROOT, "templates", "app")
LESSONS = os.path.join(APP, "handson", "all", "lms")
RULES = os.path.join(APP, "services", "all", "lms", "consent-rules.ts")
SERVICE = os.path.join(APP, "services", "all", "lms", "consent.ts")
ACTIONS = os.path.join(APP, "actions", "handson", "all", "lms", "consent", "actions.ts")
REGISTER = os.path.join(SDK_ROOT, "templates", "components", "custom", "supacharge-auth", "supacharge-register.ts")
PROVISION = os.path.join(APP, "(auth)", "supacharge-register-provision.ts")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class TestSignUpAndConsent(unittest.TestCase):
    def test_the_rules_under_node(self):
        node = shutil.which("node")
        self.assertIsNotNone(node, "node (22.6+) is needed to run the rules")
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(RULES, tmp)
            shutil.copy(os.path.join(HERE, "consent-rules.test.mts"), tmp)
            run = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "--test", "consent-rules.test.mts"],
                                 capture_output=True, text=True, timeout=120, cwd=tmp)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertRegex(run.stdout, re.compile(r"^# pass 7$", re.M))

    def test_the_site_uses_this_sign_up(self):
        manifest = json.loads(read(os.path.join(SDK_ROOT, "manifest.json")))
        lines = {i["target"]: i["replacement"] for i in manifest["integrations"]}
        self.assertIn("supacharge-auth/supacharge-register", lines["components/custom/auth/register-registry.ts"])
        self.assertIn("supacharge-register-provision", lines["app/(auth)/register-provision.ts"])
        self.assertIn("app/(auth)/supacharge-register-provision.ts", {i["to"] for i in manifest["installs"]})

    def test_a_pupil_gives_a_birth_date_and_a_parent_does_not(self):
        src = read(REGISTER)
        self.assertRegex(src, r'(?s)name: "birth_date".*?required: true.*?hiddenWhen: \{ field: "who", equals: "parent" \}')
        self.assertIn('href: "/legal"', src)
        provision = read(PROVISION)
        self.assertIn('"api.user.register_user"', provision)
        self.assertIn('"api.lms.partner_signup"', provision)

    def test_every_lessons_page_is_behind_the_yes(self):
        layout = read(os.path.join(LESSONS, "layout.tsx"))
        for state, screen in (("needs_parent", "<AskParent"), ("needs_birth_date", "<BirthDate"), ("unknown", "<NoAnswer")):
            self.assertRegex(layout, r'if \(state === "%s"\) return %s' % (state, screen))
        self.assertIn('redirect("/handson/all/lms/children")', read(os.path.join(LESSONS, "page.tsx")))

    def test_the_six_numbers_never_reach_the_pupils_browser(self):
        """The server tells nobody but the parent (queue item 619), and the website hands on nothing of its answer."""
        ask = read(SERVICE).split("static async ask(")[1].split("static accept(")[0]
        self.assertIn("Promise<boolean>", ask)
        self.assertIn("return sent !== null;", ask)
        action = read(ACTIONS).split("askParentAction")[1].split("saveBirthDateAction")[0]
        self.assertIn("return { success: true, data: { email: valid.data.email } };", action)
        self.assertNotIn("code", action)

    def test_a_parent_must_tick_the_box(self):
        self.assertIn("if (agreed !== true)", read(ACTIONS))
        self.assertIn("required checked={agreed}", read(os.path.join(APP, "partner", "accept", "accept-form.tsx")))

    def test_no_spinners(self):
        for folder in (os.path.join(LESSONS, "_consent"), os.path.join(APP, "partner", "accept"), os.path.join(LESSONS, "children")):
            for name in os.listdir(folder):
                self.assertNotRegex(read(os.path.join(folder, name)), r"animate-spin|Loader", name)


if __name__ == "__main__":
    unittest.main()
