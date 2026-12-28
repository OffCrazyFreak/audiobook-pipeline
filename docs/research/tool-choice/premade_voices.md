# Premade, free, legally usable narrator voices for open-source TTS (ebook narration, personal use, Linux), as of 2026-10-20

Scope note: stick to synthetic or permissively licensed/consented voices; do not clone identifiable living private individuals or celebrities without consent. Kyutai states the same boundary for its own model: use must avoid "voice impersonation or cloning without explicit and lawful consent" ([Pocket TTS repo](https://github.com/kyutai-labs/pocket-tts)).

Method: 30+ sources. Code/apps and model cards (HF, GitHub, Piper MODEL_CARD files read by API), official dataset/license pages, and people (Reddit threads read in the T3 browser, Hacker News comments via Algolia API). YouTube was not searched (gap).

## 1. Built-in voice packs of open-source TTS engines

### Takeaway
Kokoro (54 voices, Apache-2.0, "permissive/non-copyrighted" training audio) and Piper (huge catalog but per-voice licenses that vary from CC0 to research-only to non-commercial) are the two mature "just pick a voice" options; Pocket TTS, Qwen3-TTS, Orpheus, Kitten TTS and Supertonic also ship presets. Cloning-first models (Chatterbox, F5, Fish, XTTS) ship little or no curated voice pack and several have non-commercial weights.

### Cited Findings

#### Kokoro (hexgrad/Kokoro-82M)
- License: "This is an Apache-licensed model." v1.0 (2025-01-27) has 54 voices in 8 languages. "Kokoro was trained exclusively on permissive/non-copyrighted audio data and IPA phoneme labels." Training data may include synthetic audio from closed large-provider TTS, and excludes synthetic audio from open TTS models or "custom voice clones". Source: [HF model card](https://huggingface.co/hexgrad/Kokoro-82M)
- Full voice list with target quality, training duration and overall grade (grade key in VOICES.md: HH = 10 to 100 h, H = 1 to 10 h, MM = 10 to 100 min, M = 1 to 10 min) Source: [VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/raw/main/VOICES.md):
  - American English female (11): af_heart A (flagship, no target/duration listed), af_bella A- (HH, "fire"), af_nicole B- (HH, "headphones"/ASMR-like), af_aoede C+, af_kore C+, af_sarah C+, af_alloy C, af_nova C, af_sky C-, af_jessica D, af_river D.
  - American English male (9): am_fenrir C+, am_michael C+, am_puck C+ (all B target, H duration), am_echo D, am_eric D, am_liam D, am_onyx D, am_santa D-, am_adam F+ (lowest in set).
  - British English female (4): bf_emma B- (HH, best British female), bf_isabella C, bf_alice D, bf_lily D.
  - British English male (4): bm_fable C, bm_george C (both B target, MM duration), bm_lewis D+, bm_daniel D.
  - Japanese (5): jf_alpha C+, jf_gongitsune C, jf_tebukuro C, jf_nezumi C-, jm_kumo C-. Four tie to CC BY texts from the koniwa project; jf_alpha has no listed license.
  - Mandarin (8): zf_xiaobei, zf_xiaoni, zf_xiaoxiao, zf_xiaoyi, zm_yunjian, zm_yunxi, zm_yunxia, zm_yunyang, all D.
  - Spanish (3, ungraded): ef_dora, em_alex, em_santa. French (1): ff_siwis B- (CC BY SIWIS dataset, Edinburgh DataShare, under 11 h). Hindi (4): hf_alpha, hf_beta, hm_omega, hm_psi, all C. Italian (2): if_sara, im_nicola, both C. Brazilian Portuguese (3, ungraded): pf_dora, pm_alex, pm_santa.
  - VOICES.md lists license/data origin only for the Japanese and French voices above; the origin of the English voices is not documented there.
- Language codes for the pipeline: a (US English), b (UK English), e, f, h, i, j, p, z. Voices load by name or from a `.pt` tensor. Apache-2.0 repo. Source: [kokoro GitHub](https://github.com/hexgrad/kokoro)
- Kokoro-82M-v1.1-zh: 103 voices, English and Chinese, Apache-2.0. Chinese data from LongMaoData "granted freely and permissively"; English data is crowdsourced synthetic audio. Only three English voices: Maple (US F), Sol (US F), Vale (older UK F), about 1 h each. Source: [HF v1.1-zh card](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh)
- hexgrad publishes only Kokoro-82M, Kokoro-82M-v1.1-zh, styletts2 and kLegacy on HF (no newer English Kokoro found in the HF API on 2026-10-20). Source: [HF API, author hexgrad](https://huggingface.co/api/models?author=hexgrad&limit=20)

#### Piper (rhasspy/piper-voices, engine now OHF-Voice/piper1-gpl)
- Engine repo is GPL-3.0 (OHF-Voice/piper1-gpl, "Open Home Foundation is looking for maintainers"). Source: [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)
- Voices still live in `rhasspy/piper-voices` on HF (repo tag license: mit, 35 languages, last modified 2026-10-20; OHF-Voice has no models on HF). Docs: "The `MODEL_CARD` file for each voice contains important licensing information", "Piper is intended for personal use and text to speech research only", "Some voices may have restrictive licenses, however, so please review them carefully!" Source: [Piper VOICES.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/VOICES.md), [piper-voices](https://huggingface.co/rhasspy/piper-voices), [HF API](https://huggingface.co/api/models/rhasspy/piper-voices)
- Per-voice MODEL_CARD data for every English voice (read from the repo; "License:" lines quoted). Source for all rows: `https://huggingface.co/rhasspy/piper-voices/raw/main/en/<locale>/<voice>/<quality>/MODEL_CARD`.
  - Public domain or CC0 (safest): en_US-ljspeech (medium, high; public domain, LJ Speech), en_US-kristin (medium; LibriVox, "public domain", 11.5 h), en_US-john (medium; LibriVox, 12.5 h), en_US-norman (medium; LibriVox, 15.5 h), en_GB-cori (medium, high; LibriVox, 24 h), en_US-bryce (medium; "public domain", the trainer's own voice), en_US-joe (medium; CC0, OHF-Voice/voice-datasets), en_US-mike (medium; CC0), en_US-kathleen (low; CC0), en_US-reza_ibrahim (medium; CC0, Quran audio datasets).
  - CC BY 4.0 (attribution): en_US-libritts (high, 904 speakers, train-clean-360), en_US-libritts_r (medium, 904 speakers), en_GB-alba (medium; Edinburgh DataShare 10283/3270), en_GB-aru (medium, 12 speakers; Liverpool corpus), en_GB-vctk (medium, 109 speakers; Edinburgh 10283/3443).
  - Other permissive: en_US-sam (medium; Apache-2.0 per link), en_GB-northern_english_male (medium) and en_GB-southern_english_female (low): "CC-BY-SA 4.0 International" (share-alike, OpenSLR 83).
  - Non-commercial: en_US-ryan (low/medium/high; "CC BY-NC-SA 4.0", RyanSpeech), en_US-hfc_female and en_US-hfc_male (medium; CC BY-NC-SA 4.0, Hi-Fi Captain), en_US-l2arctic (24 speakers; CC BY-NC 4.0), en_GB-semaine (4 speakers; CC BY-NC-SA 4.0).
  - Unclear ("See URL" / "See LICENSE file"): en_US-amy (low, medium; mimic3-voices), en_US-danny (low), en_US-kusal (medium; mimic2), en_US-arctic (18 speakers; CMU Arctic), en_GB-alan (low, medium), en_GB-jenny_dioco (medium; Jenny dataset).
  - Research-only: en_US-lessac (low, medium, high), the most popular Piper voice and the base model many other voices are fine-tuned from. License page excludes use "for any commercial purpose, including the development, marketing, commercialisation, sale or licencing of voice synthesis or speech recognition products or services"; it grants use "exclusively for Research Purposes only". Source: [Lessac Blizzard 2013 license](https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html)
- Samples page for auditioning: rhasspy.github.io/piper-samples (linked from the Piper README, not fetched). Source: [piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)

#### Pocket TTS (Kyutai)
- Repo MIT; model card license cc-by-4.0. 26 built-in voices: English alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, eve, fantine, george, jane, jean, javert, marius, mary, michael, paul, peter_yearsley, stuart_bell, vera; plus giovanni (it), lola (es), juergen (de), rafael (pt), estelle (fr). Languages: English, French, German, Portuguese, Italian, Spanish (Dutch also listed on GitHub); about 6x real time on a MacBook Air M4 CPU using 2 cores. Source: [Pocket TTS GitHub](https://github.com/kyutai-labs/pocket-tts), [HF card](https://huggingface.co/kyutai/pocket-tts)
- Per-voice licenses on kyutai/tts-voices: voice-donations CC0 (volunteers, Unmute Voice Donation Project, 228 of 374 submissions verified); voice-zero CC0 (LibriVox picks); vctk CC BY 4.0; cml-tts/fr CC BY 4.0; alba-mackenna CC BY 4.0; expresso CC BY-NC 4.0 and ears CC BY-NC 4.0 ("Non-commercial use only"); unmute-prod-website mixed (degaulle-2.wav license "unclear"). "Voices are precomputed embeddings for the released weights", so they cannot be reused with community models. Source: [kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices), [Pocket TTS GitHub](https://github.com/kyutai-labs/pocket-tts)
- Default selection includes four Voice-Zero LibriVox voices (bill_boerst, caro_davy, peter_yearsley, stuart_bell), released CC0. Source: [HF commit adding Voice-Zero voices](https://huggingface.co/kyutai/tts-voices/commit/323332d33f997de8394f24a193e1a76df720e01a), [DeepWiki predefined voices](https://deepwiki.com/kyutai-labs/pocket-tts/7.2-predefined-voices)

#### Qwen3-TTS (Alibaba)
- Apache-2.0 repo and HF weights (VoiceDesign, CustomVoice, Base all `apache-2.0`). Nine CustomVoice presets (1.7B and 0.6B): Vivian, Serena, Uncle_Fu, Dylan (Beijing), Eric (Sichuan) native Chinese; Ryan ("Dynamic male voice with strong rhythmic drive") and Aiden ("Sunny American male voice with a clear midrange") native English; Ono_Anna (Japanese), Sohee (Korean). Ten languages. Source: [Qwen3-TTS GitHub](https://github.com/QwenLM/Qwen3-TTS), [VoiceDesign HF API](https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign)
- Only two native English presets (Ryan, Aiden), both male; no English female preset. Source: [Qwen3-TTS GitHub](https://github.com/QwenLM/Qwen3-TTS)

#### Orpheus (Canopy Labs)
- Apache-2.0 (HF card). Eight English presets, listed "in order of conversational realism (subjective benchmarks)": tara, leah, jess, leo, dan, mia, zac, zoe. Emotion tags: `<laugh>`, `<chuckle>`, `<sigh>`, `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`, `<gasp>`. Base model trained on "100k+ hours of English speech" (source and license not stated). Source: [Orpheus-TTS GitHub](https://github.com/canopyai/Orpheus-TTS), [HF card](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft)

#### Parler-TTS
- Apache-2.0. Trained on about 45K hours (parler-tts/mls_eng, parler-tts/libritts_r_filtered, synthetic speaker descriptions). 34 named speakers keep voices consistent, e.g. Jon, Lea, Gary, Jenna, Mike, Laura, invoked by name in the description text. Source: [parler-tts-large-v1](https://huggingface.co/parler-tts/parler-tts-large-v1)

#### Chatterbox (Resemble AI)
- MIT. `model.generate(text)` works with no reference clip, so a built-in default voice exists (origin not documented); a different voice needs `audio_prompt_path`. Every output carries the Perth neural watermark. Variants: Multilingual V3 (500M, 23+ languages), Turbo (350M, English, paralinguistic tags), Nano (110M, CPU). Source: [chatterbox GitHub](https://github.com/resemble-ai/chatterbox), [example_tts.py](https://raw.githubusercontent.com/resemble-ai/chatterbox/master/example_tts.py), [HF API](https://huggingface.co/api/models/ResembleAI/chatterbox)

#### Supertonic (Supertone)
- Code MIT; model OpenRAIL-M (HF license tag `openrail`). Supertonic 3: about 99M params, 31 languages, fixed preset voices (M1 to M5, F1 to F5 appear to exist; only M3 to M5 and F3 to F5 named on the README). No official open cloning; hosted Voice Builder shuts down after 2026-08-31. Source: [supertonic GitHub](https://github.com/supertone-inc/supertonic), [HF API](https://huggingface.co/api/models/Supertone/supertonic-3)

#### Kitten TTS
- Code Apache-2.0, "models are licensed separately"; 47 built-in voices claimed, eight named (Bella, Jasper, Luna, Bruno, Rosie, Hugo, Kiki, Leo); sizes 15M to 80M, plus a 1.7B "KittenTTS 2" under the Stellon Labs Community License. Source: [KittenTTS GitHub](https://github.com/KittenML/KittenTTS)

#### Cloning-first models with restrictive weights
- F5-TTS: code MIT, pretrained models CC-BY-NC "due to Emilia"; no bundled voices. Source: [F5-TTS GitHub](https://github.com/SWivid/F5-TTS), [HF API](https://huggingface.co/api/models/SWivid/F5-TTS)
- Fish Audio S2 Pro: Fish Audio Research License, "Research and non-commercial use is permitted free of charge"; control by free-form inline `[tags]`. Source: [fishaudio/s2-pro](https://huggingface.co/fishaudio/s2-pro)
- XTTS-v2: Coqui Public Model License; the docs example uses a built-in speaker (`speaker="Ana Florence"`, list via `--list_speaker_idx`); count not stated. Source: [Coqui XTTS docs](https://docs.coqui.ai/en/latest/models/xtts.html), [HF card](https://huggingface.co/coqui/XTTS-v2)
- Voxtral TTS (Mistral, 2026-03): HF license `cc-by-nc-4.0`. Source: [HF API](https://huggingface.co/api/models/mistralai/Voxtral-4B-TTS-2603)

### Inferences
- For zero-cost, no-recording, unambiguous licensing, the shortlist is Kokoro (Apache weights, curated voices), Pocket TTS (CC0/CC BY voice donors, light on CPU), and Piper voices whose MODEL_CARD says public domain, CC0 or CC BY (ljspeech, kristin, john, norman, cori, joe, libritts_r, alba, vctk).
- Piper's best-known voice (lessac) is research-only; personal ebook narration is arguably not "research" and not commercial either, so it sits in a gray zone. Avoid it if you want a clean license. Ryan, hfc_*, l2arctic, semaine are non-commercial: fine for strictly personal use, not for sharing a product.
- Kokoro has no per-voice license list for English voices, so its voice provenance is covered only by the model card's blanket "permissive/non-copyrighted" statement.
- The Apache label on Kokoro weights does not tell you about the voices' underlying data; the card says training could include synthetic audio from closed TTS providers.

### Gaps
- Origin and consent of Orpheus preset voices and Chatterbox's built-in default voice: not documented in the pages read.
- Supertonic's full voice list (M1/M2/F1/F2 not on README), Kitten TTS full 47-voice list and genders: not retrieved.
- Newer 2026 models users mention (Breeze TTS 2, Higgs Audio V3, OmniVoice, VibeVoice, IndexTTS2) were seen only in a Reddit thread and not license-checked. Source: [Reddit r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/comments/1wbpyp7/best_open_source_tts_right_now_for_narration/)
- Piper "ALIASES"/OHF fork: no separate OHF voice catalog was found; only the rhasspy HF repo is active.

## 2. Free reference-audio sources usable as the clone target

### Takeaway
The cleanest ready-made clone targets are Voice-Zero (154 CC0-labeled LibriVox/Archive.org clips, 7 to 12 s, pre-cleaned for Chatterbox/Pocket TTS) and the Kyutai CC0 voice-donations/voice-zero folders. Datasets: LibriVox/LJSpeech/Common Voice are free of restrictions; LibriTTS, LibriTTS-R, VCTK, Hi-Fi TTS are CC BY 4.0 (attribution); Emilia is non-commercial.

### Cited Findings
- Voice-Zero: "collection of open source compatible voice samples mostly from public domain and Creative Commons works", made for zero-shot engines such as Chatterbox and Pocket TTS; `voices/` "will always hold CC0-licensed samples", trimmed to 7 to 12 s, cleaned (RNNoise, Kanade, Resemble Enhance), with a trail back to the voice actor and original source file where possible. Maintainer asks "DO NOT suggest voice samples that aren't in the public domain". Repo license field on GitHub is NOASSERTION; the README states CC0 "unless otherwise noted". The voices directory held 154 `.flac` entries when listed via the GitHub API (e.g. bill_boerst, caro_davy, peter_yearsley, stuart_bell, jodi_krangle, david_clark). Last push 2026-05-14, 52 stars. Source: [Voice-Zero README](https://github.com/OwenTyme/voice-zero), [GitHub API](https://api.github.com/repos/OwenTyme/voice-zero/contents/voices)
- LibriVox: "all our recordings are public domain in the USA, but not necessarily in other countries", "you may do whatever you like with our recordings  to  you don't need permission"; texts are generally pre-1923. The page does not mention AI/ML use. Source: [LibriVox public domain page](https://librivox.org/pages/public-domain/)
- LJSpeech: single speaker Linda Johnson (LibriVox reader), 13,100 clips, "There are no restrictions on its use", public domain in the US and "most likely" elsewhere. Source: [LJ Speech page](https://keithito.com/LJ-Speech-Dataset/)
- LibriTTS (about 585 h, 24 kHz): CC BY 4.0. Source: [OpenSLR 60](https://www.openslr.org/60/)
- LibriTTS-R (quality-restored with Miipher): CC BY 4.0, asks users to cite the Koizumi et al. 2023 paper. The HF mirror (mythicinfinity/libritts_r) tags `cc-by-4.0` but its BibTeX cites by-nc-nd 4.0, an unreconciled conflict; trust the OpenSLR primary page. Source: [OpenSLR 141](https://www.openslr.org/141/), [HF mirror](https://huggingface.co/datasets/mythicinfinity/libritts_r)
- Hi-Fi TTS: 10 speakers, at least 17 h each, about 291.6 h, CC BY 4.0. Source: [OpenSLR 109](https://www.openslr.org/109/)
- VCTK 0.92: 110 speakers with various accents (Edinburgh DataShare page); CC BY 4.0 per HF dataset cards and a Interspeech 2024 table; older v0.80 was ODC-By. The DataShare page fetched did not render its license text, so CC BY 4.0 is from secondary sources. Source: [DataShare 10283/3443](https://datashare.ed.ac.uk/handle/10283/3443), [HF CSTR-Edinburgh/vctk](https://huggingface.co/datasets/CSTR-Edinburgh/vctk). Kyutai independently labels its VCTK voices CC BY 4.0 with attribution required. Source: [kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices)
- Common Voice: Mozilla describes its goal as "public domain datasets"; sentence text is CC0. Since October 2025 the datasets are "exclusively available through Mozilla Data Collective" (platform where creators set terms). Source: [Common Voice repo](https://github.com/common-voice/common-voice), [HF common_voice_17_0 notice](https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0), [Mozilla Data Collective](https://mozilladatacollective.com/)
- Emilia: CC BY-NC 4.0 ("only for non-commercial purposes"); Emilia-YODAS is CC BY 4.0; authors state they do not own copyright to the audio. Requires accepting access terms. Source: [Emilia HF](https://huggingface.co/datasets/amphion/Emilia-Dataset)
- Other CC0 voice pools: OHF/Nabu Casa voice datasets (25 voices, 18 locales, CC0, asks for citation; no consent statement) Source: [OHF-Voice/voice-datasets](https://github.com/OHF-Voice/voice-datasets); Kyutai voice-donations (CC0, volunteer-submitted) Source: [kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices).
- Qwen3-TTS Base: "3-second rapid voice clone", needs `ref_audio` plus `ref_text` transcript. Source: [Qwen3-TTS GitHub](https://github.com/QwenLM/Qwen3-TTS). Chatterbox: roughly 10 s reference clip. Source: [chatterbox GitHub](https://github.com/resemble-ai/chatterbox)

### Inferences
- What binds you: attribution (CC BY) applies when you share or publish; for private listening nothing is triggered. Whether attribution is owed on audio generated by a model that used a CC BY reference clip is unsettled and not addressed by any source read; if you share audiobooks, credit the voice source to be safe.
- Public-domain copyright status of a LibriVox recording does not equal consent to be voice-cloned by name; the readers are identifiable living people. Voice-Zero reduces that risk only by using volunteers who donated recordings to the public domain; prefer anonymous or pseudonymous donors (Kyutai voice-donations) or synthetic voices for the cleanest position.
- Emilia-derived weights (F5-TTS) make the generator itself non-commercial regardless of which reference voice you choose.

### Gaps
- No primary page confirmed VCTK's CC BY 4.0 text or Common Voice's CC0 text for the current Mozilla Data Collective distribution.
- No source on whether generated audio inherits dataset attribution obligations.
- LibriVox page does not address AI training or cloning of readers.

## 3. Voice mixing in Kokoro and text-described voice design

### Takeaway
Kokoro voices are style tensors, so averaging them is straightforward and supported by several wrappers; text-described voice design exists in Qwen3-TTS (VoiceDesign), Parler-TTS (description prompts) and Fish S2 (inline tags), but consistency across a whole book is the practical risk.

### Cited Findings
- Kokoro blending is a weighted average of voice tensors with weights summing to 1, for example `0.7*a + 0.3*b`; the default `af` voice is the mean of other American female voices except af_nicole. Blends are saved as new voice tensors. Source: [web search summary of Kokoro wrappers](https://github.com/nazdridoy/kokoro-tts) (search synthesis; see primary docs below)
- Kokoro-FastAPI syntax: `"af_bella(2)+af_sky(1)"`; "Ratios are automatically normalized to sum to 100%"; mixes can be aliased (`"narrator": "af_bella(2)+af_sky"`); `/v1/audio/voices/combine` returns a reusable `.pt`. Same README: "Only tune voices you have permission to use." Source: [Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- kokoro-tts CLI: `--voice "af_sarah:60,am_adam:40"` (two-voice blend with weights) or equal blend `"am_adam,af_sarah"`. Source: [nazdridoy/kokoro-tts](https://github.com/nazdridoy/kokoro-tts)
- Third-party recipe sites and nodes suggest e.g. Heart 60% + Bella 40% ("Warm Flame") Source: [offlinetts.com voice packs](https://offlinetts.com/voice-maker/packs/); ComfyUI node suggests Heart + Bella at 0.6 Source: [ComfyUI-Geeky-Kokoro-TTS](https://github.com/GeekyGhost/ComfyUI-Geeky-Kokoro-TTS). These are vendor opinions, not tested here.
- Same-gender mixes are reported stable; cross-gender unstable (observation about Pocket TTS, a feature request for Kokoro-style mixing in that repo). Source: [pocket-tts issue 127](https://github.com/kyutai-labs/pocket-tts/issues/127)
- Kokoro cloning experiments exist outside the model: KVoiceWalk (random-walk search for a Kokoro voice matching a target, HN, 2025-05) and KokoClone (zero-shot cloning on Kokoro, HN, 2026-03). The Kokoro model card itself says training excluded "custom voice clones". Source: [HN KVoiceWalk](https://news.ycombinator.com/item?id=44052295), [HN KokoClone](https://news.ycombinator.com/item?id=47252271), [HF Kokoro](https://huggingface.co/hexgrad/Kokoro-82M)
- Qwen3-TTS VoiceDesign (1.7B): create a voice from a natural-language `instruct` string; a designed clip can become a reusable clone prompt. Apache-2.0. Source: [Qwen3-TTS GitHub](https://github.com/QwenLM/Qwen3-TTS). The Alexandria audiobook project uses an LLM to write a voice description per character, VoiceDesign to render reference audio, then clones from it (MIT project). Source: [alexandria-audiobook](https://github.com/Finrandojin/alexandria-audiobook)
- Parler-TTS: describe gender, pitch, speed, noise and reverb in a description; named speakers (Jon, Lea, ...) for consistency. Source: [parler-tts-large-v1](https://huggingface.co/parler-tts/parler-tts-large-v1)
- A user converting novels with Kokoro said Qwen3-TTS gave "unnatural emotional shifts at the beginning of chunks". Source: [Reddit r/TextToSpeech](https://www.reddit.com/r/TextToSpeech/comments/1s6xiq7/tts_recommendation_for_upgrading_audiobooks_from/)
- Users complain a model whose voice changes every generation (Gemini) cannot be fixed even with RVC, and the voice-conversion workaround leaves artifacts. Source: [Reddit r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/comments/1wbpyp7/best_open_source_tts_right_now_for_narration/)

### Inferences
- Best low-risk path for a custom-sounding narrator: blend two same-gender Kokoro voices (e.g. af_heart + af_bella), save the tensor, and reuse it for the whole book so it stays identical.
- For design-by-description, generate one VoiceDesign (or Parler) sample you like, then freeze it as a clone reference rather than re-describing per chunk, to avoid drift.

### Gaps
- No primary Kokoro page documents blending; the evidence is wrapper READMEs and tutorials. The "default af is a mean" claim came from a search summary and was not verified at a primary page.
- No measured consistency data for VoiceDesign across a full-length book.

## 4. Which premade voices suit long-form narration according to listeners

### Takeaway
Listener evidence centers on Kokoro af_heart (most praised for long listening) with af_bella, bf_emma, bm_fable and am_michael as secondary picks; bm_george has weak support. Several users say text prep and chunking matter more than the voice, and some prefer Pocket TTS.

### Cited Findings
- "This year I have really moved to listening to all books read by the synthetic af_heart model. I love that voice so much. #1 Robertson Dean, #2 af_heart." (HN, 2026-07-13) Source: [HN comment by telxosis](https://news.ycombinator.com/item?id=48890421)
- "af_heart is a great voice to me while af_jessica I find annoying" after converting a 110-page book with an RTX 4060 (HN, 2025-08-10); af_jessica is graded D in VOICES.md. Source: [HN comment by nnashrat](https://news.ycombinator.com/item?id=44854851), [VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/raw/main/VOICES.md)
- "the af_heart voice is extremely clean", but Kokoro "isn't super expressive"; it avoids failure modes like random extra syllables (HN, 2025-09-03). Source: [HN comment by Uehreka](https://news.ycombinator.com/item?id=45116434)
- "only the default female voices (Heart/Bella) are usable, and very good" (HN, 2025-03-20). Source: [HN comment by buybackoff](https://news.ycombinator.com/item?id=43429710)
- A user making audiobooks with the pdf-narrator Kokoro frontend: "My favorite voice is am_michael" (HN, 2026-09-23). Source: [HN comment by exhilaration](https://news.ycombinator.com/item?id=49818923)
- Kokoro epub script user found generated audiobooks "pretty good. Some nice generic narration-like prosody", with phoneme-based pronunciation (HN, 2025-06). Source: [HN comment by skygazer](https://news.ycombinator.com/item?id=44253430)
- Reddit (r/TextToSpeech, 12 days before 2026-10-20): "How you chunk text matters more than which voice you pick", pauses add up over a chapter, and "Half the 'bad voice' problems are actually bad text"; Kokoro misreads "W-what", "Shhh", Roman numerals ("Chapter eye"). One commenter finds "Pocket TTS to be nicer to listen to than Kokoro", another prefers Kokoro. Source: [Reddit thread](https://www.reddit.com/r/TextToSpeech/comments/1x0qar4/things_i_learned_making_kokoro_sound_natural_on/)
- Reddit r/TextToSpeech (about 7 months ago): a Kokoro audiobook maker unsatisfied with voice quality for 600-page novels; replies point to Kitten TTS, Voxtral TTS (non-commercial) and IndexTTS, while another says Kokoro is "probably the best option for local voice generation" but below ElevenLabs/Gemini. Source: [Reddit thread](https://www.reddit.com/r/TextToSpeech/comments/1s6xiq7/tts_recommendation_for_upgrading_audiobooks_from/)
- Reddit r/audiobooks: "it is still not as good as a human narrator, but it is currently on top of the TTS benchmarks." Source: [Reddit thread](https://www.reddit.com/r/audiobooks/comments/1jk6uma/creating_audiobooks_with_kokoro/)
- Tag descriptions from a ComfyUI node README (vendor, not listener tests): af_heart "warm, friendly and natural"; bf_emma "refined, elegant"; bm_george "authoritative, professional, commanding" for business/education; bm_fable "narrative, expressive and storytelling". Source: [ComfyUI-Geeky-Kokoro-TTS](https://github.com/GeekyGhost/ComfyUI-Geeky-Kokoro-TTS). A review blog claims af_bella is best for long-form comfort and af_nicole for technical content. Source: [ReviewNexa](https://reviewnexa.com/kokoro-tts-review/) (low-confidence aggregator)
- No listener evidence for bm_george specifically was found on HN or Reddit searches; its only support is the README descriptor above. Official grade: bm_george C, bm_fable C, bf_emma B-, af_bella A-, af_heart A, am_michael C+. Source: [VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/raw/main/VOICES.md)
- Community voice audition site VoiceRankings (5,000+ voices, 50 models, scoring plus community re-ranking); a HN user linked its am_michael Kokoro sample. Its terms say nothing about voice licensing. Source: [voicerankings.com](https://voicerankings.com/)

### Inferences
- Female narrator: af_heart (A, widest anecdotal support), then af_bella (A-, most training data, HH). British female: bf_emma (B-, only British voice with HH data). Male: am_michael or am_fenrir/am_puck (all C+, the best-graded males); bm_fable over bm_george for fiction.
- Evidence is small-sample anecdotes; grades in VOICES.md reflect training data volume and hexgrad's estimate, not narration suitability ("subjective listening impressions will vary").

### Gaps
- No YouTube listening comparisons were reviewed.
- No systematic blind test of Kokoro voices for long-form audio was found.
- Reddit comment threads on voice-name preferences were mostly empty for bm_george and bf_emma.

## 5. Marketplaces and hubs of free voices: license and consent status

### Takeaway
There is no single trustworthy "free voice marketplace" for local open-source TTS; the good hubs are curated CC0/CC BY repos with stated licenses (Voice-Zero, Kyutai tts-voices, Piper MODEL_CARDs, OHF voice-datasets, OpenSLR). Commercial voice libraries and aggregator directories carry no export rights for local use.

### Cited Findings
- Piper voices (HF): license is per MODEL_CARD, ranging from public domain to research-only (see section 1); engine docs say personal use and research only and to "review them carefully". Source: [Piper VOICES.md](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/docs/VOICES.md)
- kyutai/tts-voices (HF): per-collection license table (CC0 / CC BY 4.0 / CC BY-NC 4.0 / one "unclear"); consent is addressed only for voice-donations (volunteers, with verification); "The page does not address consent" for VCTK, Expresso, EARS. Voices only work with the Kyutai weights. Source: [kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices)
- Voice-Zero (GitHub): CC0 clips traced to named LibriVox/Archive.org readers (see section 2). Source: [OwenTyme/voice-zero](https://github.com/OwenTyme/voice-zero)
- OHF-Voice/voice-datasets: crowdsourced CC0 voices from Home Assistant's Year of Voice, no consent statement on the page. Source: [OHF-Voice/voice-datasets](https://github.com/OHF-Voice/voice-datasets)
- Community HF repos of Kokoro voice files exist (cstr/kokoro-voices-GGUF 3,658 downloads, Joakim/kokoro-sv-voices, others at 0 downloads); these are format conversions or unvetted uploads and license is whatever the uploader tagged. Source: [HF models search](https://huggingface.co/api/models?search=kokoro%20voices&sort=downloads&limit=8)
- VoiceRankings: directory of 5,000+ AI voices across 50 models, includes paid Voice Studio and cloning; "© 2026 VoiceRankings. All rights reserved"; no voice licensing terms stated. Source: [voicerankings.com](https://voicerankings.com/)
- ElevenLabs Voice Library: access is a "limited, non-exclusive, non-transferable, non-sublicensable, revocable license" to the Services; Output may be used outside the Services only "subject to these Terms"; the Voice Library Addendum (not retrieved) governs Library voices. Not a source of reference audio for local models. Source: [ElevenLabs terms](https://elevenlabs.io/terms-of-use)
- Mozilla Data Collective: platform where datasets can be openly licensed, community-governed or priced; now the exclusive home of Common Voice. Source: [Mozilla Data Collective](https://mozilladatacollective.com/)
- Emilia: requires accepting terms, authors disclaim copyright ownership, indemnification clause; non-commercial. Source: [Emilia HF](https://huggingface.co/datasets/amphion/Emilia-Dataset)

### Inferences
- Treat any voice with no license line, or an upload on a general hub without a source dataset, as unlicensed. Prefer hubs where each file has a named license and source.
- Consent is the weak spot almost everywhere: licensed does not equal consented-to-cloning. Only Kyutai voice-donations and Voice-Zero (volunteer LibriVox readers who gave recordings to the public domain) have any consent story, and the LibriVox one is indirect.

### Gaps
- ElevenLabs Voice Library Addendum, HF Voice-Library-style spaces, and Piper samples page license not retrieved.
- No YouTube sources reviewed; could not verify any dedicated "free narrator voice" marketplace beyond those above.
