"""The four scenes of the README picture. Made-up books only."""
from sheet import HEIGHT, LOOP, WIDTH

BLUE, GREEN, RED, YELLOW, PURPLE, ORANGE = "#7fb0ff", "#4fd08a", "#ff6b6b", "#ffd04f", "#c79bff", "#ff8a5f"
INK = "#0b0f18"
BOOKS = (("The Quiet Sea", BLUE, "EPUB"), ("Small Habits", GREEN, "PDF"), ("Night Garden", PURPLE, "EPUB"), ("On Maps", ORANGE, "PDF"))
# Scene boundaries in seconds.
SPLIT, READ, CHECK, SHELF = 0, 3.4, 6.8, 10.4


def text(x, y, words, fill, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" {extra}>{words}</text>'


def box(x, y, w, h, fill, extra='rx="8"'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def group(name, body):
    return f'<g class="{name}">{body}</g>'


def caption(sheet, theme, start, end, words, number):
    body = text(40, 56, words, theme["text"], 'class="big"') + text(40, 82, f"Step {number} of 4", theme["dim"], 'class="small"')
    return group(sheet.show(start + 0.05, end), body)


def cover(title, colour, kind):
    return (box(0, 0, 128, 172, colour, 'rx="10"') + box(10, 0, 3, 172, INK, 'opacity=".25"')
            + text(24, 40, title.split()[0], INK) + text(24, 62, " ".join(title.split()[1:]), INK)
            + text(24, 150, kind, INK, 'class="small"'))


def split(sheet, theme):
    """Ebooks drop in, then one of them opens into its chapters."""
    out = []
    for i, book in enumerate(BOOKS):
        x, start = 40 + i * 148, 0.15 + i * 0.18
        away = f"transform:translate({x}px,-200px)"
        here = f"transform:translate({x}px,140px)"
        aside = "transform:translate(40px,140px)" if i == 0 else f"transform:translate({x}px,460px)"
        out.append(group(sheet.animate((start, away), (start + 0.5, here), (1.7, here), (2.2, aside), (LOOP - 0.01, aside)),
                         group(sheet.show(0.05, READ), cover(*book))))
    for i, name in enumerate(("Opening", "1  The harbour", "2  Low tide", "3  The crossing", "4  Home")):
        start, y = 2.1 + i * 0.14, 130 + i * 44
        row = box(230, y, 530, 34, theme["panel"]) + text(248, y + 22, name, theme["text"])
        out.append(group(sheet.show(start, READ), row))
    return "".join(out)


def read(sheet, theme):
    """The voice reads: the wave moves and chapters fill up one after another."""
    out = [group(sheet.show(READ, CHECK), box(40, 128, 720, 112, theme["panel"], 'rx="14"'))]
    heights = (18, 42, 66, 34, 78, 52, 24, 60, 40, 70, 28, 56)
    bars = []
    for i in range(48):
        x = 68 + i * 14
        frames = [(READ + step * 0.3, f"transform:scaleY({heights[(i * 5 + step * 3) % len(heights)] / 78:.2f})") for step in range(12)]
        bar = box(x, 145, 7, 78, BLUE, f'rx="3" style="transform-origin:{x}px 184px"').replace("<rect", f'<rect class="{sheet.animate(*frames)}"')
        bars.append(bar)
    out.append(group(sheet.show(READ, CHECK), "".join(bars)))
    for i, name in enumerate(("1  The harbour", "2  Low tide", "3  The crossing")):
        y, start = 268 + i * 44, READ + 0.3 + i * 0.85
        grow = sheet.animate((start, "transform:scaleX(0)"), (start + 0.85, "transform:scaleX(1)"))
        fill = box(230, y + 12, 530, 10, GREEN, f'rx="5" style="transform-origin:230px {y}px"').replace("<rect", f'<rect class="{grow}"')
        out.append(group(sheet.show(READ + 0.1, CHECK),
                         text(40, y + 22, name, theme["text"]) + box(230, y + 12, 530, 10, theme["line"], 'rx="5"') + fill))
    return "".join(out)


def check(sheet, theme):
    """A second model listens back; a chapter with missing text holds its book."""
    out = [group(sheet.show(CHECK, SHELF),
                 text(40, 132, "In the book", theme["dim"], 'class="small"') + text(420, 132, "What the checker heard", theme["dim"], 'class="small"'))]
    lines = (("The boat left at dawn.", True), ("The water was still.", True), ("Nobody spoke for an hour.", False), ("Then the gulls came.", True))
    for i, (words, heard) in enumerate(lines):
        y, start = 148 + i * 50, CHECK + 0.3 + i * 0.4
        out.append(group(sheet.show(CHECK + 0.1, SHELF), box(40, y, 340, 38, theme["panel"]) + text(56, y + 25, words, theme["text"])))
        if heard:
            body = box(420, y, 340, 38, theme["panel"]) + text(436, y + 25, words, theme["text"]) + text(730, y + 25, "✓", GREEN)
        else:
            body = box(420, y, 340, 38, "none", f'rx="8" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"') + text(436, y + 25, "missing", RED)
        out.append(group(sheet.show(start, SHELF), body))
    out.append(group(sheet.show(CHECK + 2.2, SHELF), box(280, 362, 240, 38, RED, 'rx="19"') + text(400, 386, "Book held for a listen", INK, 'text-anchor="middle"')))
    return "".join(out)


def shelf(sheet, theme):
    """The books land on the shelf and the library shrinks."""
    colours = (BLUE, GREEN, PURPLE, ORANGE, YELLOW)
    out = [group(sheet.show(SHELF, LOOP), box(40, 268, 720, 6, theme["line"], 'rx="3"'))]
    for i in range(26):
        x, h, start = 46 + i * 27.5, 92 + (i * 37) % 44, SHELF + 0.1 + i * 0.035
        drop = sheet.animate((start, "transform:translateY(-40px);opacity:0"), (start + 0.3, "transform:translateY(0);opacity:1"),
                             (LOOP - 0.35, "transform:translateY(0);opacity:1"), (LOOP - 0.05, "transform:translateY(0);opacity:0"))
        out.append(group(drop, box(x, 268 - h, 22, h, colours[i % 5], 'rx="3"')))
    shrink = sheet.animate((SHELF + 0.9, "transform:scaleX(1)"), (SHELF + 2.1, "transform:scaleX(.25)"))
    bar = box(40, 320, 720, 22, BLUE, 'rx="6" style="transform-origin:40px 320px"').replace("<rect", f'<rect class="{shrink}"')
    out.append(group(sheet.show(SHELF + 0.2, LOOP), bar + text(40, 310, "196 audiobooks on disk", theme["dim"], 'class="small"')))
    out.append(group(sheet.show(SHELF + 0.3, SHELF + 1.7, 0.2), text(40, 382, "52 GB", theme["text"], 'class="big"')))
    out.append(group(sheet.show(SHELF + 1.7, LOOP), text(40, 382, "13 GB", GREEN, 'class="big"') + text(136, 381, "after switching to Opus", theme["dim"])))
    return "".join(out)


def scenes(sheet, theme):
    body = box(1, 1, WIDTH - 2, HEIGHT - 2, theme["page"], f'rx="18" stroke="{theme["edge"]}"')
    body += split(sheet, theme) + read(sheet, theme) + check(sheet, theme) + shelf(sheet, theme)
    for number, (start, end, words) in enumerate((
            (SPLIT, READ, "Ebooks become chapters"), (READ, CHECK, "A local voice reads them"),
            (CHECK, SHELF, "A second model listens back"), (SHELF, LOOP, "Your library, ready to play")), 1):
        body += caption(sheet, theme, start, end, words, number)
    return body
