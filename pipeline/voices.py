"""Which Kokoro voice reads a book, from voices.local.json (git-ignored) or voices.json.

Usage: voices.py BOOK   prints the voice name
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import library_for  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(repo=REPO):
    for name in ("voices.local.json", "voices.json"):
        path = os.path.join(repo, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return json.load(f)
    return {"default": "af_heart", "folders": {}}


def voice_for(book, library="", config=None):
    """The library's top folder decides; the library is the same one paths.py delivers to."""
    config = config or load()
    top = os.path.relpath(os.path.abspath(book), library_for(book, library)).split(os.sep)[0]
    return config.get("folders", {}).get(top, config["default"])


if __name__ == "__main__":
    print(voice_for(sys.argv[1], os.environ.get("AUDIOBOOK_LIBRARY", "")))
