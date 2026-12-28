# Local open-source TTS models for long-form ebook narration (as of 2026-10-20)

Method note: most model facts below come from GitHub READMEs and Hugging Face model cards fetched this session (via WebFetch, which summarizes pages with a small model, so exact license wording was not read verbatim from LICENSE files unless stated). Leaderboard and benchmark facts come from Artificial Analysis. Reddit could not be read (search blocked; old.reddit.com redirects to a login wall), so "people" sources are Hacker News threads, GitHub issues, and blog posts instead. Anything not tied to a URL is marked as my own arithmetic or moved to Gaps.

## 1. Which models exist today, what is their status, and how do they rank on quality?

### Takeaway
Kokoro-82M (Jan 2025, Apache-2.0) is still the practical default for narrating books locally, and it is still in the top 8 of the open-weights Artificial Analysis arena even though newer 2026 models (Fish Audio S2 Pro, Breeze TTS 2, Ming-3.0-tts, Voxtral, Higgs Audio V3) outscore it. Most of those higher-ranked 2026 models carry research or non-commercial weights licenses and need a 12-24 GB GPU. For personal use that matters little, but the VRAM does. Chatterbox (MIT) and Qwen3-TTS (Apache-2.0) are the best permissive options with voice cloning, and both need chunking and retry logic to stay stable over a whole book.

### Cited Findings

