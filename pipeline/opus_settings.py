"""One place for the Opus settings shared by narrate.py (new books) and shrink_to_opus.py (existing books)."""

# Silence in front of every book: absorbs a Media3 bug that clips the first 0.3 s of Opus-in-MP4 (androidx/media #3431).
PAD = 0.5
# adelay, not a concat filter with an anullsrc input: concat plus a copied cover stream made ffmpeg buffer the whole book (7 GB RAM).
PAD_FILTER = f"adelay={round(PAD * 1000)}:all=1"

# Opus 16 kbps mono, 60 ms packets: judged good enough for narration by ear, and 60 ms is about 5% smaller than 20 ms.
# 48 kHz is required: Opus does not take 24 kHz input.
ENCODE = ["-c:a", "libopus", "-b:a", "16k", "-vbr", "on", "-application", "voip", "-frame_duration", "60",
          "-ac", "1", "-ar", "48000"]
