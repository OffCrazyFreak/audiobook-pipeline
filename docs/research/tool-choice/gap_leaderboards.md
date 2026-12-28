# TTS quality leaderboards and benchmarks for free/open-weights models (access date 2026-10-20)

Method note for the report writer. The T3 browser could not be used: every attempt to open a tab failed with "Too many server browser tabs are open" because eight tabs owned by sibling agents were already open (checked with t3_preview_list; I did not close tabs I do not own). I read the same live pages through other routes instead:
- Artificial Analysis (AA) pages via WebFetch, which returns the server-rendered table, summarised by a small model. Rows were returned as 18/98/45-row tables whose counts match the page text, but treat individual Elo digits as "as read by the fetch tool". The AA numbers also move by a few points between fetches (see conflicts below).
- Hugging Face Open TTS Leaderboard and TTS Arena V2 via their own live JSON/Gradio endpoints (the same data the pages render), queried with curl. These are exact.
- Papers via arXiv HTML/PDF text. Licences via the Hugging Face model API and raw LICENSE files.

## 1. Artificial Analysis TTS leaderboard: open-weights ranking, Elo, licences

### Takeaway
On AA's Provider Voice Arena (human preference, 98 models, 18 open weights) the open-weights top is Fish Audio Drama 3 Preview 1247, Breeze TTS 2 1221, Ming-3.0-tts 1188, Fish Audio S2 Pro 1113, then a cluster around 1100 to 1040 (Step Audio EditX, Voxtral TTS, Kokoro, Magpie, Maya1, OpenAudio S1 Mini, Higgs Audio V3), with Chatterbox at 1024. Almost every top open-weights model is research/non-commercial licensed; the permissive-licence leaders are Ming-3.0-tts (MIT), Kokoro (Apache 2.0), Chatterbox (MIT) and Step Audio EditX (Apache 2.0 per a secondary roundup).

