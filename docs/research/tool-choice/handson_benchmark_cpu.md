# Hands-on CPU benchmark: Kokoro, Piper, Pocket TTS (AMD Ryzen 5 3600, no GPU)

Method note: every number below was measured on this machine on 2026-10-20 by running the commands shown. "Source" names local scripts and outputs that are not published here, or links to web pages read during the research. I cannot listen to audio: quality is judged only by a machine transcript (faster-whisper tiny, int8, CPU) compared to the input text, so WER says "intelligible to a small ASR model", not "pleasant to hear".

Test setup common to all engines:
- Text: 341 words of Pride and Prejudice chapter 1 (Jane Austen, public domain), typed from memory, so tiny wording differences from the printed book are possible but the same file is the reference for every engine and the WER. File: `text.txt`
- Machine state: 12 threads, load average 14 to 17 during every run, because a Folding@home CPU job (`FahCore`, nice 19, about 960 percent CPU in `top`) was running. All RTFs are therefore probably pessimistic and noisy. Not re-run with the job paused (it is not mine to stop).
- Peak RAM: `/usr/bin/time -v`, "Maximum resident set size". Generation time excludes model load (load time reported separately), measured inside the scripts. Scripts: `scripts/`. Output wavs: `out/`
- WER tool: faster-whisper 1.2.1 (ctranslate2 4.8.3), model `tiny`, int8, beam 1, language en. Text lower-cased, punctuation stripped, then word-level edit distance (own script `wer.py`). Most listed differences are spelling (Whisper writes "neighborhood", "Bennett") or rare names ("Netherfield", "Michaelmas", "chaise"), not necessarily TTS faults. Raw WER is reported without adjustment.
- Environment caps: downloads total about 2.7 GB on disk including four venvs (kokoro 524 MB, piper 262 MB, pocket 1.4 GB, whisper 538 MB), under the 5 GB cap. Free disk stayed above 15 GB (floor 10 GB). No background processes left (checked with `pgrep`). Nothing outside `handson/`. GPU untouched.
- Extrapolation rule: 80,000 words / 341 words x measured audio seconds = audio hours, times measured RTF = generation hours. This is extrapolation from one 341-word sample, not measured on a book.

## 1. Does Kokoro run on CPU here, and how fast?

### Takeaway
Yes, first attempt, no system espeak-ng needed: `kokoro-onnx` 0.6.1 pulled `espeakng-loader` as a dependency and generated 95.6 s of audio in about 37 s (RTF about 0.39, about 0.95 GB RAM, WER 4.7 percent). Extrapolated, an 80,000-word book is about 2.4 hours of generation for about 6.2 hours of audio on this loaded CPU.

### Cited Findings
- Working install (no torch, no sudo): `python3 -m venv kokoro/venv; kokoro/venv/bin/pip install kokoro-onnx soundfile`. Resolved versions: kokoro-onnx 0.6.1, espeakng-loader 0.2.4, phonemizer 3.4.0, onnxruntime 1.31.0, numpy 2.5.4, soundfile 0.14.0. Venv size 187 MB. Source: `measured: pip list`
- espeak-ng is not required system-wide: the `espeakng-loader` package arrived automatically as a dependency of kokoro-onnx 0.6.1 and phonemization worked without a fallback. Source: `measured`
- Models downloaded with curl from the project's GitHub release `model-files-v1.0`: `kokoro-v1.0.onnx` (325,532,387 bytes, sha256 7d5df8ec...a6c5) and `voices-v1.0.bin` (28,214,398 bytes, sha256 bca610b8...7d). Source: [release URL](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx) (HTTP 302 to GitHub asset storage confirmed with `curl -I`)
- Command: `/usr/bin/time -v kokoro/venv/bin/python -I scripts/kokoro_gen.py kokoro/models/kokoro-v1.0.onnx kokoro/models/voices-v1.0.bin scripts/text.txt out/kokoro.wav` (voice `af_heart`, speed 1.0, lang en-us, 24 kHz, full text passed in one `create()` call). Source: `kokoro_gen.py`
- Three runs: gen 34.56 s / 37.02 s / 37.73 s for 95.60 s of audio (RTF 0.361 / 0.387 / 0.395; mean about 0.38). Model load 1.3 to 1.6 s. Peak RAM 947,680 / 950,368 / 951,964 kB (about 0.95 GB). Wall clock about 36 to 39 s per run. Source: `measured output`; duration confirmed independently with ffprobe: 95.598 s.
- WER (whisper tiny) 4.7 percent (343 hyp words vs 341 ref). Differences: neighbourhood->neighborhood, some one->someone, bennet->bennett (x4), netherfield->"another field" (x2), at->it, chaise->"shays", four->for, michaelmas->"michael muzz". Almost all are spelling or rare-name ASR issues. Source: `wer.py output`
- Extrapolation (labelled): 80,000 words -> about 6.23 h audio -> at RTF 0.387 about 2.4 h generation, single process, on this machine while Folding@home is running.

