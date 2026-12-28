"""Turn an EPUB or PDF into a list of (chapter title, plain text) ready for narration."""
import re
import warnings
import zipfile
import posixpath
from collections import Counter

from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)
HEADING = re.compile(r"^(chapter|part|book|appendix|introduction|preface|prologue|epilogue|foreword|afterword|notes|select bibliography|bibliography|works cited|references|index)\b.{0,50}$", re.I)

# Front and back matter that should not be read aloud.
SKIP_TITLE = re.compile(
    r"^(cover|title ?page|half ?title|copyright|contents|table of contents|toc|dedication|epigraph|"
    r"also by|praise for|other books|acknowledg|notes|endnotes|footnotes|references|bibliography|"
    r"select bibliography|works cited|sources|index|about the authors?|about the publisher|credits|permissions|"
    r"newsletter|sign up|discover more|a note on the type|read on|books by|also available|"
    r"about the book|reading group|book club|excerpt from|preview of)",
    re.I,
)
SKIP_FILE = re.compile(r"(cover|titlepage|title_page|copyright|toc|nav|contents|index(?!_split)|colophon)", re.I)  # calibre names body files index_split_NNN
PAGE_MARK = re.compile(r"^page \d+$", re.I)
WATERMARK = re.compile(r"^(www\.)?[\w-]+\.(com|net|org)$", re.I)  # lone web-address stamps left in page text
# Converted EPUBs sometimes label the whole body "Title Page"; real front matter is never this long.
FRONT_LABEL = re.compile(r"^(cover|title ?page|half ?title|copyright|contents|table of contents|toc|dedication|epigraph)", re.I)
BODY_WORDS = 3000
# Over ~80 min of audio a chapter is hard to navigate, so split it at a heading-like line.
SPLIT_OVER, SPLIT_TARGET = 12000, 8000
MIN_WORDS = 60  # shorter sections are part-title pages; merged into the next section


def _blocks(html):
    soup = BeautifulSoup(html, "lxml")
    for el in soup.select("a[epub\\:type=noteref], [role=doc-noteref], script, style"):
        el.decompose()
    for el in soup.find_all("sup"):
        # Footnote markers are linked superscripts; plain ones are fraction numerators or exponents.
        if el.find("a") or (el.parent and el.parent.name == "a"):
            el.decompose()
    out = []
    # Some converters (calibre among them) put every paragraph in a bare <div> with no <p>.
    for el in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "blockquote", "pre", "div"]):
        if el.find(["p", "li", "blockquote", "div", "h1", "h2", "h3", "h4", "h5", "h6", "pre"]):
            continue  # container; its children are visited on their own
        for br in el.find_all("br"):
            br.replace_with(" ")
        # No separator: styled pieces of one word (small caps, drop caps) must stay joined, as a browser shows them.
        t = re.sub(r"\s+", " ", el.get_text("")).strip()
        if t and not WATERMARK.match(t):
            out.append(t)
    return out


def _toc_titles(z, opf_dir, opf):
    """Map spine file -> TOC title, from EPUB3 nav or EPUB2 NCX."""
    titles = {}
    nav = opf.find("item", attrs={"properties": re.compile("nav")})
    ncx = opf.find("item", attrs={"media-type": "application/x-dtbncx+xml"})
    if nav is not None:
        base = posixpath.dirname(posixpath.join(opf_dir, nav["href"]))
        soup = BeautifulSoup(z.read(posixpath.join(opf_dir, nav["href"])), "lxml")
        toc = soup.find("nav", attrs={"epub:type": "toc"}) or soup.find("nav")
        pairs = [(a.get("href", ""), a.get_text(" ", strip=True)) for a in (toc.find_all("a") if toc else [])]
    elif ncx is not None:
        base = posixpath.dirname(posixpath.join(opf_dir, ncx["href"]))
        soup = BeautifulSoup(z.read(posixpath.join(opf_dir, ncx["href"])), "xml")
        pairs = [(np.content["src"], np.navLabel.get_text(" ", strip=True)) for np in soup.find_all("navPoint") if np.content]
    else:
        return titles
    for href, title in pairs:
        f = posixpath.normpath(posixpath.join(base, href.split("#")[0]))
        titles.setdefault(f, title)
    return titles


