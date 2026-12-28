"""Tests for sig_audit.py: every signature dialect in use, and a real git repo.

Signed: Kev + claude-opus-5-6, 2026-12-28
Format: MurphySig v0.4 (https://murphysig.dev/spec)
Prior: Unknown (new file)
Confidence: 0.8 - covers the dialects found in the September audit; a dialect
nobody has written yet is by definition not here.

Run: python3 -m unittest discover -s scripts -p 'test_sig_audit.py'
"""

import subprocess
import tempfile
import unittest
from pathlib import Path

import sig_audit as sa

BLOCK = """/**
 * Signed: Kev + claude-opus-4-6, 2026-03-02
 * Confidence: 0.6 - narrows the race
 * Reviews:
 *
 * 2026-06-01 (Kev + claude-fable-5): measured it. Confidence now 0.4.
 */
"""
INLINE = """// Signed: Kev + claude-opus-5.5, 2026-10-01, Confidence 0.7, Prior: Unknown
// Review: Kev + claude-opus-5-5, 2026-10-02 — folded. Confidence 0.8.
// Reviewed: claude-sonnet-5, 2026-10-03 — wrong constant.
"""


class Parse(unittest.TestCase):
    def test_block_dialect(self):
        sig = sa.parse(BLOCK, "a.kt")
        self.assertEqual((sig.signer, sig.confidence), ("claude-opus-4-6", 0.6))
        self.assertEqual(sig.reviews, [("claude-fable-5", 0.4)])

    def test_inline_dialect_and_dot_dash_spelling_are_one_model(self):
        sig = sa.parse(INLINE, "a.swift")
        self.assertEqual([m for m, _ in sig.reviews], ["claude-opus-5-5", "claude-sonnet-5"])
        self.assertEqual(sig.signer, "claude-opus-5-5")

    def test_fenced_example_in_prose_is_not_a_signature(self):
        self.assertIsNone(sa.parse("# Doc\n```\nSigned: Kev + claude-opus-5, 2026-01-01\n```\n", "a.md"))

    def test_template_without_a_date_is_not_a_signature(self):
        self.assertIsNone(sa.parse("# Signed: [You] + [model], [date]\n", "a.py"))

    def test_string_literal_is_not_a_signature(self):
        self.assertIsNone(sa.parse('x = "Signed: Kev + claude-opus-5, 2026-01-01"\n', "a.py"))


class Confidence(unittest.TestCase):
    HEAD = "# Signed: Kev + claude-opus-5, 2026-07-01, Confidence 0.7\n"

    def change(self, *reviews):
        return sa.parse(self.HEAD + "".join(f"# Review: Kev + claude-opus-5, {r}\n" for r in reviews), "a.py").confidence_change()

    def test_order_comes_from_dates_not_position(self):
        old, new = "2026-08-01 — a. Confidence 0.9.", "2026-09-01 — b. Confidence 0.5."
        self.assertEqual((self.change(old, new), self.change(new, old)), (-1, -1))

    def test_same_day_disagreement_is_left_out(self):
        self.assertIsNone(self.change("2026-08-01 — a. Confidence 0.9.", "2026-08-01 — b. Confidence 0.5."))

    def test_unverified_is_read_across_a_line_break_but_not_from_code(self):
        self.assertEqual(sa.parse(self.HEAD + "# looks right, not yet\n# tested on a phone\n", "a.py").unverified, 1)
        self.assertEqual(sa.parse(self.HEAD + "\nraise Error('untested')\n", "a.py").unverified, 0)


class JudgeDiff(unittest.TestCase):
    def test_comment_only_edit_is_not_substantive(self):
        self.assertEqual(sa.judge_diff(["+// note"] * 9, "a.swift"), (False, False))

    def test_swift_hash_lines_are_code(self):
        self.assertTrue(sa.judge_diff(["+#expect(a)"] * 6, "a.swift")[0])

    def test_review_in_diff_counts(self):
        diff = ["+x = 1"] * 6 + ["+# Review: Kev + claude-opus-5, 2026-07-01 — why"]
        self.assertEqual(sa.judge_diff(diff, "a.py"), (True, True))

    def test_removed_review_does_not_count(self):
        diff = ["+x = 1"] * 6 + ["-# Review: Kev + claude-opus-5, 2026-07-01 — why"]
        self.assertEqual(sa.judge_diff(diff, "a.py"), (True, False))


class EndToEnd(unittest.TestCase):
    def test_a_repo_with_no_commits_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["git", "init", "-q", d], check=True)
            self.assertEqual(sa.main([d]), 0)

    def test_history_counts_only_edits_to_already_signed_files(self):
        with tempfile.TemporaryDirectory() as d:
            def run(*a, day="2026-08-01"):
                subprocess.run(["git", "-C", d, *a], check=True, capture_output=True, env={
                    "PATH": "/usr/bin:/bin:/opt/homebrew/bin", "HOME": d,
                    "GIT_AUTHOR_DATE": f"{day}T12:00:00", "GIT_COMMITTER_DATE": f"{day}T12:00:00",
                    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
                    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})

            def commit(name, text, day):
                Path(d, name).write_text(text)
                run("add", "-A")
                run("commit", "-qm", "c", day=day)

            sig = "# Signed: Kev + claude-opus-5, 2026-08-01, Confidence 0.7\n"
            review = "# Review: Kev + claude-fable-5, 2026-09-10 — why\n"
            body = "".join(f"a{i} = 1\n" for i in range(8))
            run("init", "-q")
            commit("s.py", sig, "2026-08-01")
            commit("plain.py", "x = 1\n", "2026-08-01")
            commit("plain.py", body, "2026-08-02")                       # unsigned: ignored
            commit("s.py", sig + body, "2026-08-03")                     # before, no review
            commit("s.py", sig + review + body.replace("1", "2"), "2026-09-10")  # after, reviewed
            rows = sa.edits(d, "HEAD", "2026-01-01")
            self.assertEqual(sorted(rows), [("2026-08-03", False), ("2026-09-10", True)])
            got = sa.summarise(list(sa.snapshot(d, "HEAD").values()), rows, "2026-09-05")
            self.assertEqual((got["signed"], got["entries_by_another_model"]), (1, 1))
            self.assertEqual((got["before_split"]["rate"], got["after_split"]["rate"]), (0, 1))


if __name__ == "__main__":
    unittest.main()
