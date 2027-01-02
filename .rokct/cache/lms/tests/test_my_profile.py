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
"""The website's lessons pages ask only for calls that the server answers. It refuses every `frappe.client.*`: "My Profile"
used those, stayed empty for everybody, and said "saved" for something that wasn't."""

import glob
import json
import os
import re
import unittest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "templates", "app")
# Pages that nothing links to and the server has nothing behind yet (agent queue item 849).
WAITING = {"jobs.ts", "assignments.ts"}


def read(*path):
    with open(os.path.join(APP, *path), encoding="utf-8") as f:
        return f.read()


class TestMyProfile(unittest.TestCase):
    def test_no_page_leans_on_a_call_that_the_server_refuses(self):
        old = re.compile(r'"frappe\.client\.|\bthis\.(getList|getDoc)\(')
        found = {os.path.basename(p) for p in glob.glob(os.path.join(APP, "services", "all", "lms", "*.ts")) if old.search(read(p))}
        self.assertEqual(found, WAITING)

    def test_it_reads_and_saves_with_the_servers_own_calls(self):
        service = read("services", "all", "lms", "user.ts")
        self.assertIn('"api.user.get_user_profile"', service)
        self.assertIn('"api.user.update_user_profile", { profile_data: details }', service)

    def test_saved_is_said_only_when_the_server_answered(self):
        page = read("handson", "all", "lms", "me", "profile", "page.tsx")
        self.assertLess(page.index("if (!answer)"), page.index("lms.profile_saved"))
        words = json.loads(read("lib", "i18n", "sdk", "lms.json"))
        for key in re.findall(r't\("lms\.(\w+)"\)', page):
            for language in ("en", "af"):
                self.assertIn(key, words[language]["lms"])


if __name__ == "__main__":
    unittest.main()
