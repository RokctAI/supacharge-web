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
"""Cancelling on the website is easy to find and says what happens (Ray, 2026-12-23: "Yes, like Netflix"). The rules run under
node; the wiring is read here; the server's half is lms/pulsar/cmds_tests/test_cancelling.py."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, os.pardir, "templates", "app")


def read(*path):
    with open(os.path.join(APP, *path), encoding="utf-8") as f:
        return f.read()


class PlanPage(unittest.TestCase):
    def test_the_rules_under_node(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(os.path.join(APP, "services", "all", "lms", "plan-rules.ts"), tmp)
            shutil.copy(os.path.join(HERE, "plan-rules.test.mts"), tmp)
            run = subprocess.run([shutil.which("node"), "--experimental-strip-types", "--no-warnings", "--test", "plan-rules.test.mts"],
                                 cwd=tmp, capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_everybody_signed_in_finds_it_first(self):
        links = read("actions", "handson", "all", "lms", "user", "actions.ts")
        self.assertIn('runs_school ? [payments, plan] : [plan];', links)
        # The owner signs in as "Business Admin", not "user" (core app_roles_for): only staff and parents skip the question.
        self.assertIn('if (!INSTRUCTOR_NAV_ROLES.includes(role) && role !== "partner") {', links)
        self.assertNotIn('if (role === "user") return', links)
        self.assertIn('<Link href="/handson/all/lms/plan">', read("handson", "all", "lms", "children", "page.tsx"))  # a parent's home
        self.assertRegex(links, r"const links: LmsNavLink\[\] = \[\s+plan,")

    def test_it_uses_the_calls_of_the_app(self):
        service = read("services", "all", "lms", "plan.ts")
        for call in ("student_renewal_status", "partner_renewals", "student_cancel_subscription", "partner_cancel_subscription",
                     "student_resume_subscription", "partner_resume_subscription"):
            self.assertIn('"api.lms.%s"' % call, service)

    def test_it_says_the_money_rule_before_and_while_cancelling(self):
        page = read("handson", "all", "lms", "plan", "plans.tsx")
        self.assertIn("A month already paid isn't refunded", page)
        self.assertIn("The days already paid aren't refunded.", page)
        self.assertIn("the Library stays open for good", page)

    def test_money_goes_back_by_the_owners_hand_and_for_our_own_fault(self):
        page, links = read("handson", "all", "lms", "payments", "payments.tsx"), read("actions", "handson", "all", "lms", "user", "actions.ts")
        with open(os.path.join(HERE, os.pardir, os.pardir, "pulsar", "lib", "refunds.py"), encoding="utf-8") as f:
            server = f.read()
        for key in re.findall(r'^  (\w+): "', page, re.M):
            self.assertIn('"%s":' % key, server)
        self.assertIn("disabled={busy || !reason}", page)
        self.assertIn("links.push(payments, {", links)
        for page in ("plan/plans.tsx", "children/page.tsx", "children/linked-learners.tsx"):
            self.assertNotIn("giveBack", read("handson", "all", "lms", *page.split("/")))

    def test_every_word_has_its_afrikaans(self):
        book = json.loads(read("lib", "i18n", "sdk", "lms.json"))["af"]["__phrases"]
        links = read("actions", "handson", "all", "lms", "user", "actions.ts")
        said = re.findall(r'(?:label|description): "([^"]+)"', links)
        for page in (("plan", "plans.tsx"), ("payments", "payments.tsx"), ("_consent", "ask-parent.tsx"), ("_consent", "birth-date.tsx"),
                     ("_consent", "no-answer.tsx"), ("children", "linked-learners.tsx")):
            said += re.findall(r'\btx\(\s*"([^"]+)"', read("handson", "all", "lms", *page))
        self.assertGreater(len(said), 30)
        self.assertEqual([s for s in said if s not in book], [])


if __name__ == "__main__":
    unittest.main()
