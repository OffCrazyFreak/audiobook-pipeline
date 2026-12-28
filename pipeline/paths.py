"""Where a finished audiobook goes: an "Audiobooks (generated)" folder that mirrors the library's folders.

Usage: paths.py BOOK   prints the destination .m4b
The library is $AUDIOBOOK_LIBRARY, else the "eBooks" folder above the book, else the book's own folder.
"""
import os
import sys

OUTPUT = "Audiobooks (generated)"


def library_for(book, library=""):
    book = os.path.abspath(book)
    if library and book.startswith(os.path.abspath(library) + os.sep):
        return os.path.abspath(library)
    head, mark, _ = book.partition(f"{os.sep}eBooks{os.sep}")
    return f"{head}{os.sep}eBooks" if mark else os.path.dirname(book)


def destination(book, library=""):
    root = library_for(book, library)
    relative = os.path.relpath(os.path.abspath(book), root)
    return os.path.join(root, OUTPUT, os.path.splitext(relative)[0] + ".m4b")


if __name__ == "__main__":
    print(destination(sys.argv[1], os.environ.get("AUDIOBOOK_LIBRARY", "")))
