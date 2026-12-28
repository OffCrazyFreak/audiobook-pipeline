# Running a full-chapter abogen audiobook test on this machine (GTX 1060, Oct 2026)

Source tags: [venv] = read in <work-folder>/handson/abogen/venv/lib/python3.12/site-packages (abogen 1.3.1). All venv facts were read from source or queried with read-only commands; abogen was never started, nothing downloaded, GPU not initialised.

## Is there a true headless CLI, and can the web UI be scripted?

### Takeaway
There is no headless CLI. `abogen-cli` and `abogen-web` are the same function (`abogen.webui.app:main`), which starts the Flask web server (default 0.0.0.0:8808). There is no JSON "create job" endpoint; jobs are created through a multi-step form wizard that can be driven by curl, but driving it through the T3 browser is the lower-risk route.

### Cited Findings
- Entry points: `abogen-cli = abogen.webui.app:main`, `abogen-web = abogen.webui.app:main`, `abogen-pyqt`/`abogen` = PyQt GUI. [venv] abogen-1.3.1.dist-info/entry_points.txt
- README: "Run abogen-cli to see detailed error messages" (it is just the web server with console logging); web UI at http://localhost:8808. — [GitHub README](https://github.com/denizsafak/abogen)
- `main()` reads ABOGEN_HOST (default 0.0.0.0), ABOGEN_PORT (8808), ABOGEN_DEBUG. [venv] webui/app.py
- Blueprints: `/` (main wizard), `/jobs`, `/settings`, `/voices`, `/overrides`, `/find-books`, `/api`. `/api` only has voice-profile, speaker-preview, calibre/audiobookshelf, llm and normalization-preview routes; no job creation. [venv] webui/app.py, webui/routes/api.py
- Wizard routes (webui/routes/main.py): `POST /wizard/upload` (multipart, field `file` or `source_file`, plus form fields `language`, `voice`, `speed`, `subtitle_mode`, `chunk_level`, `voice_profile`, `generate_epub3`), `POST /wizard/update` (fields `pending_id`, `step`=book|chapters|entities, `next_step`), `POST /wizard/finish` (field `pending_id` + chapter fields), `POST /wizard/cancel`.
- JSON mode: add `?format=json` or header `Accept: application/json` to wizard calls; responses are JSON with the pending job payload (wants_wizard_json in routes/utils/form.py). `/wizard/finish` returns `{"status":"submitted","job_id":...}`. [venv]
- Chapter selection form fields: `chapter-{index}-enabled=on` (anything else means disabled), optional `chapter-{index}-title`, `chapter-{index}-voice`. Indices are the 0-based order in the extracted chapter list. [venv] routes/utils/form.py ~line 350
- Output format, subtitle format, GPU flag, silence between chapters, save mode are NOT per-job form fields: they come from saved settings (`settings["output_format"]`, `use_gpu`, `silence_between_chapters`, `save_mode`, ...). Only `language`, `voice`, `speed`, `subtitle_mode`, `chunk_level`, `generate_epub3`, intro/outro flags are read from the form. [venv] routes/utils/form.py lines ~784-860
- Job status/downloads: `GET /jobs/<id>`, `/jobs/<id>/logs`, `/jobs/<id>/logs/stream`, `/jobs/<id>/download/<file_type>`, `/jobs/partial`, `POST /jobs/<id>/cancel`. [venv] routes/jobs.py
- EPUB TOC for this book (from OEBPS/_toc_ncx_.ncx): flat list; Chapter 1 = 'Chapter 1' (ch01), 'Introduction' (cha01), 'Overview' (cha02), 'The Roots of Discontent' (cha03), 'The Shields of Culture' (cha04), 'Reclaiming Experience' (cha05), 'Paths of Liberation' (cha06); then 'Chapter 2' (ch02). Preceded by Cover, Title Page, Dedication, Contents, Preface. So 7 consecutive entries; with the preface block ahead they are probably indices 5 to 11 but confirm in the chapter screen (not verified how abogen splits the spine).
- `should_preselect_chapter` auto-disables "supplement" chapters by a heuristic score (front/back matter), and open issue #147 reports real chapters being unselected in the web UI. Always check the checkboxes by eye. [venv] form.py; [Issue 147](https://github.com/denizsafak/abogen/issues/147)
- M4B is forced to a single merged file ("Forcing merged output for m4b format"), encoded by piping to ffmpeg `-c:a aac -b:a 192k -movflags +faststart`, then chapters and metadata are embedded via ffmetadata and mutagen. [venv] webui/conversion_runner.py lines ~1749, 2599, 1429-1510
- System ffmpeg exists (/usr/bin/ffmpeg 6.1.1). abogen calls `static_ffmpeg.add_paths(weak=True)`, which returns early if ffmpeg and ffprobe are already on PATH, so no ffmpeg download. [venv] static_ffmpeg/_add_paths.py lines 22-26 (ffprobe presence not separately checked, `which ffmpeg` found; run `which ffprobe` before starting)

