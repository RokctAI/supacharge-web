"""/handson/all/lms/help: the owner's page about pupils who asked for help in a lesson's chat (agent queue item 1045)."""

import json
import os
import re
import unittest

SDK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))
AGENT = os.path.normpath(os.path.join(SDK, os.pardir, os.pardir))
PAGE = "templates/app/handson/all/lms/help/asked-for-help.tsx"


def read(path, root=SDK):
    with open(os.path.join(root, path), encoding="utf-8") as f:
        return f.read()


class AskedForHelpPage(unittest.TestCase):
    def test_the_owners_email_opens_this_page(self):
        self.assertTrue(os.path.exists(os.path.join(SDK, "templates/app/handson/all/lms/help/page.tsx")))
        self.assertIn('PAGE = "/handson/all/lms/help"', read("replay/pulsar/lib/lesson_help.py", AGENT))

    def test_it_asks_calls_that_the_server_has(self):
        server = read("replay/pulsar/cmds_ported.py", AGENT)
        for call in re.findall(r'"(api\.[\w.]+)"', read("templates/app/services/all/lms/help.ts")):
            self.assertIn("'%s'" % call, server)

    def test_what_a_pupil_wrote_is_shown_as_text_only(self):
        self.assertNotIn("dangerouslySetInnerHTML", read(PAGE))

    def test_every_word_has_its_afrikaans(self):
        phrases = json.loads(read("templates/app/lib/i18n/sdk/lms.json"))["af"]["__phrases"]
        for words in re.findall(r'\btx\(\s*"((?:[^"\\]|\\.)*)"', read(PAGE)):
            self.assertIn(words, phrases)

    def test_shimmers_never_a_spinner(self):
        self.assertIn("<Skeleton", read(PAGE))
        self.assertNotIn("animate-spin", read(PAGE))


if __name__ == "__main__":
    unittest.main()
