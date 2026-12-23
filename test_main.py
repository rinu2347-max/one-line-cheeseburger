#!/usr/bin/env python3
"""Tests for the one-line cheeseburger validator in main.py."""

import unittest
from pathlib import Path

from main import FALLBACK_ENTRY, MAX_CHARS, validate


class ValidateTests(unittest.TestCase):
    def test_fallback_entry_is_valid(self):
        self.assertEqual(validate(FALLBACK_ENTRY), FALLBACK_ENTRY)

    def test_shipped_entry_file_matches_fallback(self):
        shipped = (Path(__file__).parent / "entry.txt").read_text(
            encoding="utf-8"
        )
        self.assertEqual(validate(shipped), FALLBACK_ENTRY)

    def test_entry_fits_character_limit(self):
        self.assertLessEqual(len(FALLBACK_ENTRY), MAX_CHARS)

    def test_two_lines_rejected(self):
        with self.assertRaises(ValueError):
            validate(FALLBACK_ENTRY + "\nSecond line.")

    def test_over_limit_rejected(self):
        with self.assertRaises(ValueError):
            validate(FALLBACK_ENTRY + " " + "x" * MAX_CHARS)

    def test_missing_ingredient_rejected(self):
        broken = FALLBACK_ENTRY.replace("pickles and ", "")
        with self.assertRaises(ValueError):
            validate(broken)

    def test_second_cooking_verb_rejected(self):
        broken = FALLBACK_ENTRY.replace("then eat", "then toast and eat")
        with self.assertRaises(ValueError):
            validate(broken)

    def test_no_cooking_verb_rejected(self):
        broken = FALLBACK_ENTRY.replace("Grill", "Stack")
        with self.assertRaises(ValueError):
            validate(broken)


if __name__ == "__main__":
    unittest.main()