def extract_epub(path):
    z = zipfile.ZipFile(path)
    container = BeautifulSoup(z.read("META-INF/container.xml"), "xml")
    opf_path = container.find("rootfile")["full-path"]
    opf_dir = posixpath.dirname(opf_path)
    opf = BeautifulSoup(z.read(opf_path), "xml")
    meta = {
        "title": (opf.find("dc:title") or opf.find("title")).get_text(strip=True) if (opf.find("dc:title") or opf.find("title")) else "",
        "author": (opf.find("dc:creator") or opf.find("creator")).get_text(strip=True) if (opf.find("dc:creator") or opf.find("creator")) else "",
        "cover": None,
    }
    manifest = {i["id"]: i for i in opf.find_all("item")}
    cover_id = (opf.find("meta", attrs={"name": "cover"}) or {}).get("content") if opf.find("meta", attrs={"name": "cover"}) else None
    cover_item = manifest.get(cover_id) or opf.find("item", attrs={"properties": re.compile("cover-image")})
    if cover_item is not None and cover_item.get("media-type", "").startswith("image/"):
        meta["cover"] = z.read(posixpath.join(opf_dir, cover_item["href"]))
    titles = _toc_titles(z, opf_dir, opf)

    sections, pending_title, pending_text = [], None, []
    for ref in opf.find("spine").find_all("itemref"):
        item = manifest.get(ref["idref"])
        if item is None or "html" not in item.get("media-type", ""):
            continue
        f = posixpath.normpath(posixpath.join(opf_dir, item["href"]))
        # Bare "Page N" lines are page markers left by PDF-to-EPUB converters, not text or chapter titles.
        raw = _blocks(z.read(f))
        blocks = [b for b in raw if not PAGE_MARK.match(b)]
        title = titles.get(f) or (raw[0][:80] if raw else "")
        if PAGE_MARK.match(title) and sections:
            sections[-1][1].extend(pending_text + blocks)
            pending_title, pending_text = None, []
            continue
        words = sum(len(b.split()) for b in blocks)
        mislabelled = words > BODY_WORDS and (FRONT_LABEL.match(title.strip()) or (f not in titles and not SKIP_TITLE.match(title.strip())))
        if _is_index(blocks) or not mislabelled and (SKIP_TITLE.match(title.strip()) or (SKIP_FILE.search(posixpath.basename(f)) and f not in titles)):
            continue
        if mislabelled and FRONT_LABEL.match(title.strip()):
            title = ""
        if words < MIN_WORDS:
            pending_title = pending_title or title
            pending_text += blocks
            continue
        if pending_title and HEADING.match(pending_title) or re.match(r"^(chapter|part|book)\s+\w+$", pending_title or "", re.I):
            title = f"{pending_title}: {title}" if title and title not in pending_title else pending_title
        sections.append((title or f"Part {len(sections) + 1}", pending_text + blocks))
        pending_title, pending_text = None, []
    if pending_text and sections:
        sections[-1][1].extend(pending_text)
    return meta, _repair_ligatures(_split_long([(_fix_mojibake(t), _fix_mojibake("\n".join(b))) for t, b in sections]))


# UTF-8 bytes that were decoded as Latin-1 by the EPUB's maker ("you\xe2\x80\x99re"); real accents like "château" never
# leave a lead byte followed by C1 control characters, so only those runs are re-decoded.
MOJIBAKE = re.compile(r"[\xc2-\xf4][\x80-\xbf]+")


def _fix_mojibake(text):
    def redo(m):
        try:
            return m.group(0).encode("latin-1").decode("utf-8")
        except UnicodeDecodeError:
            return m.group(0)
    if not re.search(r"[\x80-\x9f]", text):
        return text
    # A garbled no-break space loses its second byte to whitespace trimming and leaves a bare "Â".
    return re.sub(r"\xc2(?![\x80-\xbf])", " ", MOJIBAKE.sub(redo, text))