### Cited Findings
Top open-weights list, Provider Voice Arena, read 2026-10-20 (there are only 18 open-weights entries, so the "top 15" is the first 15 of 18). Elo, 95% CI half-width, release date, AA API price per 1M chars. Licence column is from the Hugging Face model API or LICENSE file, not from AA (AA's page has no per-model licence column) - [AA open-weights leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights):

| Open rank | Model | Elo (CI) | Released | Licence flag |
|---|---|---|---|---|
| 1 | Fish Audio Drama 3 Preview | 1247 (+/-15) | Oct 2026 | NON-COMMERCIAL: Fish Audio Research License ([HF fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3), license: other) |
| 2 | Breeze TTS 2 | 1221 (+/-14) | Aug 2026 | NON-COMMERCIAL: "breezeblue-research-and-non-commercial-license" ([HF](https://huggingface.co/BreezeBlue/Breeze-TTS-2)) |
| 3 | Ming-3.0-tts | 1188 (+/-14) | Oct 2026 | MIT ([HF inclusionAI/Ming-3.0-tts-0.5B](https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B)) |
| 4 | Fish Audio S2 Pro | 1113 (+/-12) | Mar 2026 | NON-COMMERCIAL: Fish Audio Research License ([LICENSE.md](https://huggingface.co/fishaudio/s2-pro/raw/main/LICENSE.md)) |
| 5 | Step Audio EditX | 1099 (+/-12) | Feb/Mar 2026 | Apache 2.0 per secondary roundup only (not verified here) |
| 6 | Voxtral TTS (Mistral) | 1091 (+/-12) | Mar 2026 | cc-by-nc-4.0 per [HF Open TTS Leaderboard](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard) (model Voxtral-4B-TTS-2603) |
| 7 | Kokoro 82M v1.0 | 1065 (+/-11) | Jan 2025 | Apache 2.0 ([HF](https://huggingface.co/hexgrad/Kokoro-82M)) |
| 8 | Magpie-Multilingual 357M (NVIDIA) | 1063 (+/-12) | Feb 2026 | "custom" per HF Open TTS Leaderboard |
| 9 | Maya1 | 1047 (+/-12) | Jun 2025 | not checked |
| 10 | OpenAudio S1 Mini | 1044 (+/-20) | Jun 2025 | not checked |
| 11 | Higgs Audio V3 TTS | 1043 (+/-13) | Jun 2026 | NON-COMMERCIAL with a free "Creator Use Grant" that explicitly covers audiobooks and monetised creator channels if Boson AI's Higgs Audio is acknowledged ([LICENSE](https://huggingface.co/bosonai/higgs-tts-3-4b/raw/main/LICENSE)) |
| 12 | Chatterbox | 1024 (+/-11) | May 2025 | MIT ([HF](https://huggingface.co/ResembleAI/chatterbox)) |
| 13 | Zonos-v0.1 | 1000 (anchor of the scale) | Feb 2025 | not checked |
| 14 | VibeVoice 1.5B | 956 (+/-14) | Aug 2025 | MIT per HF Open TTS Leaderboard |
| 15 | OpenVoice v2 | 956 (+/-13) | Apr 2024 | not checked |
(16 XTTS v2 916, 17 StyleTTS 2 892, 18 MetaVoice v1 847.)

- The AA main page lists 98 models; the top closed models for scale are Eleven v4 Turbo 1330, Eleven v4 1328, Qwen-Audio-3.1-TTS-Plus 1298, Sonic 3.6 1290, Gemini 3.8 Flash TTS 1279. Open-weights models in the full list by overall position: Drama 3 Preview #9, Breeze TTS 2 #11, Ming-3.0-tts #19, Fish S2 Pro #37, Step Audio EditX #41, Voxtral TTS #46, Kokoro #57 (tie with a closed Maya 2 Flash at 1065), Magpie #58, Maya1 #68, OpenAudio S1 Mini #69, Higgs Audio V3 #70, Chatterbox #78 - [AA TTS leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard)
- Closed Chatterbox HD (Resemble's hosted product) scores 1109 and is not flagged open weights; open Chatterbox scores 1024 - same AA page.
- Alibaba's "Qwen3 TTS" (930) and "Qwen3 TTS Flash" (942) appear on AA as API products and are NOT flagged open weights; the open-weights Qwen3-TTS checkpoints are not scored on AA as a separate entry (a roundup also says Qwen3-TTS is not scored on the arena) - same AA page; [Pinggy roundup](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- AA's Controlled Voice Arena (same 8 cloned voices for every model, 45 models) read 2026-10-20: Ming-3.0-tts 1068 (#1 open, overall #13), Fish Audio Drama 3 Preview 1059, Breeze TTS 2 1018, OpenAudio S1 Mini 1005, Voxtral TTS 1005, Fish Audio S2 Pro 1002, Higgs Audio V3 TTS 958, Chatterbox 931, XTTS v2 827, OpenVoice v2 807. Overall leader there is HeyGen Voice 1198, then Qwen-Audio-3.1-TTS-Plus 1184, Eleven v4 Turbo 1158 - [AA controlled-voice leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/controlled-voice)
- Ming-3.0-tts: AA announced it as the #1 open-weights model in the Controlled Voice Arena and #1 on Pronunciation Robustness at 93.2% (level with Drama 3 Preview, ahead of Eleven v4 at 91.7%), per secondary coverage of AA's X post; the post itself returned HTTP 402 to my fetch - [AA on X](https://x.com/ArtificialAnlys/status/2112389514404462613); [AICoder summary](https://aicoder.com/news/news-20261019-ant-ling-ming-3-0-open-source-speech-models). Ming 0.5B is a dense 0.5B, MIT, 44.1 kHz, 7 languages plus Sichuanese and Cantonese, with a 7.9B MoE (1.3B active) "tiny" variant also MIT - same sources; HF licence tag confirmed ([HF Ming-3.0-tts-tiny](https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny)).
- Drama 3 is a 35B MoE (3B active), 83 languages, about 36 GB of weights (35.9B parameters on HF), needs a GPU with >= 48 GB in FP8 per secondary coverage, and is NOT commercially free - [Fish Drama 3 coverage (search summary)](https://www.eesel.ai/blog/fish-audio-drama-3); [HF fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3)
- Breeze TTS 2: weights on HF, 3.47B parameters, English and Chinese in the open release, time to first audio reported under 40 ms by BreezeBlue's own post (a different roundup says about 133.6 ms) - [BreezeBlue blog](https://breezeblue.ai/blog/breeze-tts-2-artificial-analysis-open-weights-no-1); [HF](https://huggingface.co/BreezeBlue/Breeze-TTS-2)
- Kokoro 82M is AA's cheapest listed model at about $0.65 to $0.7 per 1M chars - AA open-weights page.
- Fish Audio S2 Pro's licence is the Fish Audio Research License: research and non-commercial free, any commercial use (including hosted service, internal business operations, anything charged for) needs a separate licence - [LICENSE.md](https://huggingface.co/fishaudio/s2-pro/raw/main/LICENSE.md). One roundup lists S2 Pro as Apache 2.0; that conflicts with the licence file and is wrong - [Cartesia licence comparison](https://www.cartesia.ai/learn/open-source-tts) lists it as non-commercial.

Conflicts and snapshot drift (AA updates continuously): a search snippet of the same open-weights page gave Drama 3 1244, Breeze 1222, S2 Pro 1116, EditX 1097; the later WebFetch gave 1247, 1221, 1113, 1099. Third-party posts from Aug 2026 give Breeze 1215 and S2 Pro 1125 (BreezeBlue; [AlphaSignal](https://alphasignal.ai/news/breezeblue-s-breeze-tts-2-tops-open-weights-voice-ai-with-1-215-elo)). Treat differences of under about 10 points as noise; the CIs are +/-11 to 15.

### Inferences
- For a free, personal audiobook use case the Elo leaders (Drama 3, Breeze 2, S2 Pro) are usable only non-commercially and the first needs a 48 GB GPU; Ming-3.0-tts (MIT, 0.5B) is the only top-3 open model with a permissive licence.
- Kokoro at 1065 sits about 160 Elo below Drama 3/Breeze 2 but is the smallest and cheapest and is above Chatterbox (1024) by about 40 Elo on this arena.

### Gaps
- AA licence flags: AA does not show per-model licences on the leaderboard page; licences above come from HF. Step Audio EditX, Maya1, OpenAudio S1 Mini, Zonos, OpenVoice v2 licences not verified.
- F5-TTS, Sopro, VoxCPM2, OmniVoice, Pocket TTS, MOSS-TTS, IndexTTS2 and open Qwen3-TTS do not appear on AA's open-weights list at all (the 18-row list above is complete).
- I could not use the T3 browser (tab limit), so numbers are from fetched page text, not screenshots.

## 2. TTS Arena V2 and other 2026 arenas/benchmarks

### Takeaway
TTS Arena V2 (human voting) still lists Chatterbox (1476) and Kokoro v1.0 (1473, inactive) as the only well-known open models; it has very few open-weights entries, flags only Kokoro and Veena as "open", and has no entry for Qwen3-TTS, VoxCPM2, Fish S2.x, Higgs 3 etc. The most useful new open-weights comparison is Hugging Face's Open TTS Leaderboard (launched 2026-09-08, objective metrics, latest results 2026-10-19), which I read in full below.

### Cited Findings
TTS Arena V2 (read from its live JSON API, 39 rows, Elo scale around 1400 to 1560, different from AA's) - [API](https://tts-agi-tts-arena-v2.hf.space/api/leaderboard), [Space](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2), [docs](https://docs.ttsarena.org/):
- Open-weights-relevant rows: OpenAudio S2 1515 (+/-31, 539 votes; not flagged open by the arena), OpenAudio S1 1504, Chatterbox 1476 (+/-20, 1784 votes), Kokoro v1.0 1473 (+/-23, 1033 votes, flagged open, inactive), Magpie Research Preview 1469, NeuTTS Max 1435, Magpie Multilingual 1402, Maya 1 1406, Veena 1360 (flagged open, inactive).
- Closed leaders for scale: Vocu V3.0 1559, Aurora 1563, Inworld TTS MAX 1553, MiniMax Speech 2.8 HD 1535, Eleven v3 1496. The "rank" field is a tiered/lower-bound ordering and is not strictly sorted by Elo; Chatterbox ranks 28th.
- The arena's own "open" boolean is incomplete (Chatterbox, OpenAudio S2 not flagged), so do not filter on it. Its docs say voting needs a Hugging Face login and accounts at least 30 days old (per search summary of the docs) - [docs](https://docs.ttsarena.org/). The original TTS-AGI/TTS-Arena Space is a legacy Space that redirects to V2.
- Chatterbox and Kokoro are separated by only 3 Elo with overlapping CIs on the arena - [Arena API](https://tts-agi-tts-arena-v2.hf.space/api/leaderboard).

Hugging Face Open TTS Leaderboard (objective, not human preference). Code and data: [Space](https://huggingface.co/spaces/hf-audio/open_tts_leaderboard) (queried via its Gradio API, results version "19-10-2026"), [GitHub](https://github.com/huggingface/open-tts-leaderboard), [HF blog 2026-09-30](https://huggingface.co/blog/open-tts-leaderboard). Setup: Seed-TTS-eval (en, zh) and CV3-Eval (9 languages, 500 samples each); WER/CER by Qwen3-ASR-1.7B; speed RTFx on 1x H200 at batch 32 where supported; speaker similarity (SIM) by WavLM; streaming TTFA on A100/CPU. Prompts are sentence-length eval set items, not long-form. Hugging Face's own blog argues arenas cannot keep pace with TTS releases because only 16 of 92 AA models are open weights (blog).

English, Seed-TTS + CV3-Eval average, default voice (no cloning), WER in percent, lower is better; RTFx higher is faster (on H200, so GPU-class dependent). Rank is the leaderboard's own:

| # | Model | Avg WER | RTFx | Params (B) | Licence (as listed) | Cloning |
|---|---|---|---|---|---|---|
| 1 | Kokoro-82M | 0.93 | 71.15 | 0.08 | Apache 2.0 | no |
| 2 | Paradee-8M-v1.0 | 0.96 | 5.85 | 0.01 | Apache 2.0 | no |
| 3 | Supertonic-3 | 1.01 | 47.32 | 0.1 | Open RAIL-M | no |
| 4 | Fish Audio s2-pro | 1.06 | 0.40 | 4.95 | custom (non-commercial) | yes |
| 5 | OmniVoice | 1.10 | 37.56 | 0.81 | cc-by-nc | yes |
| 6 | Kyutai pocket-tts | 1.11 | 9.09 | 0.1 | cc-by-4.0 | yes |
| 7 | Fun-CosyVoice3-0.5B-2512 (RL) | 1.17 | 5.88 | 0.11 | cc-by-4.0 | yes |
| 8 | Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.17 | 13.32 | 1.92 | Apache 2.0 | no (preset voices) |
| 9 | Chatterbox (ChatterboxTTS) | 1.20 | 2.07 | 0.8 | MIT | yes |
| 10 | Breeze-TTS-2 | 1.27 | 3.32 | 3.47 | custom (non-commercial) | yes |
| 11 | LFM2.5-Audio-1.5B | 1.27 | 1.78 | 1.53 | custom | no |
| 12 | VibeVoice-Realtime-0.5B | 1.30 | 2.71 | 1.36 | MIT | no |
| 13 | NVIDIA Magpie multilingual 357M | 1.56 | 12.68 | 0.31 | custom | no |
| 16 | Higgs-tts-2-3b-base | 1.71 | 15.37 | 5.38 | custom | yes |
| 17 | IndexTTS-2.5 | 1.73 | 2.23 | 1.67 | custom (Bilibili model licence) | yes |
| 19 | MOSS-TTS | 1.81 | 3.43 | 8.49 | Apache 2.0 | yes |
| 23 | Voxtral-4B-TTS-2603 | 2.17 | 46.84 | 4.0 | cc-by-nc-4.0 | no |
| 24 | Higgs-tts-3-4b | 2.74 | 53.66 | 4.65 | custom (non-commercial plus creator grant) | yes |
| 28 | VoxCPM2 | 3.88 | 1.80 | 2.38 | Apache 2.0 | yes |
| 30/31 | VibeVoice-1.5B-hf / 7B-hf | 5.25 / 5.51 | 22.54 / 14.78 | 2.7 / 9.34 | MIT | yes |
(Rows 14, 15, 18, 20 to 22, 25 to 27, 29 omitted: seamless-m4t-v2 1.57, Inflect-Micro-v2 1.69, speecht5 1.79, AuK 1.92, Qwen3-Omni 1.98, AuK-Flash 2.17, NeuTTS-nano 3.04, csm-1b 3.40, Inflect-Nano 4.18.)

English, voice-cloning mode, Seed-TTS + CV3-Eval, with speaker similarity (SIM, higher is better). 17 ranked models:

| # | Model | Avg WER | SIM | RTFx | Licence |
|---|---|---|---|---|---|
| 1 | Higgs-tts-3-4b | 1.05 | 64.69 | 43.34 | custom |
| 2 | OmniVoice | 1.18 | 71.98 | 20.44 | cc-by-nc |
| 3 | Fish s2-pro | 1.24 | 62.03 | 0.40 | custom |
| 4 | Qwen3-TTS-12Hz-1.7B-Base | 1.29 | 69.33 | 7.49 | Apache 2.0 |
| 5 | Kyutai pocket-tts | 1.39 | 46.70 | 8.91 | cc-by-4.0 |
| 6 | Fun-CosyVoice3-0.5B-2512 (RL) | 1.43 | 58.25 | 5.43 | cc-by-4.0 |
| 7 | AuK | 1.53 | 75.08 | 4.38 | MIT |
| 8 | AuK-Flash | 1.55 | 74.19 | 22.58 | MIT |
| 9 | MOSS-TTS | 1.61 | 64.89 | 10.72 | Apache 2.0 |
| 10 | IndexTTS-2.5 | 1.79 | 56.29 | 1.98 | custom |
| 11 | Breeze-TTS-2 | 1.81 | 65.46 | 3.12 | custom |
| 12 | VoxCPM2 | 2.23 | 70.87 | 1.79 | Apache 2.0 |
| 13 | Higgs-tts-2-3b-base | 2.89 | 65.97 | 2.15 | custom |
| 14/15 | NeuTTS-nano (and q8 gguf) | 3.04 | 37.2 / 37.0 | 1.43 / 8.27 | custom |
| 16 | VibeVoice-7B-hf | 3.91 | 59.08 | 16.57 | MIT |
| 17 | VibeVoice-1.5B-hf | 4.42 | 56.03 | 22.13 | MIT |

- Chatterbox is absent from the English cloning table with both datasets (it is listed in the Seed-TTS-only cloning view: WER 1.07, SIM 59.51, rank 10 of 19). Seed-TTS-only cloning: Higgs-3 0.71, Qwen3-TTS Base 0.77, AuK-Flash 0.80, AuK 0.90, pocket-tts 0.92, VoxCPM2 0.97 (SIM 72.72), OmniVoice 0.98, Fish s2-pro 1.00, Chatterbox 1.07, IndexTTS-2.5 1.18, Breeze-2 1.36, MOSS-TTS 1.48 - same Space.
- Multilingual (CV3-Eval, 9 languages, no cloning) ranks only models with all nine languages: OmniVoice 2.80 avg WER, Fish s2-pro 3.23, Qwen3-TTS CustomVoice 3.64, MOSS-TTS 3.78, VoxCPM2 4.47, seamless-m4t 6.93, CosyVoice3 7.56, Higgs-tts-3-4b 7.95 (Spanish 19.39, French 9.61, an outlier), Qwen3-Omni 9.90, Chatterbox Multilingual 10.70 - same Space.
- Streaming tab: blog says Pocket TTS is strong for streaming on GPU and CPU - [HF blog](https://huggingface.co/blog/open-tts-leaderboard). I did not pull the A100/CPU TTFA numbers.
- Seed-TTS-eval and CV3-Eval are the only 2026 objective sets here. The leaderboard has no F5-TTS and no Sopro rows at all (the cloning list of 19 models and the default list of 31 contain neither) - same Space.

Other benchmarks:
- EmergentTTS-Eval (model-as-a-judge win rate vs gpt-4o-mini-tts): original paper covers older open models (Bark, Sesame-1B, Zonos, Tortoise, Orpheus), not the 2026 set - [arXiv 2505.23009](https://arxiv.org/pdf/2505.23009). Secondary claims only: Fish S2 Pro 81.88% win rate ([blog roundup via search](https://www.tryspeakeasy.io/blog/open-source-text-to-speech-2026)) and Boson claims Higgs-tts-2 #1 on it. I found no public live EmergentTTS-Eval table ranking the thirteen models you listed.
- dots.tts report (arXiv 2606.07080) reports dots.tts at a 49.2% EmergentTTS-Eval win rate as the leading open-source model, judged by Gemini-2.5-Pro, reference gpt-4o-mini-tts - [arXiv](https://arxiv.org/pdf/2606.07080) (via search summary; table not read).

### Inferences
- The only source that scores your whole list in one place with identical methodology is the HF Open TTS Leaderboard; use it for intelligibility, cloning similarity and speed, and AA/Arena only for naturalness preference.
- Objective WER differences of 1.0 vs 1.3 are not audible differences for audiobooks; SIM and long-form stability matter more.

### Gaps
- TTS Arena V2 has no Qwen3-TTS, VoxCPM2, Fish S2 Pro, Higgs 3, OmniVoice, Pocket TTS, MOSS-TTS or IndexTTS rows (checked all 39 rows).
- EmergentTTS-Eval's live leaderboard and dots.tts Table 5 not read.
- Sopro and F5-TTS have no leaderboard coverage found anywhere (only self-described HF model cards).

## 3. Where the thirteen named models sit relative to each other

### Takeaway
No single leaderboard covers all thirteen. Combining AA Elo (preference), HF Open TTS Leaderboard (WER/SIM) and licences: Fish S2 Pro and Breeze 2 and Higgs 3 lead on quality but are non-commercial; Qwen3-TTS, VoxCPM2, MOSS-TTS, Kokoro, Chatterbox, Pocket TTS (CC-BY-4.0) are the permissive/free options; F5-TTS and Sopro are unranked.

### Cited Findings
Per-model facts. AA = Artificial Analysis Provider Voice Elo. HF = HF Open TTS Leaderboard (default voice avg WER English / cloning WER and SIM English). Licence from HF API unless noted:
- Kokoro 82M: AA 1065 (overall #57, open #7); TTS Arena V2 1473; HF default-voice English WER 0.93 (rank 1 of 31), RTFx 71; no cloning; Apache 2.0 - AA, Arena, HF sources above.
- Chatterbox: AA 1024 (open #12); Arena 1476; HF English WER 1.20 default (rank 9), cloning WER 1.07 and SIM 59.51 on Seed-TTS-only; Chatterbox Multilingual poor in non-English (10.70 avg WER); MIT - sources above.
- Qwen3-TTS (open 1.7B): no AA open-weights entry (AA's "Qwen3 TTS" 930 is the hosted API); HF default CustomVoice WER 1.17 (rank 8), cloning Base WER 1.29, SIM 69.33; Apache 2.0 - sources above and [HF Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base).
- F5-TTS: not on AA, Arena, or HF Open TTS Leaderboard. the HF weights repo SWivid/F5-TTS is tagged cc-by-nc-4.0 ([HF](https://huggingface.co/SWivid/F5-TTS)). In SwanBench-Speech long-form single-speaker it scored CER 0.072 / WER 0.113, prosody 3.41 (below IndexTTS-2 3.64 and VibeVoice 3.90) ([arXiv 2605.28618](https://arxiv.org/html/2605.28618)).
- VoxCPM2: not on AA; HF default-voice WER 3.88 (rank 28 of 31, hurt by something in default mode), cloning WER 2.23 and SIM 70.87 (third best SIM tier, behind AuK 75/OmniVoice 72), on Seed-TTS-only cloning WER 0.97; Apache 2.0 ([HF](https://huggingface.co/openbmb/VoxCPM2)). Its authors' tech report cites EmergentTTS-Eval and Seed-TTS-Eval ([arXiv 2606.06928](https://arxiv.org/html/2606.06928v1)).
- OmniVoice (k2-fsa): not on AA; HF default WER 1.10 (rank 5), cloning WER 1.18 with the best SIM among large models (71.98), best multilingual (2.80 avg WER; supports 646 languages per leaderboard); weights are CC-BY-NC (code Apache 2.0) per the project README ([README](https://raw.githubusercontent.com/k2-fsa/OmniVoice/main/README.md)).
- Pocket TTS (Kyutai, 0.1B): not on AA; HF default WER 1.11 (rank 6), cloning WER 1.39 but weak SIM 46.7; CC-BY-4.0; praised for CPU/GPU streaming - HF sources above.
- MOSS-TTS: not on AA; HF default WER 1.81 (rank 19), cloning WER 1.61 / SIM 64.89, multilingual 3.78; Apache 2.0, 8.49B in that checkpoint (MOSS-TTS-v1.5 on HF is Apache 2.0) - HF sources; [HF OpenMOSS-Team/MOSS-TTS-v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5).
- Sopro (v2-turbo, 120M, Apache 2.0, en/pt/fr/de, cloning from 5 to 20 s, streaming, CPU/browser): no leaderboard entry found anywhere; only its own model card - [HF samuel-vitorino/sopro-v2-turbo](https://huggingface.co/samuel-vitorino/sopro-v2-turbo).
- IndexTTS2 / IndexTTS-2.5: AA none; HF lists IndexTTS-2.5 (not 2): default WER 1.73 (rank 17), cloning WER 1.79 / SIM 56.29 (weak); licence "bilibili-model-license" ([HF](https://huggingface.co/IndexTeam/IndexTTS-2.5)). In the Hume benchmark IndexTTS2 was 3rd on long-form speaker stability (see section 4).
- Fish S2 Pro: AA 1113 (open #4), Controlled Voice 1002; HF default WER 1.06 (rank 4) but RTFx 0.40 (slowest tier), cloning WER 1.24 / SIM 62.03; Fish Audio Research License (non-commercial). Newer closed API variant "Fish Audio S2.1 Pro (Oct 2026)" is on AA at 1187 but not flagged open weights - sources above.
- Higgs 3 (higgs-tts-3-4b / "Higgs Audio V3"): AA 1043 (open #11), Controlled Voice 958; HF cloning rank 1 by WER (1.05; 0.71 Seed-TTS-only), SIM 64.69, RTFx 43 but default-voice WER 2.74 and Spanish 19.39 multilingual outlier; Boson non-commercial licence with a free Creator Use Grant for audiobooks/podcasts with attribution - sources above.
- Breeze 2: AA 1221 (open #2), Controlled Voice 1018; HF default WER 1.27 (rank 10), cloning WER 1.81 / SIM 65.46, RTFx about 3; English/Chinese only; non-commercial licence - sources above.
- Ordering by AA Elo among those on AA: Breeze 2 (1221) > Fish S2 Pro (1113) > Kokoro (1065) > Higgs V3 (1043) > Chatterbox (1024). Ordering by HF cloning WER (English): Higgs-3 1.05 < OmniVoice 1.18 < Fish 1.24 < Qwen3 1.29 < Pocket 1.39 < MOSS 1.61 < IndexTTS-2.5 1.79 < Breeze 1.81 < VoxCPM2 2.23. Ordering by SIM: OmniVoice 71.98 > VoxCPM2 70.87 > Qwen3 69.33 > Breeze 65.46 > MOSS 64.89 > Higgs-3 64.69 > Fish 62.03 > IndexTTS 56.29 > Pocket 46.70.

### Inferences
- Among permissively licensed models, Qwen3-TTS (Base for cloning), VoxCPM2 and MOSS-TTS give the best similarity-plus-accuracy combination on objective numbers; Kokoro is the best no-cloning accuracy/speed pick; Chatterbox is mid-pack on accuracy and its multilingual variant is weak outside English.
- OmniVoice is top on cloning similarity and multilingual accuracy but its weights are non-commercial.

### Gaps
- No single human-preference ranking covers Qwen3-TTS, VoxCPM2, OmniVoice, Pocket TTS, MOSS-TTS, Sopro, F5-TTS, IndexTTS2. The HF leaderboard is objective only.
- HF leaderboard "Average WER" is shown as a number in percent as returned; I did not verify units against the dataset (the results CSV is gated, HTTP 401).

## 4. Long-form (multi-minute) stability benchmarks for open TTS

### Takeaway
There is no standard multi-minute or hours-long stability leaderboard for open TTS. Three partial sources exist: Hume's RW-Voice-EQ Bench (human-rated long-form speaker stability, Kokoro first), Qwen's own long-text WER test (200 to 2000 words) and a 2026 paper showing open autoregressive models (Qwen3-TTS, VoxCPM2) fail badly on prompts over 1500 words without a fix. SwanBench-Speech covers long-form expressiveness but not the models you named.

### Cited Findings
- RW-Voice-EQ Bench (Hume AI, arXiv 2607.14846, 16 Jul 2026): human-rated "Long-Form Speaker Stability" dimension, 80 prompts, 5,985 ratings (the table's two further columns, 134,800 and 22.52, are not labelled in the text I extracted), scale 1 to 5 where higher means less degradation over the clip (volume, noise, artifacts, pacing, identity drift), averaged over two long-form ranges. Only the top five per dimension are published. Kokoro-82M 3.54 +/- 0.04 (first), Cartesia Sonic 3.5 3.53, IndexTTS2 3.52 +/- 0.04, Fish Audio S2 3.50 +/- 0.02, CSM-1B 3.44 +/- 0.04 (fifth). Other open models tested but not in the top five for long-form (scores not published): VibeVoice-1.5B, Qwen3-TTS (CustomVoice), Higgs Audio v2 and v3, Chatterbox, Dia, Parler-TTS, XTTS-v2, TADA-3B, Fish Speech. The paper states short-form quality does not guarantee long-form stability and that identity-stable systems can under-express - [arXiv PDF text](https://arxiv.org/pdf/2607.14846); [arXiv abstract](https://arxiv.org/abs/2607.14846). Exact clip durations for the two long-form ranges were not stated in the text I extracted.
- Qwen3-TTS Technical Report: authors' own long-text test, 100 texts of 200 to 2000 words, ASR WER: Qwen3-TTS-25Hz-1.7B 1.533 (long-zh) and 1.571 (long-en); VibeVoice degraded strongly in Chinese (WER above 22); comparison included Higgs-Audio-v2, VibeVoice and VoxCPM. Vendor-authored, internal data - [arXiv 2601.15621](https://arxiv.org/pdf/2601.15621) (via search-result summary; I did not read the table).
- "Taming Long-form Text-to-Speech" (arXiv 2609.16989): reports that recent open-weights autoregressive models, naming Qwen3-TTS and VoxCPM2, degrade on prompts over 1500 words. With Qwen3-TTS-0.6B, worst of 10 seeds, WER on prompts over 1500 words was 35.2% without the proposed LACI inference fix and 3.4% with it (5.4% on prompts under 500 words); a sliding-window speaker similarity metric (wSIM) went from 0.01 to 0.47 on 120 s reference audio; catastrophic generations (WER above 30%) fell from 26% to below 1% - [arXiv abs](https://arxiv.org/abs/2609.16989). This is evidence that unfixed Qwen3-TTS can fail on long single passes, so chunking is needed.
- SwanBench-Speech (arXiv 2605.28618): 1,101 samples, 17 scenarios, average 228.6 words per sample, acoustic consistency, prosodic coherence and expressive hierarchy metrics. Open models tested on single-speaker long-form: ZipVoice, SparkTTS, CosyVoice2/3, GLM-TTS, MegaTTS3, IndexTTS2, FishSpeech-1.5, F5-TTS, VibeVoice. VibeVoice best on prosody/richness/hierarchy (3.90/3.71/3.34); IndexTTS-2 timbre 0.94, WER 0.135, sound fidelity 2.77 (worst); FishSpeech-1.5 best fidelity 4.10; F5TTS CER 0.072. Qwen3-TTS, VoxCPM, Higgs, Chatterbox, MOSS-TTS, Kokoro not tested - [arXiv HTML](https://arxiv.org/html/2605.28618). Samples are about 230 words (roughly 1.5 minutes), so this is "long-form" in a modest sense.
- Instavar practical test on an RTX 3090 Ti rated VoxCPM 1.5, Qwen3-TTS 1.7B (SDPA backend) and IndexTTS2 as "Good" for long-text stability; qualitative only - [Instavar](https://instavar.com/research/tts/open-source-tts-models) (via search summary, not opened).
- CodeSOTA lists long-form stability (voice drift, omissions, repetitions on 5 to 15 minute prompts) as planned, not published - [CodeSOTA speech hub](https://www.codesota.com/speech) (via search summary).
- Human reports: HN user says Qwen3-TTS's local clone feature produced an audiobook "quite well" for their mother - [HN comment 49991975](https://news.ycombinator.com/item?id=49991975); a Show HN, "Convert ePub files to audiobooks using qwen3-TTS" - [HN 46737968](https://news.ycombinator.com/item?id=46737968). Anecdotal. A Reddit LocalLLaMA/TextToSpeech thread read by a sibling agent was not part of my retrieval; Reddit's JSON search endpoint returned nothing to curl.

### Inferences
- Kokoro and IndexTTS2 have the only published human evidence of staying consistent over longer clips (Hume); Qwen3-TTS and VoxCPM2 have published evidence of failing on very long single prompts. For ebooks, chunk by paragraph/chapter section regardless of model.
- Hume's Fish Audio S2 result is for the hosted/Replicate variant of fishaudio/s2-pro, so it applies to the same weights but through someone else's serving setup.

### Gaps
- No benchmark covers multi-hour synthesis; none publishes Pocket TTS, Sopro, OmniVoice, MOSS-TTS or Breeze 2 long-form stability; Hume does not publish scores beyond the top five.
- Taming Long-form TTS: I only read the abstract, so the full table of baselines (Fish, Higgs, etc.) is unknown.
- No Hacker News or Reddit thread debating the AA open-weights ranking was found; the HN items surfaced were unrelated to TTS ranking (two were speech-to-text).
