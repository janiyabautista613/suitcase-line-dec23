# SPDX-License-Identifier: MIT
"""Validate the suitcase line against the bounty gate."""

import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = (
    "You sat on me to close me, called me overweight, stuffed me with "
    "souvenirs, then left me by the door for a week. Unpack me yourself."
)


class EntryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=cls.tmp.name)
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(REPO, "main.py")],
            check=True,
            env=env,
        )
        with open(os.path.join(cls.tmp.name, "entry.txt"), "rb") as handle:
            cls.raw = handle.read()
        cls.text = cls.raw.decode("utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_is_utf8(self):
        self.assertEqual(self.raw, self.text.encode("utf-8"))

    def test_one_line(self):
        self.assertEqual(self.text.count("\n"), 1)
        self.assertTrue(self.text.endswith("\n"))

    def test_length_within_gate(self):
        line = self.text.rstrip("\n")
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 160)

    def test_not_only_whitespace(self):
        self.assertTrue(self.text.strip())

    def test_exact_line(self):
        self.assertEqual(self.text.rstrip("\n"), EXPECTED)

    def test_suitcase_grievances_present(self):
        line = self.text.lower()
        for marker in ("sat on me", "overweight", "souvenirs", "by the door"):
            self.assertIn(marker, line)

    def test_no_stage_directions_or_quotes(self):
        line = self.text.strip()
        self.assertNotIn("[", line)
        self.assertNotIn("(", line)
        self.assertFalse(line.startswith('"'))


if __name__ == "__main__":
    unittest.main()