def extract_pdf(path):
    import pymupdf as fitz

    doc = fitz.open(path)
    meta = {"title": doc.metadata.get("title") or "", "author": doc.metadata.get("author") or "", "cover": None}
    try:
        meta["cover"] = doc[0].get_pixmap(dpi=100).tobytes("jpeg")
    except Exception:
        pass
    # Repeated lines in the top or bottom 8% of pages are running headers, footers or page numbers.
    edge = Counter()
    pages = []
    for page in doc:
        h = page.rect.height
        lines = []
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                t = "".join(s["text"] for s in ln["spans"]).strip()
                if t:
                    lines.append((ln["bbox"][1], ln["bbox"][3], t, b["number"]))
        pages.append((h, lines))
        for y0, y1, t, _ in lines:
            if y1 < h * 0.08 or y0 > h * 0.92:
                edge[re.sub(r"\d+", "#", t.lower())] += 1
    repeated = {k for k, n in edge.items() if n >= max(3, len(doc) * 0.3)}
    page_text, raw_pages = [], []
    for h, lines in pages:
        paras, cur, last_block = [], [], None
        for y0, y1, t, blk in lines:
            key = re.sub(r"\d+", "#", t.lower())
            if (y1 < h * 0.08 or y0 > h * 0.92) and (key in repeated or re.fullmatch(r"[\divxlc]+", t.lower())):
                continue
            if blk != last_block and cur:
                paras.append(" ".join(cur)); cur = []
            cur.append(t); last_block = blk
        if cur:
            paras.append(" ".join(cur))
        text = "\n".join(paras)
        raw_pages.append(text)
        # Rejoin words split by a hyphen at a line end only; mid-line hyphens are real compounds.
        text = re.sub(r"(\w)-\n\s*([a-z])", r"\1\2", text)
        if _is_front_matter(text):
            page_text.append("")  # keep page indexes aligned with raw_pages and the PDF outline
            continue
        # OCR and PDF layouts break lines mid-sentence; keep a line break only after sentence-ending punctuation.
        text = re.sub(r"(?<![.!?:;\"\u201d])\n", " ", text)
        page_text.append(text)
    # Running headers that OCR placed inside the text block: the book title or author next to a page number.
    names = [n for n in (meta["title"], meta["author"]) if n and len(n) > 3]
    for n in names:
        n = re.escape(n.split(",")[0].strip())
        pat = re.compile(rf"\b{n}\s+\d{{1,3}}\b|\b\d{{1,3}}\s+{n}\b", re.I)
        page_text = [pat.sub(" ", t) for t in page_text]
    # Bookmarks named "Page 3" are page markers, not chapters; headings make better chapter names.
    toc = [(lvl, title, pg) for lvl, title, pg in doc.get_toc() if lvl <= 1 and pg >= 1 and not PAGE_MARK.match(title.strip())]
    if len(toc) >= 2:
        sections = []
        for i, (_, title, pg) in enumerate(toc):
            end = toc[i + 1][2] - 1 if i + 1 < len(toc) else len(doc)
            text = "\n".join(page_text[pg - 1:max(pg, end)])
            if not SKIP_TITLE.match(title.strip()):
                sections.append((title, text))
        sections = _merge_short(sections)
    else:
        sections = _sections_from_headings(raw_pages, page_text) or [("Full text", "\n".join(page_text))]  # embedded titles are often junk ("pdf rings symbolism.cdr")
    return meta, _repair_ligatures(_split_long(sections))


def _is_front_matter(text):
    """Contents pages (many lines ending in page numbers) and copyright or legal notice pages."""
    lines = [l for l in text.split("\n") if l.strip()]
    if not lines:
        return False
    numbered = sum(bool(re.search(r"\s\d{1,3}$", l)) for l in lines)
    if re.match(r"^\s*(table of )?contents\b", lines[0], re.I) or (len(lines) >= 5 and numbered / len(lines) > 0.6):
        return True
    return bool(re.search(r"all rights reserved|copyright act|isbn[\s:-]*\d", text, re.I)) and len(text.split()) < 400


