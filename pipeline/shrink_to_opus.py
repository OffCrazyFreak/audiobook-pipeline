"""Re-encode finished AAC audiobooks to Opus M4B (settings in opus_settings.py), keeping tags, chapters and cover.

Usage: shrink_to_opus.py SRC_ROOT DST_ROOT [BOOK.m4b ...] [--jobs N]   (default: two thirds of the CPU threads)
Mirrors SRC_ROOT's folders into DST_ROOT, skips books already there, and never touches the sources.
Every output is checked (codec, chapter count and titles, cover, length) before it is moved into place.
"""
import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opus_settings import ENCODE, PAD, PAD_FILTER  # noqa: E402



def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_chapters", "-show_format", "-show_streams", "-of", "json", path],
                         capture_output=True, check=True, text=True).stdout
    return json.loads(out)


def esc(s):
    return "".join("\\" + c if c in "=;#\\\n" else c for c in str(s))


def metadata_file(info, path):
    lines = [";FFMETADATA1"] + [f"{k}={esc(v)}" for k, v in info["format"].get("tags", {}).items()
                              if k.lower() not in ("major_brand", "minor_version", "compatible_brands", "encoder")]
    for c in info["chapters"]:
        start = 0 if float(c["start_time"]) == 0 else round((float(c["start_time"]) + PAD) * 1000)
        end = round((float(c["end_time"]) + PAD) * 1000)
        lines += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={start}", f"END={end}", f"title={esc(c['tags'].get('title', ''))}"]
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")


def check(src_info, dst):
    d = probe(dst)
    kinds = [s["codec_name"] for s in d["streams"]]
    problems = []
    if "opus" not in kinds:
        problems.append("no opus stream")
    if "mjpeg" not in kinds and any(s["codec_name"] == "mjpeg" for s in src_info["streams"]):
        problems.append("cover lost")
    if [c["tags"].get("title") for c in d["chapters"]] != [c["tags"].get("title") for c in src_info["chapters"]]:
        problems.append("chapter titles differ")
    delta = float(d["format"]["duration"]) - float(src_info["format"]["duration"])
    if abs(delta - PAD) > 1.0:
        problems.append(f"length differs by {delta:.1f}s")
    return problems


def convert(src, dst):
    info = probe(src)
    meta, tmp = dst + ".ffmetadata", dst + ".tmp.m4b"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    metadata_file(info, meta)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src, "-i", meta, "-map", "0:a", "-map", "0:v?", "-map_metadata", "1", "-map_chapters", "1",
           "-af", PAD_FILTER, *ENCODE, "-c:v", "copy", "-disposition:v", "attached_pic", "-f", "mp4", "-brand", "M4B ", tmp]
    subprocess.run(cmd, check=True)
    os.remove(meta)
    problems = check(info, tmp)
    if problems:
        os.rename(tmp, dst + ".FAILED")
        return problems
    os.replace(tmp, dst)
    return []


def run_one(src, dst):
    try:
        problems = convert(src, dst)
    except subprocess.CalledProcessError as e:
        return f"FAILED ffmpeg exit {e.returncode}  {os.path.basename(src)}"
    a, b = os.path.getsize(src), os.path.getsize(dst if not problems else dst + ".FAILED")
    return ("FAILED " + "; ".join(problems) if problems else "OK") + f"  {a/1e6:.1f} MB -> {b/1e6:.1f} MB ({b/a:.0%})  {os.path.basename(src)}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src_root"); ap.add_argument("dst_root"); ap.add_argument("only", nargs="*")
    # libopus encodes on one core per job; two thirds of the CPU threads leaves the PC usable meanwhile.
    ap.add_argument("--jobs", type=int, default=max(1, os.cpu_count() * 2 // 3))
    a = ap.parse_args()
    books = [os.path.join(d, f) for d, _, fs in os.walk(a.src_root) for f in fs if f.endswith(".m4b")]
    todo = []
    for src in sorted(b for b in books if not a.only or os.path.basename(b) in a.only):
        dst = os.path.join(a.dst_root, os.path.relpath(src, a.src_root))
        if os.path.exists(dst):
            print("SKIP", dst, flush=True)
        else:
            todo.append((src, dst))
    todo.sort(key=lambda t: -os.path.getsize(t[0]))  # biggest first, so one long book does not finish alone at the end
    with ThreadPoolExecutor(a.jobs) as pool:
        for line in pool.map(lambda t: run_one(*t), todo):
            print(line, flush=True)


if __name__ == "__main__":
    main()
