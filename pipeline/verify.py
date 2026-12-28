"""Check every narrated chapter against its text with Whisper Large v3 Turbo and flag dropped or invented text.

Usage: verify.py BOOK_WORK_DIR   (needs TRANSCRIBE_LIBRARY set; run with check_venv)
Writes BOOK_WORK_DIR/verify.json.
"""
import difflib
import glob
import json
import os
import re
import subprocess
import sys
import time
import unicodedata

import numpy as np
import transcribe_cpp
import transcribe_cpp.errors

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gpu_boost import full_speed  # noqa: E402

WER_FLAG, RUN_FLAG = 0.05, 8  # chapter WER above 5%, or 8+ consecutive words missing/added
# A flag is only a note; these hold the book back. Short chapters and odd names pass 15% without losing text.
HOLD_MISSING, HOLD_WER, HOLD_MIN_WORDS = 30, 0.15, 500


def model_path():
    """WHISPER_MODEL, else the Q8_0 file in the Hugging Face cache."""
    if os.environ.get("WHISPER_MODEL"):
        return os.environ["WHISPER_MODEL"]
    home = os.environ.get("HF_HOME", os.path.expanduser("~/.cache/huggingface"))
    cache = os.environ.get("HF_HUB_CACHE", os.path.join(home, "hub"))
    found = glob.glob(os.path.join(cache, "models--handy-computer--whisper-large-v3-turbo-gguf/snapshots/*/whisper-large-v3-turbo-Q8_0.gguf"))
    if not found:
        raise SystemExit(f"Error: Whisper model not found under {cache}; see Setup in the README or set WHISPER_MODEL.")
    return found[0]


def norm(s):
    # Accents fold to plain letters ("Dantès" was split into "dant s"), and quote marks around words are dropped
    # (books quoting dialogue with ' turned "'yes" into a mismatch with the transcribed "yes").
    s = unicodedata.normalize("NFKD", s.lower().replace("’", "'"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return [w.strip("'") for w in re.sub(r"[^a-z0-9' ]+", " ", s).split() if w.strip("'")]


def split_at_pauses(pcm, sr=16000, target=22, window=7):
    # Whisper reads 30 s windows, so cut near 22 s at the quietest 50 ms frame within the next 7 s.
    out, start, hop = [], 0, sr // 20
    while len(pcm) - start > (target + window) * sr:
        lo, hi = start + target * sr, start + (target + window) * sr
        frames = pcm[lo:hi][: (hi - lo) // hop * hop].reshape(-1, hop)
        cut = lo + int(np.argmin((frames ** 2).mean(axis=1))) * hop + hop // 2
        out.append(pcm[start:cut]); start = cut
    out.append(pcm[start:])
    return out


def looks_cut(ops, words, wer):
    """True when a chapter seems to have lost text: one long stretch went unheard, or much of it did not match."""
    unheard = any(t != "equal" and (b - a) - (e - c) >= HOLD_MISSING for t, a, b, c, e in ops)
    return unheard or (words >= HOLD_MIN_WORDS and wer > HOLD_WER)


def main():
    # Retries on a hard passage sample randomly; a fixed seed gives the same verdict every run.
    repeatable = transcribe_cpp.WhisperRunOptions(seed=1)
    d = sys.argv[1]; res = {"chapters": []}; t0 = time.time()
    backend = os.environ.get("VERIFY_BACKEND", "auto")
    with full_speed(), transcribe_cpp.Model(model_path(), backend=backend) as model, model.session() as session:
        for wav in sorted(glob.glob(os.path.join(d, "ch[0-9][0-9][0-9].wav"))):
            ref = norm(open(wav[:-4] + ".txt").read())
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                                 capture_output=True, check=True).stdout
            pcm = np.frombuffer(raw, np.float32)
            texts, problems, pos = [], [], 0
            for seg in split_at_pauses(pcm):
                try:
                    texts.append(session.run(seg, language="en", timestamps="none", family=repeatable).text)
                except transcribe_cpp.errors.TranscribeError as e:
                    # A checker stall can also mean the narration itself loops here, so record where for a listen.
                    partial = getattr(e, "partial_result", None)
                    texts.append(partial.text if partial is not None else "")
                    problems.append({"at_s": round(pos / 16000), "error": type(e).__name__})
                pos += len(seg)
            hyp = norm(" ".join(texts))
            sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
            # Words glued in the source ("justwant") are read correctly but transcribed apart; not a narration error.
            ops = [o for o in sm.get_opcodes() if o[0] != "equal" and "".join(ref[o[1]:o[2]]) != "".join(hyp[o[3]:o[4]])]
            errs = sum(max(b - a, e - c) for t, a, b, c, e in ops)
            # Numbers spoken as words but transcribed as digits (or the reverse) are checker noise, not narration errors.
            has_num = lambda ws: any(any(ch.isdigit() for ch in w) for w in ws)
            runs = [{"type": t, "text": " ".join(ref[a:b]), "heard": " ".join(hyp[c:e])}
                    for t, a, b, c, e in ops
                    if max(b - a, e - c) >= RUN_FLAG and not has_num(ref[a:b] + hyp[c:e])]
            wer = errs / max(1, len(ref))
            ch = {"file": os.path.basename(wav), "words": len(ref), "wer": round(wer, 4), "long_runs": runs,
                  "checker_errors": problems, "flag": wer > WER_FLAG or bool(runs) or bool(problems),
                  "hold": looks_cut(ops, len(ref), wer)}
            res["chapters"].append(ch)
            mark = "  FLAG HOLD" if ch["hold"] else "  FLAG" if ch["flag"] else ""
            print(f"{ch['file']}: {len(ref)} words, WER {wer*100:.1f}%{mark}", flush=True)
    words = sum(c["words"] for c in res["chapters"])
    res["wer"] = round(sum(c["wer"] * c["words"] for c in res["chapters"]) / max(1, words), 4)
    res["flagged"] = [c["file"] for c in res["chapters"] if c["flag"]]
    res["held"] = [c["file"] for c in res["chapters"] if c["hold"]]
    res["verify_s"] = round(time.time() - t0)
    json.dump(res, open(os.path.join(d, "verify.json"), "w"), indent=1)
    print(f"VERIFY {os.path.basename(d)}: WER {res['wer']*100:.2f}%, flagged {len(res['flagged'])}/{len(res['chapters'])}, "
          f"{res['verify_s']}s", flush=True)


if __name__ == "__main__":
    main()
