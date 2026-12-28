"""Draws the looping picture in the README, dark and light. Run: python3 design/demo.py"""
import pathlib

from scenes import scenes
from sheet import Sheet

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "demo"
LABEL = ("How the pipeline works: ebooks are split into chapters, a local voice reads them, "
         "a second model listens back and holds a book with missing text, and the library shrinks from 52 GB to 13 GB")
THEMES = {
    "dark": {"page": "#0b1428", "edge": "#24304a", "text": "#eef3ff", "dim": "#a9b7d3", "panel": "#1a2540", "line": "#2b3854"},
    "light": {"page": "#f7f9fd", "edge": "#d5dcea", "text": "#0f1a30", "dim": "#50607d", "panel": "#ffffff", "line": "#d5dcea"},
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        sheet = Sheet()
        (OUT / f"pipeline-{name}.svg").write_text(sheet.wrap(scenes(sheet, theme), LABEL), encoding="utf-8")


main()
