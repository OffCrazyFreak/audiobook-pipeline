import sys
import types
import unittest

import context  # noqa: F401

# The speech checker's library needs a native build; the functions tested here do not use it.
stub = types.ModuleType("transcribe_cpp")
stub.errors = types.ModuleType("transcribe_cpp.errors")
sys.modules.setdefault("transcribe_cpp", stub)
sys.modules.setdefault("transcribe_cpp.errors", stub.errors)

from narrate import book_names, clean, title_in_text  # noqa: E402
from verify import looks_cut, norm  # noqa: E402


class Cleanup(unittest.TestCase):
    def test_roman_chapter_numbers_are_read_as_numbers(self):
        self.assertEqual(clean("Chapter XI"), "Chapter 11")

    def test_citation_markers_and_links_are_dropped(self):
        self.assertEqual(clean("Sleep helps [12] see https://example.com"), "Sleep helps see")

    def test_title_and_author_from_the_file_name(self):
        self.assertEqual(book_names("Ana Doe - A Book - Part Two", {}), ("A Book - Part Two", "Ana Doe"))

    def test_heading_already_printed_is_not_repeated(self):
        self.assertTrue(title_in_text("Chapter 2", "Chapter 2\nThe day began."))


class Check(unittest.TestCase):
    def test_accents_and_quotes_do_not_count_as_errors(self):
        self.assertEqual(norm("'Yes,' said Dantès."), ["yes", "said", "dantes"])

    def test_a_long_unheard_stretch_holds_the_book(self):
        self.assertTrue(looks_cut([("delete", 0, 30, 0, 0)], 100, 0.3))

    def test_a_short_chapter_with_odd_names_is_not_held(self):
        self.assertFalse(looks_cut([("replace", 0, 3, 0, 3)], 100, 0.2))


if __name__ == "__main__":
    unittest.main()