### Inferences
- Recommended: start `abogen-web` bound to 127.0.0.1, pre-write config.json (output m4b, GPU on), then in the T3 browser upload flow.epub, tick the 7 chapter-1 entries, set voice af_heart, speed 1.25, subtitles Disabled, and press start. Curl is feasible (upload with `?format=json`, read `chapters` from the JSON, POST `/wizard/finish` with `chapter-N-enabled=on` for 7 indices) but the exact JSON shape and the chunk/entity steps were not exercised, so treat it as a fallback.
- The user is remote with only the T3 browser, which can open 127.0.0.1, so the UI route is natural; progress can be polled with curl `/jobs/partial` or `/jobs/<id>/logs` from the terminal.

### Gaps
- Did not run the server, so the JSON payload keys and whether `/wizard/finish` alone suffices (without a `/wizard/update` chapters step) are unverified.
- Did not parse flow.epub through abogen's extractor, so chapter indices are unconfirmed.

## Does abogen need system espeak-ng?

### Takeaway
No for English with this install: misaki loads libespeak-ng from the `espeakng_loader` wheel. The README still says to install espeak-ng system-wide, but that is conservative; missing system espeak is not fatal in the code path.

### Cited Findings
- README: "espeak-ng: Required on all platforms ... install before Abogen". — [GitHub README](https://github.com/denizsafak/abogen)
- misaki/espeak.py calls `EspeakWrapper.set_library(espeakng_loader.get_library_path())` and `set_data_path(espeakng_loader.get_data_path())`. The venv contains espeakng_loader with libespeak-ng.so.1.52.0 and espeak-ng-data. [venv] misaki/espeak.py; `ls site-packages/espeakng_loader`
- In kokoro/pipeline.py, for lang_code 'a'/'b' the espeak fallback is built in try/except; on failure it logs "EspeakFallback not Enabled: OOD words will be skipped" and continues with fallback=None, and `en.G2P(..., unk='')`. [venv] kokoro/pipeline.py lines ~106-113
- espeak is only essential for non-English languages (`EspeakG2P`). [venv] same file
- abogen's own source has no espeak references. [venv] grep

### Inferences
- Expected: works with the bundled library. Worst case: out-of-dictionary words (rare names, jargon) are skipped silently rather than crashing; check the log for "EspeakFallback not Enabled".

### Gaps
- Not tested that the bundled .so loads here (would need importing misaki.espeak, which is safe but was not run).

## Will Kokoro run on a GTX 1060 (sm_61) with torch 2.14.1+cu126? Any fp16?

### Takeaway
Very likely yes. The wheel ships sm_60 cubins, which run on sm_61, and abogen/kokoro use no fp16/bf16. Speed is unmeasured; public numbers for a 1060 are only guesses.

### Cited Findings
- `torch.cuda.get_arch_list()` in this venv returns ['sm_50','sm_60','sm_70','sm_75','sm_80','sm_86','sm_90'] (torch 2.14.1+cu126, CUDA 12.6). [venv] queried with `python -I` (reads build flags, does not init the GPU)
- A cubin runs on same-major, equal-or-higher-minor devices, so sm_60 runs on 6.1. A GitHub issue shows a torch cu126 wheel with exactly this arch list and no sm_61 running on a GTX 1080 Ti (CC 6.1) at 9.21 TFLOP/s FP32. — [Laplace issue 1025](https://github.com/SaltyPatron/Laplace/issues/1025); rule per [NVIDIA Pascal compatibility guide](https://docs.nvidia.com/cuda/archive/11.0_GA/pascal-compatibility-guide/index.html)
- Pascal sm_60 support was dropped from torch cu128+ builds (2.8 onward), which is why cu126 is the right build for this card; CUDA 13 drops Pascal. — [Qualiteg compatibility table](https://journal.qualiteg.com/pytorch_and_supported_gpu_version/)
- "no kernel image" errors on Pascal are reported for wheels that lack sm_60/sm_61 entirely (e.g. voicebox cu12x build). — [voicebox issue 594](https://github.com/jamiepine/voicebox/issues/594)
- abogen device selection: `_select_device()` returns "cuda" (or "mps" on Apple Silicon); no dtype/half/autocast/bfloat16 anywhere in abogen (non-PyQt) or in the settings. `KPipeline(lang_code, repo_id="hexgrad/Kokoro-82M", device=device)`; on `RuntimeError` containing "CUDA" abogen logs "CUDA initialization failed, falling back to CPU". [venv] webui/conversion_runner.py ~1585-1606, 2455-2467; grep for half|fp16|autocast returned nothing relevant
- `check_cuda.py` only prints `torch.cuda.is_available()`; `is_nvidia.py` uses gpustat for GTX/RTX name keywords. [venv]
- Existing abogen CUDA issues (#24, #32, #129) are Windows/Blackwell or mis-selected torch builds, none about Pascal. — [Issue 24](https://github.com/denizsafak/abogen/issues/24), [Issue 32](https://github.com/denizsafak/abogen/issues/32), [Issue 129](https://github.com/denizsafak/abogen/issues/129)
- No measured Kokoro benchmark for a GTX 1060 exists in what I found; marketing pages claim 10-30x realtime for mid-range cards, flagged unreliable. — [texttolab](https://texttolab.com/blog/kokoro-tts-review), [GigaGPU](https://gigagpu.com/kokoro-vs-xtts-v2-low-latency-tts/)
- Kokoro VRAM use is a few GB at most; the card has 6144 MiB with 440 MiB currently used by Folding@home (nvidia-smi, memory only).

### Inferences
- Because GPU is shared with Folding@home, expect lower throughput than an idle card; measure and report both audio duration / wall time.
- If CUDA init fails, abogen silently continues on CPU (Ryzen 5 3600), so verify in the job log which device was used; confirm GPU use with `nvidia-smi` memory growth during the run.

### Gaps
- Actual speed unknown until run. Whether Folding@home must be paused is a user decision.

## Recommended settings for a good audiobook, known 1.3.x bugs

### Takeaway
Defaults are sensible. Change: output m4b, subtitle mode Disabled, voice af_heart, speed 1.25, chunk level paragraph, keep normalization on, skip LLM. Watch known issues around chapter markers, auto-unselected chapters and spaCy model download.

### Cited Findings
- Defaults: output_format "wav" (must change to m4b), subtitle_format srt, use_gpu True, chunk_level "paragraph" (alt "sentence"), silence_between_chapters 2.0 s, chapter_intro_delay 0.5 s, read_title_intro False, read_closing_outro True, normalize_chapter_opening_caps True, auto_prefix_chapter_titles True, max_subtitle_words 50, default_voice = first of VOICES_INTERNAL (af_alloy, so af_heart must be chosen). [venv] routes/utils/settings.py settings_defaults; constants.py
- Normalization defaults all True except internet_slang False: numbers to words, currency, titles (Dr., St.), footnote removal, terminal punctuation, caps-in-quotes, contraction expansion, apostrophe mode "spacy", year style "american". [venv] same file
- LLM normalization (`normalization_apostrophe_mode: "llm"`, `llm_base_url`) needs an external OpenAI-compatible server; skip. [venv] normalization_settings.py, llm_client.py
- The spaCy model `en_core_web_sm` is NOT in the venv (only spacy 3.8.16). In "spacy" mode abogen tries `spacy.cli.download` at run time (network, ~12 MB, installed into the venv via pip, which exists: pip 26.2.2). Fall back is a sentencizer on failure. [venv] spacy_utils.py lines 85-115; `ls site-packages`
- Kokoro weights are not in the HF cache here (only pocket-tts and canary entries under ~/.cache/huggingface/hub); first run will download hexgrad/Kokoro-82M (~330 MB, size from my background knowledge, not verified) and the voice file(s) via `ensure_voice_assets`. [venv] voice_cache.py, `ls ~/.cache/huggingface/hub`
- Word-level subtitles English only; subtitles unnecessary for this test. — [GitHub README](https://github.com/denizsafak/abogen)
- Open 1.3.x issues of interest: #143 crash at "Initializing TTS pipeline" when chapter markers present (Windows, unresolved; workaround remove markers; run abogen-cli for the error); #147 chapters wrongly unselected (web UI); #209 very slow opening of large epub; #197 "/ɪz/" possessive phoneme hint splits the word in audio (relates to `normalization_phoneme_hints`/sibilant possessives; disable those two if you hear "boss iz"); #154 alphanumeric metadata spoken as letters; #169 charmap codec error. — [Issues list](https://github.com/denizsafak/abogen/issues), [Issue 143](https://github.com/denizsafak/abogen/issues/143)
- Blog write-ups recommend M4B with chapter markers plus metadata for single-file audiobooks. — [mybyways](https://mybyways.com/blog/kokoro-tts-and-abogen-on-windows/), [ai-tldr](https://ai-tldr.dev/tools/abogen/)

### Inferences
- Reading the title intro: with "Chapter 1" and section titles as separate TOC entries, expect each section title to be announced and a 2 s gap between sections (silence_between_chapters). Acceptable for a test; set `silence_between_chapters` to about 1.0 if too slow-paced.
- Speed 1.25 is a Kokoro per-job speed parameter, not post-processing.
- Setting `normalization_phoneme_hints` false and `normalization_apostrophes_sibilant_possessives` false is a precaution against #197, not verified to cure it.

### Gaps
- No Reddit/forum thread with real settings advice was found (search returned only blogs and docs). No numeric quality comparison of chunk_level.

## Where outputs and caches go, keeping everything under handson/

### Takeaway
Set ABOGEN_TEMP_DIR, ABOGEN_SETTINGS_DIR, ABOGEN_OUTPUT_DIR, ABOGEN_UPLOAD_ROOT (and HF_HOME) under handson/abogen_run/. Audio is streamed straight into ffmpeg, so there is no large intermediate WAV.

### Cited Findings
- Settings/config.json + queue state: ABOGEN_SETTINGS_DIR (queue in `<settings>/queue/queue_state.json`, secret key file there too). Default otherwise ~/.config/abogen if it exists, else platformdirs. [venv] utils.py get_user_settings_dir; webui/service.py `_determine_state_path`
- Cache root: ABOGEN_TEMP_DIR; abogen then sets XDG_CACHE_HOME to it and HF_HOME to `<temp>/huggingface` only if those are unset (neither is set in this shell; env check showed none). So the Kokoro model lands under ABOGEN_TEMP_DIR/huggingface. [venv] utils.py get_user_cache_root `_configure_cache_env`
- Uploads: ABOGEN_UPLOAD_ROOT (default `<cache>/web/uploads`). Outputs: ABOGEN_OUTPUT_DIR or legacy ABOGEN_OUTPUT_ROOT. When an output override is set, default save_mode becomes "default_output" ("Use default save location") which writes to `<output>/<name>.m4b`; with project-layout wrapper folder `<timestamp>_<name>` possible (`_prepare_project_layout`). Otherwise the default is "save next to input file", i.e. in the uploads dir. [venv] webui/app.py, routes/utils/settings.py, conversion_runner.py `_prepare_output_dir`
- Voice cache override: ABOGEN_VOICE_CACHE_DIR. spaCy model installs into the venv (site-packages). ffmpeg cache path `<cache>/ffmpeg` is unused when system ffmpeg is present. [venv] voice_cache.py, conversion_runner.py
- HF_HOME note: ~/.cache/huggingface already holds other models; setting HF_HOME elsewhere means a fresh ~330 MB download rather than reuse, but keeps it under handson/ and is easy to delete. Disk: 7.5 GB free; venv is 7.6 GB; m4b of ~10,000 words (about 1 h 10 min at 1.25x, my estimate) at 192 kbps is roughly 100 MB.

### Inferences
- Peak extra disk need is under 1 GB (model, voice, spaCy, m4b), safe within 7.5 GB.

### Gaps
- Whether the upload copy of the 400 MB-limit EPUB duplicates the source (small here).

## Step-by-step commands (fish shell; none of this was executed)

Pre-check: `which ffmpeg ffprobe` (both needed for abogen's weak ffmpeg path) and `nvidia-smi` for free VRAM.

1. Set up directories and environment (fish):
```
set H <work-folder>/handson
mkdir -p $H/abogen_run/{settings,cache,uploads,outputs}
set -x ABOGEN_SETTINGS_DIR $H/abogen_run/settings
set -x ABOGEN_TEMP_DIR $H/abogen_run/cache
set -x ABOGEN_UPLOAD_ROOT $H/abogen_run/uploads
set -x ABOGEN_OUTPUT_DIR $H/abogen_run/outputs
set -x ABOGEN_HOST 127.0.0.1
set -x ABOGEN_PORT 8808
```
2. Pre-seed settings (keys from settings_defaults; unknown keys fall back to defaults):
```
echo '{"output_format":"m4b","use_gpu":true,"save_mode":"default_output","subtitle_format":"srt","default_voice":"af_heart","silence_between_chapters":1.0,"chunk_level":"paragraph"}' > $H/abogen_run/settings/config.json
```
3. Start the server in the background with a log: `$H/abogen/venv/bin/abogen-cli > $H/abogen_run/server.log 2>&1 &` (abogen-cli and abogen-web are identical; server.log shows the device message, espeak warning, model/spaCy download).
4. Open http://127.0.0.1:8808 in the T3 browser. Upload `$H/book/flow.epub`. On the book step set Language American English (code `a`), Voice af_heart, Speed 1.25, Subtitle mode Disabled, Chunk level Paragraphs; continue.
5. Chapters step: untick everything, tick the 7 entries Chapter 1, Introduction, Overview, The Roots of Discontent, The Shields of Culture, Reclaiming Experience, Paths of Liberation. Skip the entities step (or leave defaults), then Start.
6. Monitor from terminal: `tail -f $H/abogen_run/server.log`, `curl -s http://127.0.0.1:8808/jobs/partial | head`, and `nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv -l 5` to confirm GPU use. The job log page (`/jobs/<id>/logs`) states the device and any CUDA fallback.
7. Measure speed: note job start and end timestamps from the job page/log, then `ffprobe -v error -show_entries format=duration -of csv=p=0 <output>.m4b` and compute realtime factor = audio seconds / wall seconds. Verify chapters: `ffprobe -v error -show_chapters -of compact <output>.m4b` (expect 7 chapters).
8. Cleanup: `kill %1`, then delete `$H/abogen_run/cache` (model) when finished if disk is needed.

Curl fallback (unverified shape): `curl -s -F file=@$H/book/flow.epub -F language=a -F voice=af_heart -F speed=1.25 -F subtitle_mode=Disabled "http://127.0.0.1:8808/wizard/upload?format=json"` returns the pending job and chapters; then `curl -s -X POST "http://127.0.0.1:8808/wizard/finish?format=json" -d pending_id=<id> -d chapter-5-enabled=on ...` for the seven indices.

### Gaps
- If Folding@home must be paused for a fair speed number, that is the user's call. If CUDA fails, run once with `"use_gpu": false` to get the CPU baseline.
