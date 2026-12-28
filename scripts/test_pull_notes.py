"""Signed: Kev + claude-opus-5-6, 2026-12-28, Confidence 0.85, Prior: Unknown (new file)

The source repos aren't in CI, so this checks what can be checked without them.
"""

import json
import unittest

import pull_notes as pn


class Notes(unittest.TestCase):
    def test_the_published_notes_are_the_listed_ranges(self):
        notes = json.loads(pn.OUT.read_text())
        self.assertEqual([(n["id"], n["first"], n["last"]) for n in notes], [(s[0], s[4], s[5]) for s in pn.SOURCES])

    def test_code_is_not_a_comment(self):
        self.assertIsNone(pn.MARK.match("let key = load()"))
        self.assertIsNotNone(pn.MARK.match(" * Context: why"))


if __name__ == "__main__":
    unittest.main()
