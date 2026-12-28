import os
import tempfile
import unittest

import context  # noqa: F401
from build_list import find_books
from paths import destination
from voices import voice_for

CONFIG = {"default": "af_heart", "folders": {"History": "am_michael"}}


class Destination(unittest.TestCase):
    def test_mirrors_folders_under_ebooks(self):
        self.assertEqual(destination("/d/eBooks/History/a.epub"), "/d/eBooks/Audiobooks (generated)/History/a.m4b")

    def test_any_library_folder(self):
        self.assertEqual(destination("/d/books/History/a.pdf", "/d/books"), "/d/books/Audiobooks (generated)/History/a.m4b")

    def test_single_book_without_a_library(self):
        self.assertEqual(destination("/d/Downloads/a.epub"), "/d/Downloads/Audiobooks (generated)/a.m4b")


class Voice(unittest.TestCase):
    def test_top_folder_of_the_library_decides(self):
        self.assertEqual(voice_for("/l/History/x/a.epub", "/l", config=CONFIG), "am_michael")
        self.assertEqual(voice_for("/l/Fiction/History/a.epub", "/l", config=CONFIG), "af_heart")

    def test_ebooks_folder_is_the_library_when_none_is_set(self):
        self.assertEqual(voice_for("/d/eBooks/History/a.epub", config=CONFIG), "am_michael")


class BookList(unittest.TestCase):
    def test_prefers_epub_over_pdf_of_the_same_name(self):
        with tempfile.TemporaryDirectory() as root:
            for name in ("a.pdf", "a.epub", "b.pdf", "notes.txt"):
                open(os.path.join(root, name), "w").close()
            self.assertEqual([os.path.basename(p) for p in find_books(root)], ["a.epub", "b.pdf"])


if __name__ == "__main__":
    unittest.main()
