"""Narrate one EPUB/PDF into an M4B audiobook with chapter markers.

Usage: narrate.py BOOK WORK_DIR [--voice af_heart] [--speed 1.0] [--stage gen|package|all]
Writes WORK_DIR/<book name>/: chNNN.wav + chNNN.txt per chapter (reused on rerun), book.m4b, run.json.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import extract_epub, extract_pdf  # noqa: E402
from opus_settings import ENCODE, PAD, PAD_FILTER  # noqa: E402

SR = 24000
ORD = {2: "half", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth",
       10: "tenth", 12: "twelfth", 16: "sixteenth", 18: "eighteenth", 20: "twentieth", 100: "hundredth"}


def clean(t):
    """Speech cleanup; each rule fixes a misreading seen in Kokoro tests."""
    t = t.replace("​", "").replace("­", "")
    t = re.sub(r"[●•▪■◦▶►✓✔☐□]", " ", t)  # bullet glyphs get read as "black circle"
    t = re.sub(r"https?://\S+|www\.\S+", "", t)
    t = re.sub(r"\[\d+(?:[,–-]\s*\d+)*\]", "", t)  # citation markers like [12]
    # Kokoro reads "chapter XI" as "ex eye".
    # Numerals must be capitals ("a part i played" is prose); one letter after "letter" is the letter itself ("the letter C").
    t = re.sub(r"\b((?i:chapter|part|book|volume|section|act)\s+[IVXLC]+|(?i:letter)\s+[IVXLC]{2,})\b",
               lambda m: re.sub(r"[IVXLC]+$", lambda n: str(roman(n.group(0)) or n.group(0)), m.group(1)), t)
    t = re.sub(r"^([A-Z][A-Z\-' ]{6,}[A-Z])\b", lambda m: m.group(1).capitalize(), t, flags=re.M)
    t = t.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    t = re.sub(r"\s*[—–]\s*", ", ", t)
    t = re.sub(r"\((\d+):(\d+)\)", r"(chapter \1, verse \2)", t)
    t = re.sub(r"\b1/(\d+)\b", lambda m: "one " + ORD.get(int(m.group(1)), m.group(1) + "th"), t)
    t = re.sub(r"\s*[✕×]\s*", " times ", t)
    t = re.sub(r"(\d)ğ", r"\1 slugs", t)  # Artemis's currency; Kokoro read "1,000,000ğ" digit by digit
    t = re.sub(r"(\d)(?!(?:s|st|nd|rd|th|'s)\b)([^\W\d_])", r"\1 \2", t)  # a letter glued to a number breaks number reading
    t = re.sub(r"\b(click|tap) (here|the (above |below )?image)\b[^.!?\n]*[.!?]?|\bwatch this video\b[.!]?", "", t, flags=re.I)
    # Kokoro spells out unknown all-caps words letter by letter ("PACO" -> P-A-C-O); short acronyms stay.
    t = "\n".join(re.sub(r"\b[A-Z][A-Z'&*]{3,}\b", lambda m: m.group(0).capitalize(), l)
                  if sum(c.isupper() for c in l) > 0.7 * max(1, sum(c.isalpha() for c in l)) else l for l in t.split("\n"))
    t = re.sub(r"(?<=[A-Za-z])\*(?=[A-Za-z])", "", t)  # stylised names like "A*MEN" are read "asterisk"
    t = re.sub(r"#(\d+)", r"number \1", t)
    t = re.sub(r"\((EDT|EDP)\)", lambda m: {"EDT": "eau de toilette", "EDP": "eau de parfum"}[m.group(1)], t)
    t = re.sub(r"^([IVXLC]{1,7})\.?$", lambda m: str(roman(m.group(1)) or m.group(1)), t, flags=re.M)
    t = re.sub(r"[ \t]+", " ", t)
    return "\n".join(l.strip() for l in t.split("\n") if l.strip())


def roman(s):
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    n = sum(-vals[a] if vals[a] < vals[b] else vals[a] for a, b in zip(s, s[1:] + "I")) if s and s != "I" else 0
    return n if 0 < n < 400 else None


def book_names(stem, meta):
    """Title and author from the "Author - Title - Subtitle" file names, which are cleaner than embedded metadata."""
    parts = [p.strip() for p in stem.split(" - ")]
    if len(parts) >= 2:
        author, title = parts[0], " - ".join(parts[1:])
    else:
        author, title = meta.get("author") or "", meta.get("title") or stem
    return title, AUTHOR_NAMES.get(author, author)


AUTHOR_NAMES = {"RMRS": "Real Men Real Style"}  # the Style PDFs use the publisher's initials as the author


def title_in_text(title, text):
    """True when the chapter already opens with its title (a printed heading, or a title cut from the first line)."""
    norm = lambda s: re.sub(r"\W+", "", s).lower()
    t = norm(title)
    bare = norm(re.sub(r"^(chapter|part|book)\s+", "", title, flags=re.I))
    lines = [norm(line) for line in text.split("\n")[:4] if norm(line)]
    opening = "".join(lines)
    if not t:
        return False
    # Short titles must match a whole line, so "Chapter 1" isn't dropped before a line starting "1984".
    return (any(line in (t, bare) for line in lines)
            or any(len(x) >= 8 and x in opening[:len(x) + 15] for x in (t, bare))
            or len(t) >= 20 and any(line.startswith(t) for line in lines))


def safe(name):
    return re.sub(r"[^\w\-. ]+", "_", name).strip()[:120]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book"); ap.add_argument("work")
    ap.add_argument("--voice", default="af_heart"); ap.add_argument("--speed", type=float, default=1.0)
    # gen = narrate on the GPU; package = build the M4B on the CPU, so the GPU never waits for ffmpeg.
    ap.add_argument("--stage", choices=["gen", "package", "all"], default="all")
    a = ap.parse_args()

    stem = os.path.splitext(os.path.basename(a.book))[0]
    out = os.path.join(a.work, safe(stem)); os.makedirs(out, exist_ok=True)
    if a.stage in ("gen", "all"):
        generate(a, stem, out)
    if a.stage in ("package", "all"):
        package(stem, out)


def generate(a, stem, out):
    # A stale run.json from an earlier run would make a crashed narration look finished to the batch runner.
    if os.path.exists(os.path.join(out, "run.json")):
        os.remove(os.path.join(out, "run.json"))
    meta, sections = (extract_pdf if a.book.lower().endswith(".pdf") else extract_epub)(a.book)
    if meta.get("cover"):
        open(os.path.join(out, "cover.jpg"), "wb").write(meta["cover"])

    import torch
    from kokoro import KPipeline
    device = "cuda" if torch.cuda.is_available() else "cpu"
    pipe = KPipeline(lang_code=a.voice[0], device=device, repo_id="hexgrad/Kokoro-82M")
    gap_s, chapter_gap = np.zeros(int(0.2 * SR), np.float32), np.zeros(int(1.2 * SR), np.float32)

    title, author = book_names(stem, meta)
    # A spoken "Title, by Author" opening confirms the right book is playing.
    sections = [("Opening", None)] + sections
    run = {"book": a.book, "voice": a.voice, "speed": a.speed, "device": device, "chapters": [],
           "title": title, "author": author}
    t_book = time.time()
    for i, (title, text) in enumerate(sections, 1):
        wav, txt = os.path.join(out, f"ch{i:03d}.wav"), os.path.join(out, f"ch{i:03d}.txt")
        # "Full text" is the extractor's name for a book with no chapters; it is not worth saying aloud.
        head = "" if title == "Full text" or text is None or title_in_text(title, text) else f"{title}.\n"
        spoken = clean(f"{run['title'].replace(' - ', ', ')}.\nBy {author}." if text is None else head + text)
        if os.path.exists(wav) and os.path.exists(txt) and open(txt).read() == spoken:
            dur = sf.info(wav).duration
            run["chapters"].append({"n": i, "title": title, "audio_s": dur, "gen_s": 0, "reused": True})
            continue
        t0 = time.time(); parts = []
        for r in pipe(spoken, voice=a.voice, speed=a.speed, split_pattern=r"\n+"):
            if r.audio is not None:
                parts += [r.audio.cpu().numpy().astype(np.float32), gap_s]
        audio = np.concatenate(parts + [chapter_gap]) if parts else chapter_gap
        sf.write(wav, audio, SR); open(txt, "w").write(spoken)
        run["chapters"].append({"n": i, "title": title, "audio_s": len(audio) / SR, "gen_s": time.time() - t0})
        print(f"[{i}/{len(sections)}] {title[:50]}: {len(audio)/SR:.0f}s audio in {time.time()-t0:.0f}s", flush=True)
    run["gen_s"] = time.time() - t_book
    run["audio_s"] = sum(c["audio_s"] for c in run["chapters"])
    # Chapters left over from an older extraction of this book would otherwise be checked and packaged.
    for f in os.listdir(out):
        m = re.fullmatch(r"ch(\d{3})\.(wav|txt)", f)
        if m and int(m.group(1)) > len(sections):
            os.remove(os.path.join(out, f))
    json.dump(run, open(os.path.join(out, "run.json"), "w"), indent=1)
    print(f"GEN {stem}: {run['audio_s']/3600:.2f} h audio in {run['gen_s']/60:.1f} min on {device}", flush=True)


def package(stem, out):
    run = json.load(open(os.path.join(out, "run.json")))
    meta = {"title": run["title"], "author": run["author"]}
    # Chapter markers from the exact WAV lengths, so labels cannot drift from the audio.
    esc = lambda v: re.sub(r"([=;#\\\n])", r"\\\1", str(v))
    # Audiobookshelf reads the narrator from composer and the author from artist or album_artist.
    ffmeta, start = [";FFMETADATA1", f"title={esc(meta['title'])}", f"album={esc(meta['title'])}",
                     f"artist={esc(meta['author'])}", f"album_artist={esc(meta['author'])}",
                     f"composer={esc('Kokoro ' + run['voice'])}", "genre=Audiobook"], 0
    for i, c in enumerate(run["chapters"]):
        end = start + int(c["audio_s"] * 1000) + (round(PAD * 1000) if i == 0 else 0)  # the lead-in silence belongs to chapter 1
        ffmeta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={start}", f"END={end}", f"title={esc(c['title'])}"]
        start = end
    open(os.path.join(out, "ffmeta.txt"), "w").write("\n".join(ffmeta) + "\n")
    with open(os.path.join(out, "concat.txt"), "w") as f:
        for c in run["chapters"]:
            f.write(f"file 'ch{c['n']:03d}.wav'\n")
    # Written under a temporary name so an interrupted run never leaves a book.m4b that looks finished.
    m4b, tmp = os.path.join(out, "book.m4b"), os.path.join(out, f"book.tmp{os.getpid()}.m4b"); t0 = time.time()
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-i", "ffmeta.txt"]
    cover = os.path.exists(os.path.join(out, "cover.jpg"))
    if cover:
        cmd += ["-i", "cover.jpg"]
    # Audiobooks sit near -18 LUFS; raw Kokoro output measured -26 LUFS.
    cmd += ["-map", "0:a", "-af", f"loudnorm=I=-18:TP=-1.5:LRA=11,{PAD_FILTER}", "-map_metadata", "1", "-map_chapters", "1"]
    if cover:
        cmd += ["-map", "2:v", "-c:v", "mjpeg", "-disposition:v", "attached_pic"]
    # media_type=2 writes the iTunes "audiobook" flag; without it Apple apps file the book under Music.
    cmd += ENCODE + ["-metadata", "media_type=2", "-brand", "M4B ", "-movflags", "+faststart", "-f", "mp4", tmp]
    subprocess.run(cmd, cwd=out, check=True)
    probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_chapters", "-show_format", "-of", "json", tmp],
                                      capture_output=True, text=True, check=True).stdout)
    want = sum(c["audio_s"] for c in run["chapters"]) + PAD
    if len(probe["chapters"]) != len(run["chapters"]) or abs(float(probe["format"]["duration"]) - want) > 2:
        raise SystemExit(f"PACKAGE CHECK FAILED {stem}: {len(probe['chapters'])} chapters, "
                         f"{float(probe['format']['duration']):.0f}s vs {want:.0f}s expected")
    os.replace(tmp, m4b)
    run["package_s"] = time.time() - t0
    json.dump(run, open(os.path.join(out, "run.json"), "w"), indent=1)
    print(f"PACKAGED {stem}: {run['package_s']:.0f}s", flush=True)


if __name__ == "__main__":
    main()
