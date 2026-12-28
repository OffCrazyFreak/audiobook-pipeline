# Audiobook pipeline

**Turn your EPUB and PDF books into audiobooks on your own computer, and let a second model check that nothing got lost.**

[![CI](https://github.com/OffCrazyFreak/audiobook-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/OffCrazyFreak/audiobook-pipeline/actions/workflows/ci.yml) [![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE) ![Python 3.12](https://img.shields.io/badge/Python-3.12-3776ab) ![NVIDIA CUDA](https://img.shields.io/badge/NVIDIA-CUDA-76b900) ![Linux](https://img.shields.io/badge/Linux-tested-black)

## Description

Paid text to speech charges per character, which adds up quickly over a whole bookshelf. This pipeline uses free models that run locally: no book leaves your machine, and narrating costs only electricity. It was built to narrate 196 books on a GTX 1060 6 GB, a graphics card from 2016.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/demo/pipeline-dark.svg">
    <img src="docs/demo/pipeline-light.svg" alt="Ebooks are split into chapters, a local voice reads them, a second model listens back and holds a book with missing text, and the library shrinks from 52 GB to 13 GB" width="100%">
  </picture>
</p>

## Features

- **EPUB and PDF**: chapters come from the table of contents or PDF bookmarks. Cover, index, notes, running headers and footnote numbers are left out.
- **Cleaner speech**: fixes for things the voice misreads, such as Roman numerals, citation markers and words in capitals.
- **Checked narration**: a second model listens to every chapter and compares it with the text. A book that seems to have lost text is held back.
- **Real audiobooks**: M4B with chapters, cover, title and author, levelled loudness, in Opus at about a fifth of the size of AAC 70 kbps.
- **Big libraries**: plans rounds of a few hours each, and resumes from finished chapters after a crash or restart.

## Tech stack

- **Narrator:** [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) on PyTorch with CUDA
- **Checker:** [Whisper Large v3 Turbo](https://huggingface.co/openai/whisper-large-v3-turbo) through [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp) with Vulkan
- **Books and audio:** PyMuPDF, Beautiful Soup, ffmpeg

## Setup

You need Linux, Python 3.12, `ffmpeg`, an NVIDIA card with its driver, and about 9 GB of disk for the software and models. These steps were tested from a clean install on Linux Mint.

```bash
export ENV_DIR=~/audiobook-envs; mkdir -p $ENV_DIR
python3.12 -m venv $ENV_DIR/gpu_env
$ENV_DIR/gpu_env/bin/pip install -r envs/requirements-gpu.txt --extra-index-url https://download.pytorch.org/whl/cu126
python3.12 -m venv $ENV_DIR/check_venv
$ENV_DIR/check_venv/bin/pip install -r envs/requirements-check.txt
mkdir -p $ENV_DIR/transcribe_cpp && curl -L https://github.com/handy-computer/transcribe.cpp/releases/download/v0.4.0/transcribe-native-0.4.0-linux-x86_64-cpu-vulkan.tar.gz | tar xz -C $ENV_DIR/transcribe_cpp
$ENV_DIR/check_venv/bin/hf download handy-computer/whisper-large-v3-turbo-gguf whisper-large-v3-turbo-Q8_0.gguf
```

Paths are set in `config.sh`; put machine-specific values in `config.local.sh` (git-ignored) or export them. `WHISPER_MODEL` points at a different Whisper file.

## Use

One book:

```bash
./audiobook.sh "Author - Title.epub"            # or name a voice: ./audiobook.sh book.pdf am_michael
```

A whole library:

```bash
export ENV_DIR=~/audiobook-envs AUDIOBOOK_LIBRARY=~/Books
python3 pipeline/build_list.py "$AUDIOBOOK_LIBRARY" > list.tsv
$ENV_DIR/gpu_env/bin/python pipeline/plan_rounds.py list.tsv ~/tts_work/rounds 6 1   # rounds of about 6 hours
bash pipeline/run_all.sh 1 N                                                          # rounds 1 to N
```

Finished books land in `Audiobooks (generated)` inside your library, in the same folders as the ebooks. The library is `AUDIOBOOK_LIBRARY` if you set it, otherwise a folder named `eBooks` above the book, otherwise the book's own folder. File names like `Author - Title.epub` give the best title and author.

A book is delivered only when its check passes: whole-book error rate under 5% (20% for books shorter than 2000 words), and no chapter with 30 or more words unheard in one stretch or over 15% errors in 500+ words. A held book stays in the work folder for a listen; names the checker cannot spell are the usual reason.

**Voices.** `voices.json` holds the default voice. To give some top folders of your library another voice, copy it to `voices.local.json` (git-ignored) and edit it:

```json
{ "default": "af_heart", "folders": { "History": "am_michael" } }
```

## Listen

I recommend [Voice](https://github.com/PaulWoitaschek/Voice), a free and open source audiobook player for Android ([Google Play](https://play.google.com/store/apps/details?id=de.ph1b.audiobook), [F-Droid](https://f-droid.org/packages/de.ph1b.audiobook/)). It has no account and no ads, and the books made here play in it with chapters, cover and seeking.

## How it works

| Step | What happens | Code |
|---|---|---|
| Extract | chapters and clean text from EPUB or PDF | `pipeline/extract.py` |
| Narrate | Kokoro reads each chapter into a WAV | `pipeline/narrate.py` |
| Check | Whisper transcribes it and compares | `pipeline/verify.py` |
| Package | M4B with chapters and cover | `pipeline/narrate.py` |

| Folder | Content |
|---|---|
| `pipeline` | the steps above, planning and batch runners |
| `envs` | package lists for the two Python environments |
| `tests` | tests that need no graphics card or model |
| `design` | the script that draws the picture at the top |
| `docs` | [audio format](docs/audio-format.md), [things learned](docs/notes.md), [research](docs/research/README.md) |
| `scripts` | optional helper that pauses Folding@home during a run |

## Development

```bash
python3 -m venv venv && venv/bin/pip install -r requirements-test.txt
venv/bin/python -m unittest discover -s tests
python3 design/demo.py                           # redraw the animation
```

Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Contributing

Issues and pull requests are welcome; read [contributing](.github/CONTRIBUTING.md) first. Report security problems [privately](.github/SECURITY.md).

## Attribution

**Created by: Jakov Jakovac**

## Support

If this pipeline saves you money, you can [buy me a coffee on Ko-fi](https://ko-fi.com/jakovjakovac).

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/jakovjakovac)

## License

[AGPL-3.0](LICENSE). The models are not part of this repository and keep their own licenses; check them before sharing audio. Narrate only books you have the right to copy.