def _sections_from_headings(raw_pages, page_text):
    """For PDFs without bookmarks: a heading-like line near the top of a page starts a section."""
    starts = []
    for i, text in enumerate(raw_pages):
        top = [l.strip() for l in text.split("\n")[:4] if l.strip()]
        if any(re.match(r"^(table of )?contents\b", l, re.I) for l in top):
            continue
        hit = next((l for l in top if HEADING.match(l)), None)
        if hit:
            starts.append((i, hit.rstrip(":")))
    if len(starts) < 2:
        return None
    sections = []
    for k, (i, title) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else len(page_text)
        text = "\n".join(page_text[i:end])
        if not SKIP_TITLE.match(title):
            sections.append((title, text))
    return _merge_short(sections)


def _merge_short(sections):
    # Short sections (one-page tips, part-title pages) join the next one rather than being dropped.
    out, pend_title, pend = [], None, []
    for title, text in sections:
        pend_title = pend_title or title
        pend.append(text)
        if len(" ".join(pend).split()) >= MIN_WORDS:
            out.append((pend_title, "\n".join(t for t in pend if t))); pend_title, pend = None, []
    if pend and " ".join(pend).strip():
        if out:
            out[-1] = (out[-1][0], out[-1][1] + "\n" + "\n".join(t for t in pend if t))
        else:
            out.append((pend_title, "\n".join(t for t in pend if t)))
    return out


def _is_index(blocks):
    # A back-of-book index is mostly short entries ending in page numbers ("computer, 263").
    if len(blocks) < 30:
        return False
    entry = re.compile(r"[^\W\d][^,]*,\s*\d+[,\u2013\-\d ]*$|^\d{1,3}\.?$")  # "term, 12, 40-45" or a bare note number
    return sum(bool(entry.search(b)) and len(b.split()) <= 15 for b in blocks) / len(blocks) > 0.5


def _is_heading(line):
    return 0 < len(line.split()) <= 8 and not re.search(r"[.,;:!?\"\u201d)\]\d]$", line) and line[:1].isupper()


def _split_long(sections):
    out = []
    for title, text in sections:
        paras = text.split("\n")
        if len(text.split()) <= SPLIT_OVER:
            out.append((title, text)); continue
        part, words, n = [], 0, 1
        for i, p in enumerate(paras):
            # Cut before a heading once the piece is long enough, or anywhere once it is far too long.
            if part and ((words >= SPLIT_TARGET * 0.6 and _is_heading(p)) or words >= SPLIT_TARGET * 1.5):
                out.append((title if n == 1 else (part[0] if _is_heading(part[0]) else f"{title}, part {n}"), "\n".join(part)))
                part, words, n = [], 0, n + 1
            part.append(p); words += len(p.split())
        if part:
            out.append((title if n == 1 else (part[0] if _is_heading(part[0]) else f"{title}, part {n}"), "\n".join(part)))
    return out


_WORDS = None


def _words():
    """(all dictionary words, common words): misaki's silver list includes fragments like "orts", so joins check gold."""
    global _WORDS
    if _WORDS is None:
        import json
        from importlib.resources import files
        d = files("misaki") / "data"
        gold = {w.lower() for w in json.loads((d / "us_gold.json").read_text())}
        _WORDS = (gold | {w.lower() for w in json.loads((d / "us_silver.json").read_text())}, gold)
    return _WORDS


