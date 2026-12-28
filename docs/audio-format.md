# Audio format: Opus 16 kbps

New books are packaged straight from the narration WAVs as Opus 16 kbps mono (60 ms packets) in an M4B, about a fifth of the size of the AAC 70 kbps the first 196 books were made with (52 GB, 13 GB as Opus). Settings live in `pipeline/opus_settings.py`; `narrate.py` (new books) and `shrink_to_opus.py` (existing books) both use them.

Tests on 5-minute excerpts of 1984 (word check with Canary 1B v2, the checker at the time, then by ear) compared Opus at 32, 24 and 16 kbps mono. 16 kbps was judged good enough for this narration; 24 kbps was more than enough and 32 kbps was not needed, so those were skipped. 60 ms packets are about 5% smaller than 20 ms and sounded the same; both play in Voice with working chapters, seeking and resume.

| Opus kbps | Share of the old size | Misheard words in the test |
|---|---|---|
| 32 | about 42% | 1.85% (same as AAC) |
| 24 | about 31% | 2.40% |
| 16 | about 21% | 2.40% |

Things to know:
- Opus needs 48 kHz input, so the 24 kHz narration is resampled; encoding at 24 kHz fails.
- A 0.5 s silence is put in front of every book. It absorbs a Media3 bug that drops the first 0.3 s of Opus-in-MP4 files (androidx/media issue 3431); chapter 1 starts at 0 and includes it.
- ffmpeg writes chapters both as a Nero `chpl` list and as a QuickTime text track. Voice reads only the first, which is fine with the defaults. Do not add `-movflags +use_metadata_tags`: the cover disappears.
- Re-encoding an existing AAC book to Opus is lossy-to-lossy, because the WAV files were deleted after packaging.
- `python3 -I pipeline/shrink_to_opus.py SRC_ROOT DST_ROOT [BOOK.m4b ...]` converts existing books into a separate folder and checks codec, cover, chapter titles and length. It never touches the sources.
