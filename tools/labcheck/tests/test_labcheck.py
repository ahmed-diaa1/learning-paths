#!/usr/bin/env python3
"""Tests for labcheck.

The parsing tests run against the real labs in this repository, because the
thing that has to keep working is the shape those files actually have. The
broken shapes are written inline: a lab with no details block, a details block
with one fence, an empty command block.

Run with:  python3 -m unittest discover -s tools/labcheck/tests
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import labcheck  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))


def read(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
        return fh.read()


class ParseRealLabs(unittest.TestCase):
    def test_every_lab_in_the_repo_parses(self):
        paths = labcheck.discover(REPO)
        self.assertGreater(len(paths), 190, "expected the whole repo of labs")
        for path in paths:
            rel = os.path.relpath(path, REPO)
            try:
                lab = labcheck.parse_lab(rel, open(path, encoding="utf-8").read())
            except labcheck.Unparsed as exc:
                self.fail("%s did not parse: %s" % (rel, exc))
            self.assertTrue(lab.commands.strip(), "%s has an empty command block" % rel)
            self.assertTrue(lab.expected.strip(), "%s has an empty output block" % rel)

    def test_a_real_lab_keeps_its_steps(self):
        rel = "linux/level-1/en/02-permissions-lab.md"
        lab = labcheck.parse_lab(rel, read(rel))
        self.assertTrue(lab.setup, "the steps above the answer block are part of the lab")
        joined = "\n".join(lab.setup)
        self.assertIn("mkdir -p /tmp/lab/perm", joined)
        self.assertIn("chmod 600 note.txt", lab.commands)
        self.assertIn("600 -rw------- note.txt", lab.expected)

    def test_three_fence_lab_joins_its_output_blocks(self):
        rel = "linux/level-1/en/03-processes-lab.md"
        lab = labcheck.parse_lab(rel, read(rel))
        self.assertEqual(lab.extra_blocks, 2)
        self.assertIn("exit=137", lab.expected)


class ParseBrokenShapes(unittest.TestCase):
    def test_no_details_block(self):
        with self.assertRaises(labcheck.Unparsed) as ctx:
            labcheck.parse_lab("x.md", "# lab\n\n```\nls\n```\n")
        self.assertIn("no <details>", str(ctx.exception))

    def test_details_with_one_fence(self):
        with self.assertRaises(labcheck.Unparsed):
            labcheck.parse_lab("x.md", "# lab\n<details>\n```\nls\n```\n</details>\n")

    def test_empty_command_block(self):
        with self.assertRaises(labcheck.Unparsed):
            labcheck.parse_lab("x.md", "# lab\n<details>\n```\n\n```\n```\nout\n```\n</details>\n")

    def test_two_details_blocks_are_reported_not_guessed(self):
        text = "# lab\n<details>\n```\nls\n```\n```\nout\n```\n</details>\n<details>\n```\nls\n```\n```\nout\n```\n</details>\n"
        with self.assertRaises(labcheck.Unparsed) as ctx:
            labcheck.parse_lab("x.md", text)
        self.assertIn("more than one", str(ctx.exception))


class Compare(unittest.TestCase):
    def test_identical_output_passes(self):
        status, diff, pairs = labcheck.compare("a\nb\n", "a\nb\n")
        self.assertEqual(status, "pass")
        self.assertEqual(diff, "")

    def test_trailing_whitespace_is_not_drift(self):
        status, _, _ = labcheck.compare("a  \nb\n\n\n", "a\nb\n")
        self.assertEqual(status, "pass")

    def test_alignment_only_is_volatile_not_a_pass(self):
        # A wider pid shifts the whole table. That is not the lab drifting, but
        # it is not a pass either: both lines are shown in the report.
        status, diff, pairs = labcheck.compare("  PID CMD\n 1 x\n", " PID CMD\n 1 x\n")
        self.assertEqual(status, "volatile")
        self.assertTrue(pairs)
        self.assertIn("--- recorded", diff)

    def test_a_changed_word_is_a_mismatch(self):
        status, diff, _ = labcheck.compare("600 -rw------- note.txt\n", "644 -rw-r--r-- note.txt\n")
        self.assertEqual(status, "mismatch")
        self.assertIn("-600 -rw------- note.txt", diff)
        self.assertIn("+644 -rw-r--r-- note.txt", diff)

    def test_a_changed_number_is_volatile(self):
        status, _, pairs = labcheck.compare("  1755 S sleep 300\n", "    10 S sleep 300\n")
        self.assertEqual(status, "volatile")
        self.assertEqual(len(pairs), 1)

    def test_a_missing_line_is_a_mismatch(self):
        status, _, _ = labcheck.compare("a\nb\nc\n", "a\nc\n")
        self.assertEqual(status, "mismatch")

    def test_owner_columns_alone_are_an_environment_difference(self):
        recorded = "-rw-r----- 1 root shadow 894 Dec 16 07:20 /etc/shadow\n"
        actual = "-rw-r----- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow\n"
        status, _, _ = labcheck.compare(recorded, actual)
        self.assertEqual(status, "environment")

    def test_owner_change_plus_a_real_change_is_a_mismatch(self):
        recorded = "-rw-r----- 1 root shadow 894 Dec 16 07:20 /etc/shadow\n"
        actual = "-rw-rw-rw- 1 nobody nogroup 894 Dec 16 07:20 /etc/shadow\n"
        status, _, _ = labcheck.compare(recorded, actual)
        self.assertEqual(status, "mismatch")

    def test_shape_blanks_numbers_and_hex(self):
        self.assertEqual(labcheck.shape("pid 1755 inode 9f3a2b1c"), "pid N inode H")


class Report(unittest.TestCase):
    def results(self):
        return [
            {"path": "a-lab.md", "title": "a", "status": "pass", "isolation": "bwrap", "duration_ms": 5},
            {"path": "b-lab.md", "title": "b", "status": "mismatch", "reason": "drift",
             "diff": "--- recorded\n+++ actual\n-x\n+y\n", "isolation": "bwrap", "duration_ms": 5},
            {"path": "c-lab.md", "title": "c", "status": "skipped", "reason": "mkfs needs root",
             "isolation": "bwrap", "duration_ms": 5},
        ]

    def test_text_report_names_every_bucket(self):
        out = labcheck.render_text(self.results(), "/repo", "bwrap", 1.0)
        for want in ("stale output (1)", "skipped (1)", "b-lab.md", "mkfs needs root", "mismatch 1", "pass 1"):
            self.assertIn(want, out)

    def test_json_report_round_trips(self):
        import json
        out = labcheck.render_json(self.results(), "/repo", "bwrap", 1.0)
        data = json.loads(out)
        self.assertEqual(data["counts"]["pass"], 1)
        self.assertEqual(data["counts"]["mismatch"], 1)
        self.assertEqual(len(data["labs"]), 3)


if __name__ == "__main__":
    unittest.main()