Leaderboard (Artificial Analysis Speech Arena, open-weights/provider-voice view, fetched this session; page does not state its snapshot date and does not label licenses; the "open weights" classification was inferred by the fetch summarizer from HF/GitHub links, so treat it as approximate):
- Elo and rank: Fish Audio Drama 3 Preview 1247 (Oct 2026); Breeze TTS 2 1221 (Aug 2026); Ming-3.0-tts 1188 (Oct 2026); Fish Audio S2 Pro 1113 (Mar 2026); Step Audio EditX 1099 (Feb 2026); Voxtral TTS 1091 (Mar 2026); Kokoro 82M v1.0 1065 (Jan 2025); Magpie-Multilingual 357M 1063 (Feb 2026); Maya1 1047; OpenAudio S1 Mini 1044; Higgs Audio V3 TTS 1043 (Jun 2026); Chatterbox 1024 (May 2025); Zonos-v0.1 1000 (anchor); VibeVoice 1.5B 956 (Aug 2025); OpenVoice v2 956; XTTS v2 916 (Nov 2023); StyleTTS 2 892 (Jun 2023); MetaVoice v1 847 — [Artificial Analysis open-weights leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)
- Qwen3-TTS, Orpheus, Dia, F5-TTS, Piper and Kitten were not in the table the fetch returned, so there is no Arena Elo for them from this source — same page (absence of evidence from a summarized fetch, not proof they are unranked).
- Hugging Face TTS Arena: one guide that loaded the board on Oct 10, 2026 reports 39 models and 16.7k votes, mostly cloud voices, with Chatterbox as the highest-ranked clearly open-weight model and Kokoro not ranked (secondary source; I did not load the Arena myself) — [search-result summary of pinggy.io / yaps.ai / others](https://www.yaps.ai/blog/best-local-tts-models)
- A review claim that "Kokoro hit #1 on TTS Arena in January 2026" conflicts with the Artificial Analysis ranking above (Kokoro around 7th-8th); treat that claim as unreliable — [texttolab review](https://texttolab.com/blog/kokoro-tts-review)
- The offlinetts.com ranking (Chatterbox Turbo "1240+", Kokoro "1150+") does not match any other source — [offlinetts.com](https://offlinetts.com/blog/tts-model-ranking-2026/)
- Vendor-run win rates (Chatterbox 65% vs ElevenLabs Turbo, Voxtral 63%, Fish 66%) are the makers' own tests, "useful signal, not independent proof" — [OCDevel](https://ocdevel.com/blog/20250720-tts) (page is dated July 2025 but lists June 2026 rankings; the gap is unexplained, so treat its dating with caution)
- Independent long-form stability benchmarking does not exist yet: CodeSOTA says its long-form track (voice drift, omissions, repetitions on 5-15 minute prompts) is planned and unranked, and its May "hard text" rows were withheld because of placeholder hashes — [CodeSOTA](https://www.codesota.com/text-to-speech)

Model-by-model status (each verified on its repo or model card this session):

**Kokoro-82M** (hexgrad)
- Current release v1.0, published 2025-01-27 (so older than 2026: possibly stale but still actively used); 82M params; Apache-2.0; 8 languages, 54 voices; no v1.1 mentioned; no cloning — [HF model card](https://huggingface.co/hexgrad/Kokoro-82M)
- Max 510 phonemized tokens per chunk; long chunks can sound rushed. Default chunker targets 175-250 tokens — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- HN opinion is split: "quality is great (amazing even)" and "passable, finally usable for books without audio versions", but also "not the right tool for narration... too flat" and "no understanding whatsoever of the text"; Japanese reported poor; training data mostly English — [HN: Kokoro-82M audiobooks](https://news.ycombinator.com/item?id=42708773)

**Chatterbox family** (Resemble AI)
- Repo lists: original 500M English; Multilingual V3 500M (23+ languages, "improves speaker similarity and reduces hallucinations"); Turbo 350M English (paralinguistic tags, built for low-latency voice agents); Nano 110M English (CPU-oriented, "about 3x faster than realtime on 8 CPU cores"); six single-language 500M finetunes; license MIT — [GitHub](https://github.com/resemble-ai/chatterbox)
- All output carries the PerTh imperceptible watermark — [HF model card](https://huggingface.co/ResembleAI/chatterbox)
- Earlier multilingual models were "less stable, with more unwanted continuation and repetition"; Turbo and Nano require a reference clip — [GitHub](https://github.com/resemble-ai/chatterbox)
- HN user on a Chatterbox audiobook tool: "really emotive, sometimes too much so"; another commenter says it "finally feels almost possible" but has pacing issues, and calls Kokoro "just alright" — [HN: Chatterblez](https://news.ycombinator.com/item?id=44622383)

**Qwen3-TTS** (Alibaba Qwen)
- Released 2026-01-22; 0.6B and 1.7B; Base (cloning), CustomVoice, VoiceDesign (1.7B only); Apache-2.0; 10 languages (zh, en, ja, ko, de, fr, ru, pt, es, it); clones from about 3 s of audio plus transcript; streaming latency as low as 97 ms — [GitHub](https://github.com/QwenLM/Qwen3-TTS), [HF 1.7B-Base card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) (Apache-2.0)
- No dedicated long-text mode is documented; evaluation used `max_new_tokens=2048` — [GitHub](https://github.com/QwenLM/Qwen3-TTS)

**Fish Audio S2 / S2 Pro**
- About 5B params (4B slow AR + 400M fast AR), BF16, 80+ languages (tier 1: ja, en, zh), technical report March 2026; "Fish Audio Research License": research and non-commercial use free, commercial needs a separate license — [HF card](https://huggingface.co/fishaudio/s2-pro)
- Top-ranked established open model on Artificial Analysis (Elo 1113) — [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)

**Breeze TTS 2** (BreezeBlue)
- 3B, weights released 2026-08-25; code Apache-2.0 but weights under "BreezeBlue Research and Non-Commercial License" (weights, derivatives and self-hosted outputs: research/non-commercial only); 7.7 GiB GPU for eager inference, 14.4 GiB with `--fast-all`, 12 GB GPU recommended; model card tags English and Chinese only despite a "50 languages" claim in marketing; cloning, voice design and voice direction modes; no long-form limits documented — [HF card](https://huggingface.co/BreezeBlue/Breeze-TTS-2)
- Elo 1221 on Artificial Analysis — [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)

**Ming-3.0-tts(-tiny)** (inclusionAI / Ant Group)
- MIT; 7.9B-total MoE with about 1.3B active (HF metadata lists 9B); languages zh, en, de, es, fr, ko, ja plus Sichuanese/Cantonese control; zero-shot cloning; card recommends H800-class GPUs and gives no VRAM figure; no long-form claim — [HF card](https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny)
- Runnable code/cookbook only arrived on GitHub around 2026-10-19 per one secondary source (OrcaRouter), so it is brand new and unproven for books — [OrcaRouter comparison](https://www.orcarouter.ai/blog/ming-3-0-tts-tiny-vs-breeze-tts-2)

**Higgs Audio V3 TTS 4B** (Boson AI)
- Released 2026-06-04; about 4.65B-5B params, 9.31 GB single file; 102 languages claimed (85 at production quality); 8192-token context; weights under "Boson Higgs Audio v3 Research and Non-Commercial License"; a "Creator Use Grant" (9 July 2026) reportedly allows monetized podcasts/videos with credit, seen in one source only; no official VRAM figure — [HF card](https://huggingface.co/bosonai/higgs-audio-v3-tts-4b) (via search summary), [localaimaster](https://localaimaster.com/blog/higgs-tts-3-licence-and-vram)

**Voxtral TTS** (Mistral)
- `mistralai/Voxtral-4B-TTS-2603`: license CC BY-NC 4.0 per the card; 9 languages (en, fr, es, de, it, pt, nl, ar, hi); 20 preset voices; at least 16 GB GPU; weights BF16; paper March 26, 2026 — [HF card](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) (note: OCDevel lists its terms as "not stated", so check the card yourself)

**Orpheus TTS** (Canopy Labs)
- Repo is Apache-2.0, 3B Llama backbone, English finetuned + pretrained models; multilingual research preview (7 pairs) released April 2025; latest dated news in README is 5/2025 (older than 2026, possibly stale); open issues about occasional frame skipping in realtime streaming; no VRAM stated; 1B/400M/150M sizes listed as planned — [GitHub](https://github.com/canopyai/Orpheus-TTS)
- One local benchmark chart showed Orpheus CLI at RTF about 1.8-2.4 (slower than real time) and 9.1 GB VRAM; other sources call it real-time on good GPUs, so the numbers conflict — [TTS-Model-Comparison-Chart](https://github.com/mirfahimanwar/TTS-Model-Comparison-Chart/) via a search summary
- CodeSOTA: no benchmark-backed long-form verdict — [CodeSOTA](https://www.codesota.com/text-to-speech)

**Dia / Dia2** (Nari Labs)
- Dia: 1.6B, Apache-2.0, English only, about 4.4 GB VRAM in bf16/fp16 on an RTX 4090, only about 1.5-2.2x real time even on a 4090, GPU only (CPU "planned"); input over about 20 s of audio makes speech "unnaturally fast"; voices vary between runs unless you fix the seed or use an audio prompt; Dia2 was released 11/19 (year not shown on the page) — [GitHub](https://github.com/nari-labs/dia)
- Dia2 is described as dialogue-oriented with an RTF of 3.7 on a 12 s sample in one chart (single data point) — [TTS-Model-Comparison-Chart](https://github.com/mirfahimanwar/TTS-Model-Comparison-Chart/)

**F5-TTS**
- Code MIT, pretrained weights CC-BY-NC (because of the Emilia training data); base models are Chinese+English; latest news entry 2025-03-12 (F5-TTS v1 base), so possibly stale; RTF 0.147 offline PyTorch on a datacenter L20 GPU; "Chunk Inference" in the Gradio app — [GitHub](https://github.com/SWivid/F5-TTS)

**XTTS-v2 (Coqui)**
- Coqui Public Model License (terms at coqui.ai/cpml; personal use is fine, commercial is restricted per other roundups); 17 languages; 6 s cloning clip; model dated Nov 2023 so possibly stale; Artificial Analysis Elo 916 (rank 16 of 18) — [HF card](https://huggingface.co/coqui/XTTS-v2), [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)
- Original coqui-ai/TTS is described as unmaintained; the maintained fork is idiap `coqui-tts` (Python >=3.10,<3.15, PyTorch 2.2+) — [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS)
- HN commenter calls Coqui "a dead project" — [HN: Kokoro audiobooks](https://news.ycombinator.com/item?id=42708773)

**Piper**
- Original rhasspy/piper (MIT) was archived 2025-10-06; development moved to OHF-Voice/piper1-gpl, which is GPL-3.0 and installs with `pip install piper-tts` — [rhasspy/piper](https://github.com/rhasspy/piper), [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)
- Picovoice CPU benchmark (Ryzen 7 5700X): Piper core-hour ratio 0.35x, 61 MB model, 2.6 GB peak memory — [Picovoice](https://picovoice.ai/blog/on-device-tts/)
- HN: a Piper-based one-command Linux tool (QuickPiperAudiobook) exists; HN commenters describe Piper-style voices as painful to listen to vs sherpa-onnx — [HN: QuickPiperAudiobook](https://news.ycombinator.com/item?id=41762586), [HN: Kokoro audiobooks](https://news.ycombinator.com/item?id=42708773)

**StyleTTS 2**
- Elo 892 (rank 17 of 18), released Jun 2023 (possibly stale); Kokoro's inference code derives from StyleTTS2 (MIT) — [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights), [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)

**Kitten TTS**
- Repo README now presents "KittenTTS 2" as the flagship (stated 1.7B params, 947 MiB, 47 voices, cloning, 20 languages), with an 80M/40M/15M ONNX "0.8" legacy line; code Apache-2.0, KittenTTS 2 weights under a "Stellon Labs Community License"; "long single-pass input can truncate or drift into repetition", so it chunks automatically — [GitHub](https://github.com/KittenML/KittenTTS). The 1.7B-at-947 MiB figure looks inconsistent and the summarizer may have mangled it; verify on the repo.
- Legacy kitten-tts-mini-0.8: 80M, Apache-2.0, ~79 MB, 8 voices, 24 kHz — [HF card](https://huggingface.co/KittenML/kitten-tts-mini-0.8)
- Picovoice: Kitten Nano INT8 was the slowest CPU engine tested (core-hour ratio 3.1x, i.e. slower than real time on one core) — [Picovoice](https://picovoice.ai/blog/on-device-tts/)

**VibeVoice** (Microsoft)
- MIT license, but the long-form TTS code was removed on 2025-09-05 after "uses that conflicted with the project's stated intent"; the TTS-1.5B entry shows "Disabled"; README claims up to 90 minutes and 4 speakers for 1.5B TTS, "research and development purposes only"; Realtime-0.5B (about 10 min) remains; the active 2026 releases are ASR models (Jan, Jul, Sep 2026) — [GitHub](https://github.com/microsoft/VibeVoice)
- Artificial Analysis Elo 956 (rank 14-15) — [AA leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights)

**Hume TADA** (March 2026)
- TADA-1B (Llama 3.2 1B, English) and TADA-3B-ML (Llama 3.2 3B, multilingual: ar, ch, de, es, fr, it, ja, pl, pt per the repo); code MIT, weights under the Llama 3.2 Community License (several news articles wrongly say all MIT); bf16 about 9 GB for the 3B; 0.12x RTF on an H100; a reported context of up to 700 s of audio; reviewers note it can drift on very long texts; the repo says the models are speech-continuation pretrained — [GitHub](https://github.com/HumeAI/tada), [search summary of coverage](https://the-decoder.com/hume-ai-open-sources-tada-a-speech-model-five-times-faster-than-rivals-with-zero-hallucinated-words/)

**Small CPU-first newcomers**
- Pocket TTS (Kyutai): 100M, CPU-first, cloning, en/es/fr/de/pt/it; Picovoice: 0.37x core-hour, 610 MB peak, 242 MB model; its license is stated inconsistently on the Picovoice page (MIT vs Apache-2.0) and another summary says CC BY 4.0, so verify upstream — [Picovoice](https://picovoice.ai/blog/on-device-tts/)
- Supertonic 3 (Supertone): about 99M, 31 languages, ONNX, preset voices only, claimed 5x real time on a 16-thread CPU; licensing is conflicting (Picovoice says MIT for Supertonic 2, a roundup says OpenRAIL-M for 3 and "repo archived"), so verify; abogen's Web UI already adds Supertonic as a second engine — [Picovoice](https://picovoice.ai/blog/on-device-tts/), [abogen](https://github.com/denizsafak/abogen)

### Inferences
- The permissively licensed, easy-to-run tier is Kokoro (no cloning), Chatterbox (MIT, cloning), Qwen3-TTS (Apache, cloning) and Piper (GPL-3 code). The 2026 Arena leaders (Fish, Breeze, Higgs, Voxtral) are research or non-commercial licensed, which is fine for strictly personal use but should be re-read before any sharing of audio.
- Arena Elo measures short clips against cloud voices, not hour-long consistency, so a higher Elo does not mean better audiobook behavior.
- Kokoro being rank 7-8 with a 2025 date and 82M params suggests the model has held up well, while XTTS v2 and StyleTTS 2 are clearly behind today.

### Gaps
- Qwen3-TTS, Orpheus, Dia, F5-TTS have no Artificial Analysis Elo in the page I fetched; their relative quality is based on blogs and community reports.
- Reddit (r/LocalLLaMA, r/audiobooks, r/selfhosted) and YouTube comparisons could not be read; no first-hand Reddit sentiment is included.
- I did not open the Hugging Face TTS Arena itself, so the "Chatterbox highest-ranked open model" statement is secondary.
- Exact license text was not read verbatim from LICENSE files for Fish, Breeze, Higgs, Kitten 2, Pocket TTS, Supertonic; only model-card summaries.
- Fish Audio Drama 3 Preview (Elo 1247) license, size and availability were not checked.

## 2. Speed, VRAM/RAM, long-text stability, languages, cloning, license per model

### Takeaway
Kokoro is the only model with solid, repeated evidence of full-book stability (a 503k-character book at 0.033 WER) and it runs on CPU. Chatterbox and Qwen3-TTS sound better to many users and clone voices, but need sentence chunking (roughly 120-300 chars for Chatterbox, 150 words or 300 chars for Qwen3-TTS) plus automatic checks for skipped, repeated or garbled chunks. The bigger 2026 models need 12-24 GB of VRAM and have no documented long-form behavior.

### Cited Findings

Speed and memory:
- Kokoro on GPU: 35x-100x real time on an RTX 4060 Ti 16 GB (CUDA 12.1); 3-4 GB VRAM loaded; full book 45.7x; test book about 503,000 characters (about 508 minutes of audio) — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- Kokoro via Audiblez: about 5 min for a roughly 160,000-character book on a Colab T4 (about 600 chars/s); about 1 hour on an M2 MacBook Pro CPU (about 60 chars/s) — [audiblez README](https://github.com/santinic/audiblez)
- Kokoro on CPU, independent HN user: about 33 characters/s using 100% of all CPUs on a 264,081-character book (CPU model not stated) — [HN: Kokoro audiobooks](https://news.ycombinator.com/item?id=42708773)
- Kokoro CPU: Picovoice measured a core-hour ratio of 1.28x (slower than real time on one core), 2.0 GB peak, 341 MB model on a Ryzen 7 5700X — [Picovoice](https://picovoice.ai/blog/on-device-tts/)
- Kokoro-FastAPI first-token latency only for CPU (about 3.5 s old i7, under 1 s M3 Pro) — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- Chatterbox: streaming fork reports RTF 0.499 on an RTX 4090 (about 2x real time) — [davidbrowne17/chatterbox-streaming](https://github.com/davidbrowne17/chatterbox-streaming) via search summary; GigaGPU lists RTF 0.12 on a 4060 Ti 16 GB and 0.08 on an RTX 3090 for the 0.5B model — [GigaGPU](https://gigagpu.com/best-gpu-for-tts-voice-ai/) via search summary; a comparison chart shows the standard model at RTF 1.67 on a 12 s clip (slower than real time) — [TTS-Model-Comparison-Chart](https://github.com/mirfahimanwar/TTS-Model-Comparison-Chart/). These conflict (RTF range 0.08 to 1.67); measure it yourself.
- Chatterbox real-world: "about half a day for a medium sized novel" on an RTX 2060 mobile (Chatterblez author) — [HN: Chatterblez](https://news.ycombinator.com/item?id=44622383). A ReviewNexa claim of 18 hours for a 45,000-word novel on a 4090 contradicts its own per-100-word timings and should be treated as unreliable — [ReviewNexa](https://reviewnexa.com/chatterbox-tts-review/) via search summary.
- Chatterbox VRAM: about 6 GB for Turbo, 8-16 GB for Multilingual per OCDevel — [OCDevel](https://ocdevel.com/blog/20250720-tts); a comparison chart shows 5.1 GB for a "fast" fork — [TTS-Model-Comparison-Chart](https://github.com/mirfahimanwar/TTS-Model-Comparison-Chart/)
- Qwen3-TTS: a third-party audiobook converter reports RTF about 0.46 on an RTX 4090 (150-word chunk of about 40 s audio in about 17 s), though the README's own RTF convention is internally inconsistent; VRAM 6-8 GB in use (6 GB minimum, RTX 3060 recommended); CPU is "about 10-20x slower" — [Qwen3-Audiobook-Converter](https://github.com/TotallyTofu/Qwen3-Audiobook-Converter)
- Qwen3-TTS VRAM per OCDevel 4-8 GB; ~2B params in BF16 — [OCDevel](https://ocdevel.com/blog/20250720-tts), [HF card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- Dia: about x2.1 real time with torch.compile in bf16 on an RTX 4090, 4.4 GB VRAM; GPU only — [GitHub](https://github.com/nari-labs/dia)
- F5-TTS: RTF 0.147 offline PyTorch on an L20 datacenter GPU; OCDevel says about 4 GB VRAM, 7x real time — [GitHub](https://github.com/SWivid/F5-TTS), [OCDevel](https://ocdevel.com/blog/20250720-tts)
- Breeze TTS 2: 7.7 GiB eager / 14.4 GiB fast; Voxtral: 16 GB+; Fish S2 Pro: 12-24 GB per OCDevel (no VRAM on card); Higgs V3: 9.31 GB weights; TADA 3B: about 9 GB bf16 — each source above.
- Fish S2 Pro RTF 0.195 was measured on an H200, not consumer hardware — [HF card](https://huggingface.co/fishaudio/s2-pro)
- Piper: 0.35x core-hour (faster than real time on one CPU core), 2.6 GB peak — [Picovoice](https://picovoice.ai/blog/on-device-tts/)

Long-text stability:
- Kokoro: full-book round trip through speech-to-text gave WER 0.033 on a 503k-character book — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI). Audiblez bugs reported on HN: crashes on unrecognized characters (non-ASCII, fixed in v0.4.7+), skipped chapters labelled "Section" — [HN thread](https://news.ycombinator.com/item?id=42708773), [HN Ask thread](https://news.ycombinator.com/item?id=43078741)
- Chatterbox: repeated sentence endings "maybe 80~100 times in a book" (audiobookery-tts #4); gibberish on very short segments such as "Yes" (upstream #97) and a crash on a one-word "What?" chunk that aborted a whole audiobook run (LocalText2Voice #28 / upstream #548); Turbo hallucinates above about 350 characters (upstream #424, PR #457); no cross-chunk context (upstream #110) — [audiobookery-tts #4](https://github.com/iammartinj/audiobookery-tts/issues/4), [chatterbox #97](https://github.com/resemble-ai/chatterbox/issues/97), [PR #457](https://github.com/resemble-ai/chatterbox/pull/457), [LocalText2Voice #28](https://github.com/estebanstifli/LocalText2Voice/issues/28), [chatterbox #110](https://github.com/resemble-ai/chatterbox/issues/110)
- Chatterbox-TTS-Server defaults to chunk_size 120 (range 50-500) — [devnen/Chatterbox-TTS-Server](https://github.com/devnen/Chatterbox-TTS-Server)
- Qwen3-TTS: garbling onset about 184 s into a long generation, tail words silently dropped when the token cap is too small, runaway generation, premature stops; recommended chunk 100-200 words (150 default, 300 not recommended), "keep each generation well under ~2 minutes of audio" — [Qwen3-Audiobook-Converter](https://github.com/TotallyTofu/Qwen3-Audiobook-Converter); upstream issue: last few words of long-text audio swallowed — [Qwen3-TTS #181](https://github.com/QwenLM/Qwen3-TTS/issues/181); voice/prosody drift between chunks even with fixed seed — [Qwen3-TTS discussion #220](https://github.com/QwenLM/Qwen3-TTS/discussions/220); voice clones can drift from the reference while still passing STT validation — [tts-audiobook-tool #1](https://github.com/thekk1/tts-audiobook-tool/issues/1)
- Dia: speech becomes unnaturally fast beyond about 20 s of audio; random voice per run unless seeded — [GitHub](https://github.com/nari-labs/dia)
- Kitten TTS: long single-pass input can truncate or drift into repetition — [GitHub](https://github.com/KittenML/KittenTTS)
- Generic cross-chunk drift advice (re-inject reference audio every N chunks; consistency across chapters matters more than peak quality) comes from a vendor-affiliated blog (Spokio uses Chatterbox Turbo) with no measurements — [Spokio](https://spokio.pro/tts-for-audiobooks-long-form-narration)

Languages, cloning, license summary (from the entries above):
- Kokoro: 8 languages, 54 voices, no cloning, Apache-2.0
- Chatterbox: English (orig/Turbo/Nano) or 23+ languages (Multilingual V3), cloning yes, MIT
- Qwen3-TTS: 10 languages, cloning from 3 s, Apache-2.0
- Orpheus: English (plus preview), limited cloning, Apache-2.0
- Dia: English only, voice via audio prompt, Apache-2.0
- F5-TTS: zh/en base, cloning yes, weights CC-BY-NC
- XTTS v2: 17 languages, cloning from 6 s, CPML
- Piper: many languages, no cloning, GPL-3.0 (piper1-gpl)
- Fish S2 Pro: 80+, cloning, research/non-commercial; Breeze 2: en/zh, non-commercial; Higgs V3: 102 claimed, non-commercial; Voxtral: 9, CC BY-NC 4.0; Ming: 7+dialects, MIT; TADA: 1B en, 3B 10ish, MIT code plus Llama 3.2 license; VibeVoice 1.5B: MIT, TTS code removed.

Ready-made audiobook front ends:
- Audiblez: Kokoro-82M, EPUB in, per-chapter WAV and M4B out, CUDA support, MIT — [GitHub](https://github.com/santinic/audiblez)
- abogen: Kokoro-82M (plus Supertonic in Web UI), EPUB/PDF/TXT/Markdown input, chapter selection, M4B with chapters, subtitles, queue, Docker, NVIDIA CUDA on Linux and AMD ROCm on Linux, MIT; claims about 3,000 characters to about 3.5 min audio in 11 s on an RTX 2060 Mobile — [GitHub](https://github.com/denizsafak/abogen)
- ebook2audiobook: engines XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS (per the summarized README; I did not see Kokoro or Chatterbox listed there, which may be a summarization gap); Apache-2.0; EPUB/MOBI/AZW3/PDF/TXT/DOCX and others; CPU/CUDA/ROCm/XPU/Jetson/MPS; min 2 GB RAM, 1 GB VRAM (8 GB / 4 GB recommended); warns modern TTS is "very slow on CPU" — [GitHub](https://github.com/DrewThomasson/ebook2audiobook)
- Chatterblez: Chatterbox audiobook generator for NVIDIA, tested only on Windows by its author — [HN](https://news.ycombinator.com/item?id=44622383)
- Qwen3-Audiobook-Converter: PDF/EPUB/DOCX/DOC/TXT, CUDA graph capture, retries and `.INCOMPLETE`/`.MISSING.txt` recovery — [GitHub](https://github.com/TotallyTofu/Qwen3-Audiobook-Converter)
- QuickPiperAudiobook (Linux CLI via Calibre `ebook-convert`), Lue (terminal reader, Kokoro local), other tools named in HN threads — [HN](https://news.ycombinator.com/item?id=41762586), [HN](https://news.ycombinator.com/item?id=44925597)

### Inferences
- Because almost every modern model degrades past roughly 1-2 minutes of continuous audio, a whole-book pipeline needs sentence chunking at about 100-200 words, a fixed seed or reference clip per chunk, and automated length/silence/STT checks with retries. Kokoro tolerates this best, since its own chunker was proven on a full book.
- Chatterbox RTF figures are inconsistent because they mix variants and streaming vs batch; plan to benchmark 1-2 chapters on the actual GPU before committing.
- For a PDF-heavy library, text extraction quality (headers, footnotes, hyphenation, OCR) will matter as much as the model; abogen and ebook2audiobook accept PDFs directly, Audiblez accepts EPUB only.

### Gaps
- No peer-reviewed or reproducible long-form benchmark exists for any model (CodeSOTA's is unrun).
- No Orpheus, F5-TTS, Dia2, or Higgs/Breeze/Fish long-form (hour-scale) reports were found.
- No RTX 3060/3070-class RTF for Qwen3-TTS or Chatterbox from a reliable source.
- Several blog sources (reviewnexa, gigagpu, codersera, localaimaster, openvoxai) look SEO-driven and I could not cross-check their numbers.
- Pocket TTS and Supertonic licenses conflict between sources.

## 3. Hardware needed to narrate an 80,000-word book on a Linux desktop

### Takeaway
An 80,000-word book is roughly 480,000 characters and about 8.5-9 hours of audio (my arithmetic: about 6 characters per word, about 150 words per minute; this matches the 503,000-character / 508-minute book in the Kokoro-FastAPI test). With Kokoro, a CPU-only desktop takes roughly 2-4 hours, and any NVIDIA GPU with 4+ GB takes roughly 10-25 minutes. Chatterbox or Qwen3-TTS want an NVIDIA GPU with 8-12 GB (RTX 3060 12 GB class) and take roughly 1-5 hours per book including retries; CPU-only is not realistic for them.

### Cited Findings
- Kokoro via Audiblez on CPU: about 60 chars/s (M2 MacBook Pro) means 480,000 / 60 = 8,000 s (about 2.2 h); an HN user's 33 chars/s means about 4 h; Audiblez author says "around 4 hours with a decent CPU" for a book — [audiblez README](https://github.com/santinic/audiblez), [HN: Kokoro audiobooks](https://news.ycombinator.com/item?id=42708773), [HN: Chatterblez](https://news.ycombinator.com/item?id=44622383) (the division is my arithmetic)
- Kokoro on GPU: Colab T4 about 600 chars/s means 480,000 / 600 = 800 s (about 13 min); 4060 Ti at 35-100x real time means about 5-15 min for about 8.5 h of audio — [audiblez README](https://github.com/santinic/audiblez), [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) (arithmetic mine)
- Kokoro GPU memory is only about 3-4 GB — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- Chatterbox on a mobile RTX 2060: about 12 hours for a "medium sized novel" (Chatterblez author) — [HN](https://news.ycombinator.com/item?id=44622383). With RTF 0.08-0.5 on 3090/4090-class (conflicting sources above), 8.5 h of audio would take roughly 40 min to 4.5 h (arithmetic mine).
- Qwen3-TTS on a 4090 at RTF about 0.46: roughly 4 h for 8.5 h of audio before retries (arithmetic mine, source README has internally inconsistent RTF convention) — [Qwen3-Audiobook-Converter](https://github.com/TotallyTofu/Qwen3-Audiobook-Converter); CPU is 10-20x slower than GPU, so impractical.
- ebook2audiobook minimum 2 GB RAM / 1 GB VRAM, 8 GB / 4 GB recommended, and its README warns modern TTS is very slow on CPU — [GitHub](https://github.com/DrewThomasson/ebook2audiobook)
- abogen supports NVIDIA CUDA on Linux and AMD ROCm on Linux — [GitHub](https://github.com/denizsafak/abogen)
- Rough VRAM tiers from cards: Kokoro 3-4 GB; Dia 4.4 GB; Chatterbox 5-8 GB; Qwen3-TTS 6-8 GB; Orpheus about 9 GB (one chart); Breeze 7.7-14.4 GiB; TADA 3B about 9 GB; Voxtral 16 GB+; Fish S2 Pro about 12-24 GB (sources above).

### Inferences
- Any CPU-only desktop can finish a Kokoro book overnight; a modern 8+ core CPU likely finishes in 2-4 h. A GPU only matters for Kokoro if you have a big library (hundreds of books).
- For Chatterbox/Qwen3-TTS, NVIDIA with 8-12 GB VRAM (RTX 3060 12 GB, 4060, 3070 or better) is the realistic floor; plan on running overnight for each book. AMD works for Kokoro through abogen/ROCm but is less documented for the heavier models.
- Because the user's GPU is unknown, the first step is `nvidia-smi` (or `lspci | grep -i vga`) to pick the tier.

### Gaps
- No measured numbers for a Linux desktop, a Ryzen/Intel CPU model-by-model Kokoro run, or an RTX 3060 for the heavier models.
- No reliable Orpheus/F5-TTS full-book timing.

## 4. Concrete recommendation ranking for personal use on Linux

### Takeaway
Rank 1 Kokoro (via abogen or Audiblez) for the whole library; rank 2 Chatterbox if you want more expressive or cloned narration and have an 8 GB+ NVIDIA GPU; rank 3 Qwen3-TTS for multilingual or cloned narration if you accept more chunk-level babysitting. Treat the 2026 non-commercial leaders (Fish S2 Pro, Breeze TTS 2, Higgs V3, Voxtral) as optional experiments for favorite books if you have 16-24 GB of VRAM. This ranking is my synthesis of the evidence above, not a published ranking.

### Cited Findings
- Kokoro is Apache-2.0, 82M, 3-4 GB VRAM or CPU, with a full-book stability test (WER 0.033) and ready-made EPUB/PDF-to-M4B tools — [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI), [abogen](https://github.com/denizsafak/abogen), [audiblez](https://github.com/santinic/audiblez)
- Chatterbox is MIT, Resemble claims reduced hallucination in Multilingual V3, but community issues show repeated endings and short-chunk failures needing detection — [GitHub](https://github.com/resemble-ai/chatterbox), [audiobookery-tts #4](https://github.com/iammartinj/audiobookery-tts/issues/4)
- Qwen3-TTS is Apache-2.0 with clone from 3 s, but the best-documented audiobook pipeline for it includes retries for garble, truncation and runaway output — [GitHub](https://github.com/QwenLM/Qwen3-TTS), [Qwen3-Audiobook-Converter](https://github.com/TotallyTofu/Qwen3-Audiobook-Converter)
- Piper remains the lightest option (0.35x core-hour on one core) but its quality is rated lower by users and Arena data (not in the open-weights table fetched); the maintained repo is GPL-3.0 — [Picovoice](https://picovoice.ai/blog/on-device-tts/), [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)
- Avoid for this task: XTTS-v2 (2023, Coqui shut down upstream, non-commercial license, Elo 916), StyleTTS 2 (2023, Elo 892), VibeVoice TTS (code removed), Dia (English, dialogue-oriented, GPU-only, speed quirks) — sources above.

### Inferences
Suggested order for a Linux user with a large PDF/EPUB library:
1. Kokoro via abogen (EPUB/PDF in, chaptered M4B out, CUDA/ROCm/CPU) or Audiblez (EPUB only). Best default: cheapest, most stable, permissive license, no GPU required.
2. Chatterbox (Multilingual V3 or Turbo) with a chunked pipeline (about 120-300 chars per chunk, repeat/short-chunk detection) on an NVIDIA GPU with 8+ GB, when you want more emotion or a cloned narrator. MIT license.
3. Qwen3-TTS 1.7B Base with a retrying converter (150-word chunks) for multilingual or cloned narration; Apache-2.0.
4. Piper for a very weak CPU or Raspberry Pi-class machine.
5. High-Elo non-commercial models (Fish S2 Pro, Breeze TTS 2, Higgs V3) only if you have 16-24 GB VRAM, accept no documented long-form behavior, and use the output privately.
6. Watch list: Hume TADA (long-context design, Llama 3.2 weights license), Ming-3.0-tts (MIT, very new, large), Pocket TTS and Supertonic (fast CPU options, licenses to verify).

### Gaps
- No independent head-to-head listening test of Kokoro vs Chatterbox vs Qwen3-TTS on a full book was found; the ranking leans on Arena Elo, issue trackers and HN opinions.
- User's GPU/CPU are unknown, so the hardware tier cannot be picked yet.
- Reddit and YouTube opinion was not accessible this session.
