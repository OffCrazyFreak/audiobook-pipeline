# Next voice-cloning engines to test on a GTX 1060 6 GB with 7.5 GB free disk (as of 2026-10-21)

Method note: sizes below come from Hugging Face tree API calls and PyPI/GitHub API calls made this session (read-only). Nothing was installed or downloaded, and the GPU was not touched. Anything marked "unverified" is a hypothesis.

## Which one or two GPU cloning engines are the best next test, with disk, VRAM and Pascal evidence?

### Takeaway
Test OmniVoice first through the audio.cpp Vulkan-portable prebuilt (about 75 MB binary plus a 1.35 GB Q8 GGUF, no torch, no CUDA toolkit), and Chatterbox (original, 0.5B) second in a hardlink-cloned copy of the abogen venv (about 3.2 GB weights), because it is the only candidate with a first-hand GTX 1060 report. VoxCPM2, IndexTTS2 and PyTorch Qwen3-TTS do not fit this card or this disk sensibly. Both picks together are about 5 GB of new disk.

### Cited Findings
Disk footprints (weights as loaded by each engine):
- Chatterbox original: the loader fetches only ve.safetensors (5.7 MB), t3_cfg.safetensors (2129.7 MB), s3gen.safetensors (1056.5 MB), tokenizer.json, conds.pt, so about 3.2 GB, even though the repo totals 13.9 GB (multilingual and v3 files) — [tts.py loader](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/src/chatterbox/tts.py), [HF tree](https://huggingface.co/api/models/ResembleAI/chatterbox/tree/main)
- Chatterbox Turbo (350M, English only) downloads `*.safetensors`: s3gen 1056.5 + s3gen_meanflow 1064.9 + t3_turbo_v1 1915.5 + ve 5.7, about 4.04 GB, so Turbo is bigger on disk than the original. Nano (110M) is about 2.9 GB (t3_nano_v1 869.9 MB with the same two S3Gen files) — [tts_turbo.py](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/src/chatterbox/tts_turbo.py), [turbo tree](https://huggingface.co/api/models/ResembleAI/chatterbox-turbo/tree/main), [nano tree](https://huggingface.co/api/models/ResembleAI/chatterbox-nano/tree/main)
- OmniVoice (Qwen3-0.6B based): model.safetensors 2450.3 MB plus audio_tokenizer 805.7 MB, 3.27 GB total. audio.cpp GGUF: omnivoice-q8_0.gguf 1350.3 MB, f16/bf16 1639.6 MB — [HF tree](https://huggingface.co/api/models/k2-fsa/OmniVoice/tree/main?recursive=true), [audio.cpp GGUF repo](https://huggingface.co/audio-cpp/audio.cpp-gguf)
- VoxCPM2 (2B): model.safetensors 4580.1 MB + audiovae 377 MB = 4.96 GB; GGUF Q8 2955 MB. README says about 8 GB VRAM; VoxCPM1.5 ~6 GB, 0.5B ~5 GB — [HF tree](https://huggingface.co/api/models/openbmb/VoxCPM2/tree/main?recursive=true), [VoxCPM README](https://github.com/OpenBMB/VoxCPM)
- Qwen3-TTS 0.6B Base: 1829.3 MB + speech tokenizer 682.3 MB = 2.52 GB; audio.cpp GGUF Q8 1991 MB (0.6B) and 2695 MB (1.7B Q8) — [HF tree](https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-0.6B-Base/tree/main?recursive=true), [audio.cpp GGUF repo](https://huggingface.co/audio-cpp/audio.cpp-gguf)
- IndexTTS-2: 5.90 GB (gpt.pth 3485 MB, s2mel 1202 MB, qwen emotion 1192 MB); GGUF Q8 3634 MB. Pascal sm_60/61 users get "no kernel image" on its default cu128 torch (needs cu126), and a 6 GB RTX 4050 user found it too slow — [HF tree](https://huggingface.co/api/models/IndexTeam/IndexTTS-2/tree/main?recursive=true), [index-tts #530](https://github.com/index-tts/index-tts/issues/530), [#432](https://github.com/index-tts/index-tts/issues/432)
- Pocket TTS (for comparison): english model.safetensors 219 MB; newer variants now exist in the repo (english_2026-09, english_2026-09_24l 1304 MB with 24 layers, english_drifting_26-09 217 MB, tiny english_2m/7m/18m 2026-10) — [HF tree](https://huggingface.co/api/models/kyutai/pocket-tts/tree/main?recursive=true). Which variant installed 4.0.0 uses by default is unverified.
- audio.cpp v0.9.2 (2026-10-15) and v0.9.2-drama3-base-small (2026-10-19) ship `ubuntu-x64-vulkan-portable.tar.gz` (73.6 MB / 74.8 MB bin; lib 38.6 MB) and `ubuntu-x64-cuda12.8-colab.tar.gz` (226 MB bin) plus a 787 MB cudart archive — [release assets](https://api.github.com/repos/0xShug0/audio.cpp/releases). Earlier notes: Ubuntu CUDA prebuilts target 75;80;86;89;90 only, so skip CUDA; Vulkan-portable is the non-AVX-512 build (`gap_pascal_reports.md`).
- This machine has an NVIDIA Vulkan ICD (/usr/share/vulkan/icd.d/nvidia_icd.json) and vulkaninfo installed (local check; no GPU query was run).

VRAM and Pascal evidence:
- audio.cpp measured peak VRAM (Q8, offline, card not named): chatterbox 4309 MiB, omnivoice 3157, qwen3_tts (1.7B) 6397, pocket_tts 1932; long-form omnivoice 3069, chatterbox 4554 — [audio.cpp gguf_q8_performance.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/reports/gguf_q8_performance.md) (from earlier notes). So OmniVoice and Chatterbox fit 6 GB; Qwen3 1.7B and VoxCPM2 do not.
- audio.cpp's `chatterbox_turbo` family explicitly does NOT support custom voice cloning yet (status "testing", built-in voice only), and the docs list only a Turbo GGUF family; the 2088 MB `Chatterbox-GGUF/chatterbox-q8_0.gguf` exists in the GGUF repo but its docs page was not among those I read, so audio.cpp cloning with original Chatterbox is unverified — [chatterbox_turbo.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/chatterbox_turbo.md)
- audio.cpp OmniVoice and Qwen3-TTS Base both document cloning via `--voice-ref` (+ `--reference-text`) — [omnivoice.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/omnivoice.md), [qwen3_tts.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen3_tts.md)
- Pascal data for OmniVoice: issue #9 user got it running on a Pascal GPU with torch 2.6.0+cu126, transformers 5.3.0, `pip install omnivoice --no-deps` (GPU model and speed not given); maintainer then loosened the torch pin; #264 (P40) says untested — [OmniVoice #9](https://github.com/k2-fsa/OmniVoice/issues/9), [#264](https://github.com/k2-fsa/OmniVoice/issues/264). audio.cpp GTX 1080 Ti OmniVoice Q8 issue #227 got it working after a toolchain fix (CUDA, not Vulkan) — [issue #227](https://github.com/0xShug0/audio.cpp/issues/227)
- Pascal data for Chatterbox: GTX 1060 6 GB, Windows, 8 GB RAM, "mostly flawless", about 15 s per sentence, about 5 GB VRAM, random 200+ s stalls when VRAM hits 6 GB and system RAM maxes out — [chatterbox #508](https://github.com/resemble-ai/chatterbox/issues/508). Turbo on a GTX 1070: warm RTF 0.49-0.73 — [Ordo-AI-Stack PR #374](https://github.com/AlienWalker1995/Ordo-AI-Stack/pull/374)
- Pascal data for Qwen3-TTS: PyTorch on a Tesla P40 gave RTF 7.33 because bf16 is promoted to fp32 — [tinycomputers.io](https://tinycomputers.io/posts/the-real-cost-of-running-qwen-tts-locally-three-machines-compared.html). ggml/Vulkan 0.6B Q8_0 was RTF 0.277 on an RTX 2080 and used 1.33 GB on a GTX 1070 (no 1070 speed) — [speech.cpp #114](https://github.com/nyosegawa/speech.cpp/issues/114)
- License split: OmniVoice code is Apache-2.0 but the model weights are CC-BY-NC (training data such as Emilia). GitHub's API and HF card front matter disagree on the headline licence, so read the README License section. Fine for personal testing, not for selling audiobooks — [OmniVoice HF README, License section](https://huggingface.co/k2-fsa/OmniVoice/raw/main/README.md)

Can Chatterbox run in the existing torch 2.14.1+cu126 abogen venv?
- Installed in abogen venv (checked with `python -I -m pip list`): torch 2.14.1+cu126, transformers 5.20.2, numpy 2.5.4, safetensors 0.8.0, tokenizers 0.23.3, soundfile 0.14.0, spacy 3.8.16; no torchaudio, librosa, diffusers, conformer, s3tokenizer. Python 3.12.3. The venv is 7.6 GB: torch 1.7 GB, nvidia 3.6 GB, triton 0.9 GB.
- chatterbox-tts 0.1.7 pins numpy<2 (py<3.13), torch==2.6.0, torchaudio==2.6.0, transformers==5.2.0, diffusers==0.29.0, safetensors==0.5.3, librosa==0.11.0, conformer==0.3.2, gradio==6.8.0 — [pyproject.toml](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/pyproject.toml). The torch pin is a pin, not a code requirement: issues #173 and #488 (both open) ask to relax it, and the README says versions are pinned only "for consistency" — [chatterbox issues](https://github.com/resemble-ai/chatterbox/issues/173), [README](https://github.com/resemble-ai/chatterbox#installation)
- The code imports torchaudio in s3gen.py (`ta.transforms.Resample`) and xvector.py (`torchaudio.compliance.kaldi`) — [s3gen.py](https://github.com/resemble-ai/chatterbox/blob/master/src/chatterbox/models/s3gen/s3gen.py). PyPI's newest torchaudio is 2.11.0 and the cu126 index's newest is also 2.11.0 (checked), so there is no torchaudio built for torch 2.14. OmniVoice also imports torchaudio at the top of models/omnivoice.py — [omnivoice.py](https://github.com/k2-fsa/OmniVoice/blob/master/omnivoice/models/omnivoice.py)
- Library sizes: resemble-perth 1.0.1 wheel 34 MB, diffusers 6.1 MB, librosa 0.3 MB, s3tokenizer 0.2 MB (PyPI JSON).

### Inferences
- Sharing the torch install is possible without extra disk by hardlinking: `cp -al abogen/venv cb_venv` on the same filesystem (both are under ~, one device, verified by `df`). pip replaces files rather than editing them in place, so changes in the copy should not alter abogen's files (reasoning, unverified). Use `python -m pip` from the copy because bin/ shebangs still point to the old path. A plain `--system-site-packages` venv does not see another venv's packages; a `.pth` file would, but then a stray pip install could modify abogen.
- What probably breaks, in order of likelihood (all hypotheses until tried): (1) torchaudio 2.11 against torch 2.14.1 may fail on import or on a C++ op (the two functions used are mostly Python, so it may work); (2) numpy 2.5 vs chatterbox code written for numpy 1.x; (3) transformers 5.20 vs the 5.2 pin used in Llama-backbone code; (4) diffusers 0.29 against torch 2.14. Mitigation if torchaudio 2.11 fails: use the OmniVoice #9 recipe (torch 2.6.0+cu126 in a separate venv) but that costs about 3.5 GB of disk and breaks the budget, so then fall back to audio.cpp for everything.
- The GTX 1060 (GP106) runs fp16 at a tiny fraction of its fp32 rate (from general Pascal knowledge, not verified this session). OmniVoice's README example uses `dtype=torch.float16`; here prefer `torch.float32`: 2.45 GB weights appear to be fp32 already, so fp32 is about 2.5 GB plus the tokenizer, which fits.
- OmniVoice has the best quality per GB and is a stronger cloner than Pocket (see next section); Chatterbox is the only candidate with a first-party 1060 report and is the most common audiobook base, which makes it the best second.
- VoxCPM2 is the strongest rejected candidate: SIM 70.9 but RTFx 1.79 on a modern GPU, 4.96 GB on disk, README 8 GB VRAM; in fp32 on this card the 2B model would need more than 6 GB. IndexTTS2 and PyTorch Qwen3-TTS are rejected for the evidence above.

### Gaps
- No RTF for any of these on a GTX 1060 (only the 1060 Chatterbox ~15 s/sentence anecdote).
- Whether audio.cpp Vulkan works on this Pascal driver 580 for OmniVoice is unmeasured; the only Vulkan-on-Pascal data is speech.cpp on a GTX 1070 (ASR speed, TTS memory).
- Layout of the extracted audio.cpp bin archive (binary name, whether the lib archive is also needed) was not inspected because nothing may be downloaded; the docs use `audiocpp_cli`.
- Whether audio.cpp's `chatterbox-q8_0.gguf` supports cloning is unknown.

## Is Pocket TTS quality competitive for cloning, and would a bigger model justify the disk and effort?

### Takeaway
Pocket TTS is competitive on intelligibility and stability but clearly behind on speaker similarity: the Hugging Face Open TTS Leaderboard gives it SIM 46.7 against 72.0 (OmniVoice), 70.9 (VoxCPM2), 69.3 (Qwen3-TTS 1.7B Base) in the same English cloning table. A bigger model is justified only if you care that the narrator sounds like the donor; if you only need a pleasant stable voice, Pocket already meets it at RTF 0.4 on CPU.

### Cited Findings
- HF Open TTS Leaderboard, English cloning (Seed-TTS + CV3-Eval), avg WER / SIM: OmniVoice 1.18 / 71.98; Qwen3-TTS-1.7B-Base 1.29 / 69.33; Pocket TTS 1.39 / 46.70; VoxCPM2 2.23 / 70.87; IndexTTS-2.5 1.79 / 56.29; Higgs-3 1.05 / 64.69 — recorded from the leaderboard in `gap_leaderboards.md`, source [HF Space](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard), [HF blog](https://huggingface.co/blog/open-tts-leaderboard)
- Chatterbox is absent from that two-dataset cloning table; in the Seed-TTS-only cloning view it has WER 1.07 and SIM 59.51 (rank 10 of 19) versus VoxCPM2 SIM 72.72, same Space (see note above). The two tables are different datasets, so compare only within one table. On Artificial Analysis Controlled Voice Arena (same 8 cloned voices) Chatterbox scored 931, XTTS v2 827 — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/arena) (via earlier note)
- Pocket TTS README: the output reproduces the audio quality of the sample, so Kyutai recommends cleaning the sample first (Adobe Podcast Enhance suggested) — [pocket-tts README](https://github.com/kyutai-labs/pocket-tts)
- Anecdotes from a Hacker News thread: one commenter called it similar to Chatterbox in realism at half the speed with no GPU, another said cloning worked better than expected, another doubted any zero-shot model matches fine-tuned speaker similarity — [HN 46628329](https://news.ycombinator.com/item?id=46628329). These are impressions, not measurements.
- No head-to-head Pocket vs Chatterbox similarity measurement was found by search; the GEPARD paper (arXiv 2609.04222) compares Chatterbox, OmniVoice, Qwen3-TTS, VoxCPM2 on Seed-TTS SIM but does not include Pocket — [arXiv](https://arxiv.org/pdf/2609.04222) (search snippet only, numbers not read).

### Inferences
- The 25-point SIM gap is large enough to hear as "sounds like a similar person" versus "sounds like the donor", which matters only for an owner-voice narrator. For donated CC0 voices used as a plain narrator, the gap is not worth 1.5 to 3 GB plus setup, unless the Pocket results have audible instability over a full chapter (your WER 0 to 1.8 % on 112 words says it does not at that length).
- A cheap objective check is to score Pocket vs OmniVoice vs Chatterbox clips against the donor reference with a speaker-embedding model, but no such model is installed and installing one is outside this read-only task (speaker-embedding models such as WavLM-based or ECAPA are tens to hundreds of MB; not verified).

### Gaps
- No independent long-form (hour-scale) stability report for Pocket TTS found.
- The leaderboard rows were taken from an earlier session's note, not re-queried now.

## Reference clip best practices and drift avoidance per engine

### Takeaway
Use 5 to 15 seconds of clean, single-speaker, normal-pace speech from the same language, with a verbatim transcript where the engine accepts one (OmniVoice, Qwen3-TTS, VoxCPM2 "ultimate" mode), and generate in sentence-to-paragraph chunks of roughly 15 to 30 seconds of audio rather than whole chapters. Fix seeds and sampling for repeatability, and re-generate any chunk that fails a Whisper WER check.

### Cited Findings
Chatterbox:
- Reference prompt must be longer than 5 s (assert in Turbo). Conditioning uses the first 10 s at the S3Gen sample rate and, for the speaker encoder, the first 6 s (original) or 15 s (Turbo), so extra length beyond that is ignored. Loudness is normalised to -27 LUFS by default (`norm_loudness=True`). No transcript is needed — [tts.py](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/src/chatterbox/tts.py), [tts_turbo.py](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/src/chatterbox/tts_turbo.py)
- Defaults: original temperature 0.8, repetition_penalty 1.2, min_p 0.05, top_p 1.0, `exaggeration=0.5`, `cfg_weight=0.5`; Turbo temperature 0.8, top_k 1000, top_p 0.95, repetition_penalty 1.2. README tips: if the reference speaker talks fast, lower `cfg_weight` to about 0.3; higher exaggeration speeds speech up and a lower cfg_weight compensates; reference language must match the target or the accent carries over (set cfg_weight 0 to mitigate) — [README tips](https://github.com/resemble-ai/chatterbox#original-chatterbox-tips)
- Original `generate` caps `max_new_tokens=1000` per call, so long text must be split; third-party guides advise inputs under about 1,000 to 2,000 characters (single generations around 40 s), a clean 10 to 30 s reference, splitting at sentence or paragraph boundaries, and shorter text per call to cure artifacts — [Medium overview](https://medium.com/@vinodpolinati/chatterbox-the-leading-family-of-open-source-ai-voice-models-thats-changing-the-game-150991d5cf8d), [Clore.ai guide](https://docs.clore.ai/guides/audio-and-voice/chatterbox-tts). These are secondary sources, not tested.

OmniVoice:
- Use a 3 to 10 s reference; longer slows inference and may degrade cloning. Same-language reference gives standard pronunciation; cross-lingual cloning carries an accent. `ref_text` is optional: if omitted, Whisper ASR auto-transcribes (which downloads an ASR model; pass `ref_text` yourself to avoid that disk cost). Voice prompts can be cached with `create_voice_clone_prompt` and `VoiceClonePrompt.save/load` — [README](https://github.com/k2-fsa/OmniVoice#python-api)
- Defaults: num_step 32 (16 for speed), guidance_scale 2.0, `denoise=True`, class_temperature 0.0 (greedy tokens), position_temperature 5.0, `preprocess_prompt=True` (strips long silences in the reference, adds end punctuation to the ref text), `postprocess_output=True`. Long-form: text is auto-split once estimated audio exceeds `audio_chunk_threshold` 30 s, into `audio_chunk_duration` 15 s pieces. Short clips (1 to 2 s) are unreliable without a reference, so avoid tiny chunks — [generation-parameters.md](https://github.com/k2-fsa/OmniVoice/blob/master/docs/generation-parameters.md), [tips.md](https://github.com/k2-fsa/OmniVoice/blob/master/docs/tips.md)
- In audio.cpp: `--voice-ref`, `--reference-text`, `--text-chunk-size` (characters; disabled by default), `--seed`, `--num-inference-steps` (32), `--guidance-scale` (2.0); seed omitted means the session RNG continues, so pass `--seed` for repeatability — [omnivoice.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/omnivoice.md)

Qwen3-TTS Base:
- "3-second rapid voice clone"; needs `ref_audio` plus `ref_text`, unless `x_vector_only_mode=True` (speaker embedding only, lower fidelity). A reusable prompt is built once with `create_voice_clone_prompt`. In audio.cpp: `--text-chunk-size` default 8192 chars, temperature 0.9, `--seed` — [Qwen3-TTS README](https://github.com/QwenLM/Qwen3-TTS), [audio.cpp qwen3_tts.md](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen3_tts.md). Chunking at 8192 characters is far too coarse for stable output; speech.cpp saw RTF 2.08 on a single 655 s request — keep chunks short ([speech.cpp #114](https://github.com/nyosegawa/speech.cpp/issues/114)).

VoxCPM2:
- Reference accepted at 16 kHz, output 48 kHz. Three modes: voice-design, controllable clone (`reference_wav_path` only), "ultimate" clone (`prompt_wav_path` + exact `prompt_text`, ideally also the same clip as `reference_wav_path`). Defaults `cfg_value=2.0`, `inference_timesteps=10`; `load_denoiser=False` in examples (denoiser is optional) — [VoxCPM2 card](https://huggingface.co/openbmb/VoxCPM2)

Pocket TTS:
- Clean the sample before use because its audio quality is reproduced; voice state is computed once with `get_state_for_audio_prompt` (slow) and can be saved to .safetensors and reloaded; the project claims it handles "infinitely long" text — [pocket-tts README](https://github.com/kyutai-labs/pocket-tts)

### Inferences
- A common reference recipe for all engines: mono WAV, 24 kHz or the engine's native rate (Chatterbox resamples internally to 24 kHz and 16 kHz; OmniVoice and Qwen3 resample internally; VoxCPM2 accepts 16 kHz), peak-normalised, one speaker, no music, no reverb, 8 to 12 s cut at sentence boundaries, with matching transcript written from what is actually spoken (run the existing Whisper-tiny and correct it by hand). Light denoise only if the source is noisy; heavy enhancement can add artifacts (not verified).
- Drift control that applies everywhere: chunk by sentence groups to about 200 to 400 characters (about 15 to 30 s), fixed seed per chapter, identical conditioning prompt for every chunk, and a Whisper-tiny WER gate that regenerates chunks with WER above a threshold. Chunk boundaries should end on sentence punctuation. These are my synthesis of the engine docs above, not a tested recipe.

### Gaps
- No engine documents a recommended denoise or enhancement step other than Pocket TTS; the "light denoise" advice is untested here.
- No source gave a measured drift-versus-chunk-size curve for any of these engines.

## Exact install and run commands for the recommended options, inside handson/ and about 5 GB

### Takeaway
Run A (audio.cpp Vulkan portable + OmniVoice Q8 GGUF, about 1.5 GB) first; run B (Chatterbox in a hardlink-cloned venv, about 3.3 GB) only if A is unsatisfying or fails. All commands are untested; review the first and last lines of each block before running, and keep the Hugging Face cache inside handson/.

### Cited Findings
Commands and flags below are taken from the audio.cpp and Chatterbox docs cited above; archive names are from the release asset list.

### Inferences
Option A: audio.cpp, Vulkan portable, OmniVoice Q8 (about 75 MB + 1.35 GB). Run in fish.

```
set H <work-folder>/handson
mkdir -p $H/audiocpp/dl $H/audiocpp/bin $H/audiocpp/models
curl -L -o $H/audiocpp/dl/bin.tar.gz https://github.com/0xShug0/audio.cpp/releases/download/v0.9.2/audio-v0.9.2-bin-ubuntu-x64-vulkan-portable.tar.gz
tar -xzf $H/audiocpp/dl/bin.tar.gz -C $H/audiocpp/bin
ls -R $H/audiocpp/bin | head -30
# model: one file, 1350 MB; uses the pocket venv's huggingface_hub (check the venv path first)
set -x HF_HOME $H/hf_cache
$H/pocket/.venv/bin/python -m huggingface_hub.commands.huggingface_cli download audio-cpp/audio.cpp-gguf OmniVoice-GGUF/omnivoice-q8_0.gguf --local-dir $H/audiocpp/models
# first listen: stop Folding@home or accept it shares the GPU
$H/audiocpp/bin/audiocpp_cli --task tts --family omnivoice --model $H/audiocpp/models/OmniVoice-GGUF/omnivoice-q8_0.gguf --backend vulkan --voice-ref $H/refs/DONOR.wav --reference-text "VERBATIM TRANSCRIPT" --text "A sentence to test." --seed 1 --text-chunk-size 300 --out $H/samples_clone/omni_test.wav
```
Notes: the binary name and archive layout are unverified (the tarball may need the lib archive); if `--backend vulkan` is rejected, run `audiocpp_cli --help`. The `hf` command name and pocket venv path are assumptions; `ls $H/pocket` first. Add `--request-option` flags only after reading `--help`. Delete `$H/audiocpp/dl` afterward.

Option B: Chatterbox original in a hardlinked copy of the abogen venv (about 3.2 GB weights plus about 100 MB libs):

```
set H <work-folder>/handson
cp -al $H/abogen/venv $H/cb_venv                      # hardlinks, near-zero extra disk
echo $H/cb_venv/bin/python; $H/cb_venv/bin/python -I -c "import torch;print(torch.__version__)"   # no GPU call
set P "$H/cb_venv/bin/python -m pip"
$P install --no-deps torchaudio==2.11.0 --index-url https://download.pytorch.org/whl/cu126   # newest published; ABI vs torch 2.14.1 is the main risk
$P install --no-deps chatterbox-tts==0.1.7
$P install librosa s3tokenizer conformer==0.3.2 diffusers omegaconf pyloudnorm resemble-perth pykakasi spacy-pkuseg safetensors
set -x HF_HOME $H/hf_cache
cat > $H/scripts/cb_test.py <<'PY'
import sys, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
ref, out = sys.argv[1], sys.argv[2]
torch.manual_seed(1)
m = ChatterboxTTS.from_pretrained(device="cuda")
wav = m.generate("A sentence to test.", audio_prompt_path=ref, exaggeration=0.5, cfg_weight=0.4, temperature=0.8)
ta.save(out, wav, m.sr)
PY
$H/cb_venv/bin/python -I $H/scripts/cb_test.py $H/refs/DONOR.wav $H/samples_clone/cb_test.wav
```
Notes: do not pass `-I` if imports fail because of the hardlinked venv's site config (try without); `pip install librosa` may pull numba and a numpy constraint that downgrades numpy in cb_venv only (abogen is unaffected as the copy has separate files, unverified); keep VRAM under 6 GB by closing other GPU apps; the first call downloads about 3.2 GB. If torchaudio or numpy errors appear, stop and use Option A rather than creating a torch 2.6 venv (about 3.5 GB, breaks the budget). Delete the Chatterbox cache (`$H/hf_cache/hub/models--ResembleAI--chatterbox`) before downloading anything else; Option A and B together leave roughly 2.5 GB free.

Pass criteria for both: Whisper-tiny WER on the existing 112-word passage no worse than Pocket's 0 to 1.8 %, RTF measured with the F@H load stated, and a hands-on listen at the same text as `samples_clone`.

### Gaps
- None of the commands were run; archive layout, binary name, flags and dependency compatibility are unverified.

## Sources consulted
Code: resemble-ai/chatterbox (pyproject, tts.py, tts_turbo.py, issues 173/488/508), k2-fsa/OmniVoice (README, docs, issues 9/264, omnivoice.py), OpenBMB/VoxCPM, QwenLM/Qwen3-TTS, 0xShug0/audio.cpp (docs, releases, issues 227), kyutai-labs/pocket-tts, nyosegawa/speech.cpp. Official docs and model cards: Hugging Face trees and cards for the repos above, PyPI JSON, download.pytorch.org cu126 index. People: Hacker News 46628329, tinycomputers.io, Medium and Clore.ai guides, Ordo-AI-Stack PRs, plus the earlier notes in `Ebooks to audiobooks options/`. No Reddit threads were retrievable via search this round.
