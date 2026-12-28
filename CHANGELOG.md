# Changelog

## Unreleased

- The word check uses Whisper Large v3 Turbo instead of Canary 1B v2. Download the new model (see Setup); `CANARY_MODEL` is now `WHISPER_MODEL`.

## 1.0.0

First public version.

- `audiobook.sh` turns one EPUB or PDF into a checked audiobook.
- Any library folder works; voices per folder are set in `voices.json`.
- A book whose chapters seem to have lost text is held back.
- Opus 16 kbps packaging with chapters and cover, and a converter for older AAC books.