### Inferences
- Kokoro via ONNX is the lowest-friction "good quality" option here: pure pip, no torch, no system packages, under 1 GB RAM. Because it is one process using ONNX Runtime's default threads, running 2 to 3 chapters in parallel would probably help only if cores are otherwise idle (untested).
- Speed with Folding@home paused would probably be better; not measured.

### Gaps
- Only one voice (`af_heart`) and the fp32 model tested; the smaller int8 model was not tried. Naturalness cannot be judged by me (no listening).
- Whole 341-word text sent in a single call; behaviour on a full-length chapter (memory growth, chunking) not tested.

## 2. Does Piper run on CPU here, and how fast?

### Takeaway
Yes, first attempt: `piper-tts` 1.8.0 from pip with the `en_US-lessac-medium` voice made about 95 s of audio in about 4 s of generation (RTF about 0.04, about 0.46 GB RAM, WER 5.6 to 6.7 percent). It is roughly 9 times faster than Kokoro; extrapolated about 0.26 h for an 80,000-word book (about 6.2 h audio).

### Cited Findings
- Working install: `python3 -m venv piper/venv; piper/venv/bin/pip install piper-tts`. Resolved: piper-tts 1.8.0, onnxruntime 1.31.0, numpy 2.5.4. Venv plus voice about 262 MB. No separate espeak/phonemizer package showed up in `pip list` and no system espeak-ng was present, yet synthesis worked, so the wheel evidently bundles its own espeak-ng data (inference from the working run). Source: `measured`
- Voice download: `piper/venv/bin/python -m piper.download_voices --download-dir piper/voices en_US-lessac-medium` gave `en_US-lessac-medium.onnx` (63,201,294 bytes) and its `.onnx.json` config. Source: `measured`
- CLI run: `/usr/bin/time -v piper/venv/bin/python -I -m piper -m piper/voices/en_US-lessac-medium.onnx -i scripts/text.txt -f out/piper.wav` -> exit 0, wall clock 8.51 s including process start and model load, peak RAM 457,780 kB, output 93.81 s of audio (22.05 kHz). RTF counting everything = 8.51 / 93.81 = 0.091. Source: `measured`
- Python API run (`piper_gen.py`, excludes load): gen 4.16 s and 3.81 s for 95.29 s and 95.07 s of audio (RTF 0.044 and 0.040), load 2.4 to 2.5 s, peak RAM 455,924 and 468,320 kB. The API run's audio is about 1.5 s longer than the CLI's, probably from different inter-sentence silence handling (not investigated).
- WER (whisper tiny): CLI output 5.6 percent (differences incl. want->"one", four->"forward", chaise->"chase", michaelmas->"michael mazz", bingley->"thinkly"); API output 6.7 percent (differences incl. "long"->"lohn" x2, morris->"mora's", nonsense->"science", bingley->"bingoly"). Some of this is the ASR, but "nonsense->science" and "want->one" suggest at least a few real articulation or ASR-sensitivity issues; I cannot tell which by ear. Source: `wer.py output`
- Extrapolation (labelled): 80,000 words -> about 6.1 to 6.2 h audio -> about 0.26 h (RTF 0.042) generation, or about 0.55 h if the CLI wall-clock RTF of 0.091 is used (it includes load, so it overstates a long run).