# Two kinds of damage from PDF-to-EPUB conversion, detected separately because each fix misfires on the
# other: dropped fi/fl/ff ligatures ("rst" = first, "su ering") and one dropped l of "ll" ("wil", "fol ow").
LIG_SIGNS = re.compile(r"(?<!['\u2019])\b(rst|nd|su ering|di erent|e ect|o ce|di cult|speci c)\b")
LL_SIGNS = re.compile(r"(?<!['\u2019])\b(wil|wel|tel|smal|stil|shal|cal ed|fol ow)\b")
LIGATURE_SIGNS = re.compile(LIG_SIGNS.pattern + "|" + LL_SIGNS.pattern)
SIGNS_PER_10K = 1  # clean books score ~0 (worst clean book: 0.4)
FUNCTION_WORDS = {"a", "an", "the", "to", "us", "it", "me", "him", "her", "them", "you", "my", "our", "your",
                  "his", "their", "on", "in", "up", "out", "off", "of", "and", "or", "but", "at", "by", "for"}
SINGLE_SKIP = {"ed", "de", "et", "el", "es", "re", "le", "la"}  # affix and foreign fragments, too ambiguous alone


def _repair_ligatures(sections):
    """Restore letters that some PDF-to-EPUB conversions drop ("to nd", "e orts", "fol ow"), using a dictionary."""
    words, common = _words()
    total = max(1, sum(len(t.split()) for _, t in sections))
    rate = lambda pat: sum(len(pat.findall(t)) for _, t in sections) * 10000 / total
    lig, ll = rate(LIG_SIGNS) >= SIGNS_PER_10K, rate(LL_SIGNS) >= SIGNS_PER_10K
    if not (lig or ll):
        return sections  # healthy book: unknown words here are names or foreign words, not damage
    # Single ligatures first: "ri e" is rifle (fl), not riffle (ffl); "e ect" is effect, not elect.
    gaps = (("fi", "fl", "ff", "ffi", "ffl") if lig else ()) + (("l",) if ll else ())
    prefixes = ("fi", "fl", "ff") if lig else ()

    def fix(text):
        # The same conversions leave line-break hyphens mid-sentence ("men- tal", "fa- tal").
        text = re.sub(r"\b([A-Za-z]+)- ([a-z]+)\b",
                      lambda m: m.group(1) + m.group(2) if (m.group(1) + m.group(2)).lower() in words else m.group(0), text)
        runs = list(re.finditer(r"[A-Za-z]+", text))
        replaces, used = [], [False] * len(runs)
        for k in range(len(runs) - 1):
            if used[k] or used[k + 1]:
                continue
            a_m, b_m = runs[k], runs[k + 1]
            gap = text[a_m.end():b_m.start()]
            if "\n" in gap or " " not in gap or "'" in gap or "\u2019" in gap:
                continue  # across a line, glued with no space, or a possessive ("Bil 's" is Bill's)
            a, b = a_m.group(0), b_m.group(0)
            if not b.islower() or (a.lower() in words and b in common):
                continue  # sentence start, or real text like "afflictions and"
            cands = [a + g + b for g in gaps if (a + g + b).lower() in words]
            best = next((c for c in cands if c.lower() in common), None)
            split = ll and a.endswith("l") and a.lower() not in words and (a + "l").lower() in common
            if best and not (split and b in FUNCTION_WORDS):  # "sel a" is "sell a", not "sella"
                replaces.append((a_m.start(), b_m.end(), best)); used[k] = used[k + 1] = True
            elif split and b in common:
                replaces.append((a_m.start(), a_m.end(), a + "l")); used[k] = True  # "tel us" is "tell us", not "tellus"
            elif cands:
                replaces.append((a_m.start(), b_m.end(), cands[0])); used[k] = used[k + 1] = True
        for st, en, new in sorted(replaces, reverse=True):
            text = text[:st] + new + text[en:]

        def single(m):
            w = m.group(0)
            if w in common or w in SINGLE_SKIP:
                return w
            # A fragment that is no word at all ("gures") may become any word; an obscure one only a common word.
            ok = common if w in words else words
            for c in [g + w for g in prefixes] + ([w + "l"] if ll and w.endswith("l") else []):  # "bal" -> ball, never "carte" -> cartel
                if c in ok:
                    return c
            return w
        return re.sub(r"(?<!['\u2019])\b[a-z]{2,}\b", single, text)

    return [(title, fix(text)) for title, text in sections]
