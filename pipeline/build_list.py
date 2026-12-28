"""Write the batch list: one "voice<TAB>book path" line per title, EPUB preferred over a same-named PDF.

Usage: build_list.py LIBRARY_DIR > list.tsv
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voices import load, voice_for  # noqa: E402


def find_books(root):
    books = {}
    for d, _, files in os.walk(root, followlinks=True):
        for f in files:
            stem, ext = os.path.splitext(f)
            if ext.lower() in (".epub", ".pdf"):
                key = (d, stem)
                if ext.lower() == ".epub" or key not in books:
                    books[key] = os.path.join(d, f)
    return sorted(books.values())


if __name__ == "__main__":
    root, config = sys.argv[1], load()
    for path in find_books(root):
        print(voice_for(path, root, config) + "\t" + path)