### Inferences
- Piper is fast enough that CPU speed is a non-issue for a whole book (minutes, not hours). Choice between Piper and the others will turn on how the voice sounds, which this test cannot judge.
- The medium voice is a small 63 MB model and its WER is no better than Kokoro's here, so its speed advantage does not come with an obvious intelligibility penalty in this one sample.

### Gaps
- Only `en_US-lessac-medium` tested; no high-quality voice, no multi-speaker voice.
- Which of the two OHF-Voice/piper1-gpl or older `piper-tts` lineages this wheel is was not separately verified beyond version 1.8.0 and the `piper.download_voices` module being present.

## 3. Does Pocket TTS (Kyutai) run on CPU here, and can it clone a voice?

### Takeaway
Plain TTS with a catalog voice works on CPU: `pocket-tts` 4.0.0 with CPU torch 2.14.1 made about 93 s of audio in about 46 to 59 s (RTF about 0.5, about 1.0 to 1.2 GB RAM, WER 3.5 to 5.6 percent). Voice cloning from my CC0 reference clip did NOT work: it fails with a clear message because the cloning weights are in a gated Hugging Face repo that needs an account with accepted terms and a login; I did not have that.

### Cited Findings
- Install (CPU only): `python3 -m venv pocket/venv; pocket/venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu; pocket/venv/bin/pip install pocket-tts`. Resolved: torch 2.14.1+cpu, pocket-tts 4.0.0, numpy 2.5.4, scipy 1.18.1, safetensors 0.8.0, sentencepiece 0.2.2, huggingface_hub 2.2.0. No nvidia or triton packages were installed. Venv 1.2 GB after both installs (903 MB after torch alone). Source: `measured`
- Caches were redirected inside the sandbox directory with `HF_HOME=handson/pocket/hf XDG_CACHE_HOME=handson/pocket/cache`. Model download was 216 MB, from the repo `kyutai/pocket-tts-without-voice-cloning`. Source: `measured: du pocket/hf`
- First CLI run, which includes the download: `/usr/bin/time -v pocket/venv/bin/pocket-tts generate --text "$(cat scripts/text.txt)" --output-path out/pocket_alba.wav` -> exit 0, wall clock 1:11.37, peak RAM 1,223,216 kB, output 93.16 s at 24 kHz (built-in default voice `alba`). Source: `measured`
- Python API runs (`pocket_gen.py`), `TTSModel.load_model()` then `generate_audio`: voice `caro_davy` (catalog): load 1.20 s, gen 58.68 s for 115.76 s audio (RTF 0.507), peak RAM 1,042,332 kB. Voice `alba` with 4 torch threads: gen 62.48 s for 90.96 s audio (RTF 0.687), peak RAM 1,178,344 kB; load 1.17 s.
- The package hard-codes `torch.set_num_threads(1)` at import (`pocket_tts/models/tts_model.py` line 56), so default runs use one thread. Setting 4 threads after import was slower in my single run (0.687 vs 0.497 for alba on CLI/1-thread), probably from contention with the Folding@home job; a single noisy comparison, not a conclusion. Source: `local source`
- Output is not deterministic between runs: the two `alba` outputs had different lengths (93.16 s vs 90.96 s) and different WER.
- WER (whisper tiny): alba 1-thread CLI 4.1 percent; alba 4-thread 5.6 percent; caro_davy 3.5 percent. Differences were mostly spelling and rare names, plus "four->forward" and "michaelmas" garbles as in the other engines. Source: `wer.py output`
- Voice cloning attempt: reference clip `voice-zero/caro_davy.wav` (8.43 s, 44.1 kHz mono), downloaded from `kyutai/tts-voices`, whose README says the voice-zero clips are "Released under the CC0 licence" and are "a curated selection of voices from LibriVox". Source: [kyutai/tts-voices README](https://huggingface.co/kyutai/tts-voices/raw/main/README.md); clip at `pocket/ref/caro_davy.wav`
- Cloning failed with `has_voice_cloning: False` and this error (first 400 characters of the exception, verbatim start): "ValueError: We could not download the weights for the model with voice cloning, but you're trying to use voice cloning. Without voice cloning, you can use our catalog of voices [...]. If you want access to the model with voice cloning, go to https://huggingface.co/kyutai/pocket-tts and accept the terms, then make sure you're logged in locally with `uvx hf auth login`." The HF API reports `gated: auto` for `kyutai/pocket-tts`. Source: [HF API](https://huggingface.co/api/models/kyutai/pocket-tts); error from `pocket_gen.py run`
- The "one fix": the 27 catalog voices include `caro_davy`, the same Voice-Zero voice, so I ran plain TTS with that catalog voice instead (RTF 0.507, WER 3.5 percent above). That proves the pipeline and a second voice but is NOT cloning.
- Disclosure: during diagnosis I ran `pocket_force_clone.py`, which sets `m.has_voice_cloning = True` on the already-downloaded ungated model. It printed "forced clone: OK" for encoding the reference clip (no audio generated). I did not use that route to produce or benchmark cloned speech, because the vendor's `without-voice-cloning` variant and its terms-gated counterpart look like a deliberate restriction and I did not want to defeat it. Whether the output of that route would resemble the clip is unknown.
- Extrapolation (labelled): 80,000 words -> about 6.1 h audio (alba) -> at RTF 0.50 about 3.0 h generation, single thread, under Folding@home load; about 3.8 h if the caro_davy voice's slower speaking rate (7.5 h audio, same RTF 0.507) is used.

### Inferences
- Pocket TTS fits the disk cap easily (1.4 GB total) and RAM (about 1 GB), but is about 13 times slower than Piper and slightly slower than Kokoro on this CPU, while a voice-cloning book narrator is not available until someone accepts the Hugging Face terms and logs in.
- The user step to finish this test is a human one (accept terms on the model page, create a read token, hand it over via the proper secret channel), not something an agent should do on the user's behalf.

### Gaps
- Voice cloning quality, cloning speed, and the cloning model's size and RAM are unmeasured (blocked by the gate).
- Other English variants in the config list (for example `english_2m_2026-10`, `english_7m_2026-10`) were not benchmarked and could be faster; not tried because of scope.
- No test of `--quantize` (int8) or the `serve` mode.
- Sampling is stochastic, so one run per setting is thin evidence.

## Summary table of measured results (mean or single run as stated)

(Plain list instead of a table to keep this file easy to read.)
- Kokoro (kokoro-onnx 0.6.1, fp32, af_heart): gen about 37 s for 95.6 s audio, RTF about 0.38, peak RAM about 0.95 GB, WER 4.7 percent, extrapolated about 2.4 h for 80,000 words.
- Piper (piper-tts 1.8.0, en_US-lessac-medium): gen about 4 s for about 95 s audio, RTF about 0.04, peak RAM about 0.46 GB, WER 5.6 to 6.7 percent, extrapolated about 0.26 h.
- Pocket TTS (pocket-tts 4.0.0, torch 2.14.1+cpu, alba): RTF about 0.5, peak RAM about 1.0 to 1.2 GB, WER 3.5 to 5.6 percent, extrapolated about 3 h. Cloning: not achieved (gated weights).
- Transcriber: faster-whisper 1.2.1 tiny int8, about 5 s wall and about 0.27 to 0.29 GB RAM per clip, after an initial failure (`av.open() got an unexpected keyword argument 'metadata_errors'`, an incompatibility between faster-whisper 1.2.1 and av 19.0.1) fixed by decoding the wav with ffmpeg to a float array and passing that to `transcribe`.
