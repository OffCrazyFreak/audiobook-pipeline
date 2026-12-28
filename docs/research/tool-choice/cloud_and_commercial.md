# Cloud TTS APIs and commercial apps for turning a personal ebook library into audiobooks (as of 2026-10-20)

Access date for every "live page" below: 2026-10-20 (read this session). Where I only have a search-engine summary or a third-party blog, it is labelled "secondary". Dashes are avoided on purpose; ranges are written "X to Y".

Book model used for all cost math: 80,000 words = about 450,000 characters = about 533 minutes (8.9 hours) of audio at about 150 words per minute (my assumption, not a sourced figure). 100 books = 45,000,000 characters. Costs are list price, no tax, no retries or regenerations.

## 1. API pricing, limits, free tiers (live pages)

### Takeaway
Per-character list prices for usable long-form voices cluster at $15 to $30 per 1M characters (about $7 to $14 per book). ElevenLabs v4 is the quality leader but costs $40 to $80 per 1M (about $18 to $36 per book). Google Gemini 3.8 Flash TTS is the strongest quality per dollar among hosted APIs (about $7 per book until 2026-12-31, then it doubles). Amazon Polly Standard is cheapest at $4 per 1M but sits at the bottom of the quality board. Hume has announced the shutdown of its TTS API on 2026-11-13.

### Cited Findings

**OpenAI**
- gpt-4o-mini-tts: text input $0.60 per 1M tokens, audio output $12.00 per 1M tokens. tts-1: $15.00 per 1M characters. tts-1-hd: $30.00 per 1M characters. No newer dedicated TTS model is listed. Other audio models (gpt-audio, gpt-realtime family) are $20 to $64 per 1M audio output tokens and are conversational, not narration tools. — [OpenAI pricing](https://developers.openai.com/api/docs/pricing)
- The `input` parameter maxes out at 4,096 characters per request, so a book must be chunked (about 110 requests per book). Output formats: MP3, Opus, AAC, FLAC, WAV, PCM. — [OpenAI API reference, speech create](https://developers.openai.com/api/reference/resources/audio/subresources/speech/methods/create)
- OpenAI's TTS guide says usage policies require developers to "provide a clear disclosure to end users" that the voice is AI-generated (this is aimed at apps shown to others; a private listener is the author of the request). — [OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech)
- gpt-4o-mini-tts effective cost about $0.015 per minute is quoted by HN commenters, not by OpenAI's page. — [HN: OpenAI Audio Models](https://news.ycombinator.com/item?id=43426022) (via search summary; secondary)
- Artificial Analysis lists TTS-1 at $15 per 1M characters (Elo 1089, rank 47) and TTS-1 HD at $30 (Elo 1102, rank 40). gpt-4o-mini-tts was not on the board I read. — [Artificial Analysis provider voice leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**ElevenLabs**
- API TTS billed per 1,000 characters: v4 $0.08; v4 Turbo $0.04; v3 $0.08; v3 Conversational $0.04; v2 Multilingual $0.08; Flash/Turbo $0.04. Plans: Free $0, Starter $6/mo, Creator $22/mo ($11 first month), Pro $99/mo, Scale $299/mo, Business $990/mo. Included characters appear to be 10K/75K/275K/1.238M/3.738M/12.375M for v4-class models and double for Turbo-class (the page lists allowances without plan labels; this mapping is inferred by the fetch tool, only the Creator 275K figure was confirmed). — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Artificial Analysis shows Eleven v4 Turbo at Elo 1330 (rank 1, $40 per 1M chars), Eleven v4 at 1328 (rank 2, $80 per 1M), Eleven v3 at 1181 ($100 per 1M), Multilingual v2 at 1096 ($100). — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)
- Terms: free users may use the Services "only for non-commercial purposes"; paid users may use commercially; you retain rights to Output and may use it outside the Services; you "may not provide Input or create Output for which you do not have all the rights necessary"; ElevenLabs takes a perpetual license to your content to run/improve the service, with an opt-out for training in account settings. — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use)
- The TTS pricing page does not state a commercial-license rule for TTS output; it only mentions it for Music (Starter and up). — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)

**Google Cloud TTS (live pricing page read through the T3 browser, JS-rendered)**
- Chirp 3: HD voices: first 1 million characters per month free, then $30 per 1M characters. Instant custom voice $60 per 1M (no free tier). — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- Other voice types: Standard $4 per 1M (4M free/month); WaveNet $4 (4M free); Neural2 $16 (1M free); Polyglot preview $16 (1M free); Studio $160 (1M free). — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- Gemini-TTS (token billed, no free tier listed): Gemini 3.8 Flash TTS (Preview) input $0.50 and output $9.00 per 1M tokens through 2026-12-31, then input $1.00 and output $18.00 from 2027-01-01. Gemini 3.8 Flash-Lite TTS (Preview) output $6.00 now, $12.00 from 2027-01-01. Gemini 2.5 Flash TTS output $10.00; Gemini 3.1 Flash TTS (Preview) $1.00 in / $20.00 out; Gemini 2.5 Pro TTS $1.00 in / $20.00 out. Footnote: "Audio tokens correspond to 25 tokens per second of audio." — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- Request limit: 5,000 total bytes per synthesis request (cannot be raised). Chirp 3 HD: 200 requests/min/project. Long Audio Synthesis has request-rate quotas only (100/min); no input size given on the quotas page. — [Google TTS quotas](https://docs.cloud.google.com/text-to-speech/quotas)
- Gemini TTS model IDs: gemini-3.8-flash-tts, gemini-3.8-flash-lite-tts, gemini-3.1-flash-tts-preview, gemini-2.5-pro-preview-tts; 30 prebuilt voices, hundreds more in an extended library; Gemini 3.8 Flash lists "long-form narrations requiring rock-solid voice and room-tone stability" as a use case; no max input length is stated. — [Gemini speech generation docs](https://ai.google.dev/gemini-api/docs/speech-generation)
- Artificial Analysis: Gemini 3.8 Flash TTS Elo 1279 (rank 5) at $16.5 per 1M chars; Gemini 3.8 Flash-Lite TTS 1251 (rank 8) at $11.0; Gemini 3.1 Flash TTS 1212 at $18.3; Chirp 3 HD 1061 (rank 60) at $30; Neural2 894 at $16; Studio 1077 at $160; WaveNet 918 at $4. — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**Azure Speech (live page read through the T3 browser, JS-rendered)**
- Text to Speech, Standard Voice: "Neural/Neural HD Flash (real-time and batch)" $15 per 1M characters. Neural HD and MAI-Voice show "N/A" on the page I read (probably region or access gated; unverified why). Free F0 tier: 0.5 million characters/month for Neural. Container/disconnected Standard instance: $4 per 1M (5M free/month on the free container instance). Commitment tiers: $960 per month for 80M characters ($12 overage per 1M). — [Azure Speech pricing](https://azure.microsoft.com/en-us/pricing/details/speech/)
- Artificial Analysis: Azure HD 2.5 Elo 1140 (rank 30) at $22 per 1M; Azure Neural 1034 at $15. — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**Amazon Polly**
- Per 1M characters: Standard $4.00, Neural $16.00, Long-Form $100.00, Generative $30.00. Free tier per month: Standard 5M; Neural 1M, Long-Form 500K, Generative 100K (the last three for first 12 months). New AWS customers from 2025-07-15 may also get up to $200 credits. — [Amazon Polly pricing](https://aws.amazon.com/polly/pricing/)
- Limits: SynthesizeSpeech up to 3,000 billed characters and 10 minutes of audio; async StartSpeechSynthesisTask up to 100,000 billed characters per task (so a 450K book is about 5 tasks). — [Polly quotas](https://docs.aws.amazon.com/polly/latest/dg/limits.html)
- Artificial Analysis: Polly Generative Elo 1066 ($30), Long-Form 1029 ($100), Neural 897 ($16), Standard 831 ($4, last place). — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**Cartesia**
- 1 credit = 1 TTS character. Free $0 (20K credits/mo, no commercial license, 2 concurrent TTS); Pro $5 (100K credits, commercial license, 3 concurrent); Startup $49 (1.25M credits); Scale $299 (8M credits); overage per 1M credits $65 (Pro), $45 (Startup), $38 (Scale), and overage must be enabled or requests block. Page estimates 750 to 800 credits per audio minute. — [Cartesia pricing](https://cartesia.ai/pricing)
- Artificial Analysis: Sonic 3.6 Elo 1290 (rank 4, Aug 2026) at $49 per 1M; Sonic 3.5 1191; Sonic 3 1056. — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**Deepgram Aura**
- Aura-2 $0.030 per 1,000 characters pay-as-you-go ($0.027 Growth); Aura-1 $0.0150 per 1,000 ($0.0135 Growth). New accounts get $200 free credit that does not expire (usable for any service). PAYG TTS concurrency up to 45. — [Deepgram pricing](https://deepgram.com/pricing)
- Aura does not appear on the Artificial Analysis board I read. Per-request character limit not verified.

**Hume (Octave)**
- Hume's changelog dated 2026-10-02: "Hume is sunsetting the TTS and EVI APIs." Both are supported until 2026-11-13 12:01 a.m. EST; account data is erased afterward (download generated audio first). — [Hume changelog](https://dev.hume.ai/voice/changelog)
- Hume's public pricing page had no Octave pricing. Artificial Analysis lists Octave 2 Elo 1055 at $87.5 per 1M and Octave TTS 1038 at $87.5. Third-party plan figures conflict ($7.60, $50 to $150 per 1M) and are not reliable. — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

**New 2026 entrants and cheap options (Artificial Analysis, Elo / list price per 1M characters)**
- Qwen-Audio-3.1-TTS-Plus (Alibaba) 1298 / $19.3 (rank 3); Qwen-Audio-3.0-TTS-Plus 1264 / $19.3.
- Realtime TTS-2 1262 / $20.8; Realtime TTS-2 Flash 1216 / $10.4.
- Fish Audio Drama 3 Preview 1247 / $15.0; Fish Audio S2.1 Pro 1187 / $15.0.
- Simba 3.2 1245 / $6.6 (rank 10, cheapest high-Elo entry on the board).
- Voxtral 3 TTS (Mistral) 1218 / $13.0; Falcon 2 1153 / $10.0; Soniox TTS Real-Time v2 1179 / $14.2.
- Kokoro 82M v1.0 (open weights) 1065 / $0.7 via API; self-hosting is free.
- Source for all rows: [Artificial Analysis provider voice leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice). The board is the vendors' default voices judged by blind listener votes on short samples, so it does not measure multi-hour consistency. I did not verify these vendors' own pricing pages, limits or terms.

### Inferences
- Ranking by Elo per dollar: Gemini 3.8 Flash-Lite and Flash, Simba 3.2, Qwen-Audio-3.1 Plus, Fish Audio, Voxtral 3 beat the incumbents by a wide margin. Chirp 3 HD (Elo 1061 at $30) and Polly Neural/Long-Form are poor value versus Gemini TTS.
- Gemini's 2027-01-01 price doubling means cost math is time sensitive: batch a library before 2026-12-31 if relying on the preview price (assumes the preview models stay available and unchanged).
- OpenAI's 4,096-character cap, Google's 5,000-byte cap and Polly's 3,000-character cap all require chunking at sentence boundaries; per-chunk voice drift is the main long-form risk (see section 4).

### Gaps
- Not verified: Deepgram and Cartesia per-request character limits, ElevenLabs per-request limit, Azure per-request and batch-synthesis limits.
- Azure "Neural HD" price shows N/A on the live page; the $22 figure comes from Artificial Analysis only.
- gpt-4o-mini-tts effective per-minute cost is not on OpenAI's page; I derived about $8 per book from token math and an HN quote.
- ElevenLabs plan-to-allowance mapping is inferred by the fetch tool.
- Artificial Analysis quality-per-dollar numbers are not long-form listening tests; TTS Arena (Hugging Face) rendered no usable leaderboard text, so it was not used.

## 2. Consumer apps and services

### Takeaway
Only a few consumer products accept your own EPUB/PDF and let you keep an audio file: NaturalReader (MP3 conversion, character-capped, secondary source) and Speechify Premium (MP3 download claimed by secondary sources; official limits page does not mention export). ElevenReader and Voice Dream read aloud in-app but do not export audio. Apple Books, Google Play Books and Audible/Amazon auto-narration are author/publisher programs, not tools for your own library.

### Cited Findings
- ElevenReader: Free plan 10 hours of text to audio per month; Ultra "$8.25/mo billed annually" or $11/month with unlimited text to audio for your imports and offline download. Supports PDF, DOCX, EPUB, Markdown, TXT. Official FAQ: the app "is only for personal listening and reading", asks you to "only upload content you have the right to use", and says exporting audio is not in the app but possible "on our web platform or with the ElevenLabs app". — [ElevenReader](https://elevenreader.io/)
- ElevenReader Ultra offline downloads: 10 per month, each up to 16 hours, in-app only (secondary summary, not on the homepage text I read). — [ElevenReader search summary](https://elevenreader.io/blog/best-pricing-more-value) (secondary)
- Speechify Premium: $29/month or $139/year per a 2026 pricing summary; pricing page lists Premium at $29/month, 1,000+ voices, 60+ languages, Google Drive/Dropbox/OneDrive integrations, and does not mention uploads or audio export. — [Speechify pricing](https://speechify.com/pricing/)
- Speechify usage limits: Premium baseline 150,000 premium-voice words per month (guaranteed with 30 days notice), raised to 1,000,000 words per month for calendar 2026; the page contradicts itself on the expiry date; after 2026 extras are discretionary. It may restrict accounts for "resale or broadcast use" or bot/script use. No audio export limit is stated. — [Speechify usage limits](https://speechify.com/usage-limits)
- Speechify MP3 export: secondary sources say Premium allows offline MP3 download, with one citing about 50 hours of export per year; sources conflict on the free tier. — search summary of [Reedsy review](https://reedsy.com/blog/speechify-review/) and others (secondary, possibly stale)
- NaturalReader (secondary sources dated Jul to Oct 2026; the official pricing page URLs returned 404 to my fetcher): Free has no MP3 conversion; Lite $13.90/month or $79/year with 1M MP3 characters per month; Plus $20.90/month or $119/year; Pro $25.90/month or $159/year, with 1M shared MP3 characters per month on Plus and Pro; MP3s from personal plans are personal use only, commercial is a separate product. — [Toolproven](https://toolproven.com/blog/naturalreader-pricing), [TextToLab](https://texttolab.com/blog/naturalreader-pricing) (secondary)
- Voice Dream Reader: iOS/macOS, imports PDF, DRM-free EPUB, DAISY, TXT; subscription around $79.99/year for new users per secondary sources; none of the sources I read confirms audio file export. — [Stork review](https://www.stork.ai/en/voice-dream-reader), [Spokt](https://spokt.net/guides/voice-dream-reader-alternative.html) (secondary). The official feature list URL returned 404.
- Apple Books digital narration: for authors only, via aggregators (Draft2Digital, Ingram CoreSource, PublishDrive); ebook must be distributed on Apple Books, English, reflowable, you must hold audio rights; free to authors; one to two months turnaround; no voice control. Not usable for your own library. — [PublishDrive Apple Books help](https://help.publishdrive.com/apple-books-digital-narration) (secondary), [Apple Books for Authors](https://authors.apple.com/audiobooks)
- Google Play Books auto-narrated audiobooks: Partner Center program, you "must own the audiobook rights" to the ebook, uploaded as EPUB, free during Beta, 35+ voices per one guide, and audiobook must be listed for sale on Google Play. Built for publishers selling audiobooks, not for private conversion. — [Google Play Books auto-narrated policies](https://support.google.com/books/partner/answer/10013009?hl=en)
- Audible Virtual Voice / Amazon KDP AI narration: author and publisher tool (invite beta from 2023, Audible expanded to publishers in May 2025); no found feature for readers to narrate their own books. Kindle VoiceView/Assistive Reader are read-aloud only. — [TechCrunch 2025-05-13](https://techcrunch.com/2025/05/13/audible-is-expanding-its-ai-narrated-audiobook-library/), [Travsonic](https://www.travsonic.com/audible-virtual-voice-audiobook-narration/) (secondary)
- DRM: most Kindle/Apple/Kobo purchases are DRM-protected and cannot be fed to cloud TTS tools or uploaded without removal; DRM-free EPUB/PDF works. — [speechgeneration.ai EPUB guide](https://speechgeneration.ai/epub-to-audio) (secondary)

### Inferences
- For a personal library, ElevenReader Ultra ($99/year) is the cheapest premium-voice listening option but offers no portable files. If you need real MP3/M4B files, the realistic choices are a hosted API plus your own script, NaturalReader or Speechify (confirm export limits before paying).
- NaturalReader's 1M MP3 characters per month is about 2 books per month; 100 books would take about 45 months of subscription (about 4 years, roughly $300 at $79/year Lite, up to $570 at Pro $159/year), so APIs are cheaper for bulk conversion.

### Gaps
- No official NaturalReader, Voice Dream, or Speechify help-center page could be fetched (404 or JS-only); their export rules and caps are secondary.
- Pocket-style apps: not researched beyond Speechify and ElevenReader.
- Whether Speechify Premium's premium-voice word cap (150K per month baseline) applies to MP3 export is not stated.

## 3. Terms of service for personal use

### Takeaway
No ToS I read forbids generating and keeping audio from a book you own for private listening, but the terms put the burden on you to have rights to the input, and several tie permitted use to plan type. I read ElevenLabs, OpenAI (guide), ElevenReader, Speechify limits, NaturalReader (secondary). I did not read Google, Azure or AWS service terms in full. This is a summary of published terms, not legal advice.

### Cited Findings
- ElevenLabs: free plan is non-commercial only; paid permits commercial; you must have all rights necessary for Input and Output; you keep rights to Output and may use it outside the service; ElevenLabs gets a perpetual, irrevocable license to your content for service operation, with a training opt-out. — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use)
- ElevenReader FAQ: personal listening and reading only; upload only content you have the right to use. — [ElevenReader](https://elevenreader.io/)
- OpenAI: usage policies require disclosing to end users that the voice is AI-generated. — [OpenAI TTS guide](https://developers.openai.com/api/docs/guides/text-to-speech)
- Speechify: may pause premium voice access for suspected account sharing, resale, broadcast use or bot/script use. — [Speechify usage limits](https://speechify.com/usage-limits)
- NaturalReader: MP3 from personal plans is personal use only (secondary). — [Toolproven](https://toolproven.com/blog/naturalreader-pricing)
- Google Play Books and Apple Books narration programs require that you hold the audiobook rights, which a reader of a purchased ebook does not. — [Google Play Books policies](https://support.google.com/books/partner/answer/10013009?hl=en), [PublishDrive](https://help.publishdrive.com/apple-books-digital-narration) (secondary)

### Inferences
- Sending a full copyrighted text to a vendor API means the vendor processes your copy; ElevenLabs' content license and training opt-out matter more than OpenAI/Google/AWS for privacy, but I did not read those vendors' data terms.
- Sharing or selling the audio is outside "personal use" on every service reviewed; keep files private.

### Gaps
- Not read: Google Cloud, Azure and AWS service-specific terms on generated audio (AWS service terms page was truncated before the Polly section), Cartesia and Deepgram terms, Speechify full ToS.
- DRM circumvention law is outside scope and not researched.

## 4. Quality reputation and people's experience

### Takeaway
Practitioners rate ElevenLabs as the best-sounding and most expensive, OpenAI as good for the price but prone to drift and flat fiction delivery, and local Kokoro as good for nonfiction but monotone for fiction. Quality complaints centre on emotion, pacing and mispronounced symbols, not on whether the audio is intelligible.

### Cited Findings
- HN "I generated 70k audiobooks with OpenAI TTS": author puts OpenAI TTS at about $0.84 per hour of audio and ElevenLabs about 10 times more; one commenter says ElevenLabs "is much better than OpenAI", another says OpenAI voices "sound better than almost all of the human-read ones on Librevox", another that output "choke[s]" with odd emphasis; workaround is 4,000-character chunks; author says it is "not great for fiction right now". — [HN 40961385](https://news.ycombinator.com/item?id=40961385)
- HN "Generate audiobooks from E-books with Kokoro-82M": commenters say Kokoro is quick and "sounds better than many books on Audible" but "lacks emotion and is monotone for fiction"; one says ElevenLabs is "price prohibitive for personal use" for full books; one reports about 33 characters per second on all CPUs (slow), and a music theory book mispronounced "C#" and skipped diagrams. — [HN 42708773](https://news.ycombinator.com/item?id=42708773)
- HN "ePub to Audiobook Converter" (p0n1/epub_to_audiobook): one user paid $10 via OpenAI for a roughly 300 page German epub. — [HN 42006973](https://news.ycombinator.com/item?id=42006973)
- Artificial Analysis blind-vote Elo (short samples): ElevenLabs v4 Turbo 1330 > Qwen-Audio-3.1 Plus 1298 > Cartesia Sonic 3.6 1290 > Gemini 3.8 Flash 1279 > ... > TTS-1 HD 1102 > Azure Neural 1034 > Polly Neural 897 > Polly Standard 831. — [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice)

### Inferences
- The HN data is 2024 to early 2025 (OpenAI tts-1 and Kokoro v1.0 era). The 2026 models (Eleven v4, Gemini 3.8) are not covered by any long-form listening report I found.
- Elo from short clips overstates how well a voice holds up over 9 hours; only ElevenLabs and Gemini explicitly market long-form stability (Gemini docs say so; not independently verified).

### Gaps
- No Reddit threads were retrievable (blocked or not returned); no YouTube review was read. People evidence is Hacker News only (three threads).
- No 2026 independent long-form test of Gemini 3.8 Flash TTS, Eleven v4 or Qwen-Audio-3.1.

## 5. Cost per 80,000-word book and per 100-book library

### Takeaway
Cheapest decent hosted APIs run about $2 to $14 per book ($180 to $1,350 per 100 books). Best quality per dollar is Gemini 3.8 Flash-Lite or Flash TTS at about $5 to $7.30 per book until 2026-12-31 (about $9.70 to $14.50 after). Top quality (ElevenLabs v4 Turbo) is about $18 per book, and v4 about $36. Free tiers can cover a book or more per month on Google Chirp 3 HD, Azure F0 and Polly Standard.

All figures below are my arithmetic from the list prices cited in section 1, for 450,000 characters, and for Gemini 800,000 audio tokens (533 min x 60 x 25 tokens per second) plus about 110,000 text tokens (assuming 4 characters per token, my assumption).

### Cited Findings (calculations from sourced prices)

| Option | Basis | Per book | 100 books (45M chars) |
|---|---|---|---|
| Eleven v4 (API) | $80 per 1M | $36.00 | $3,600 |
| Eleven v4 Turbo / Flash (API) | $40 per 1M | $18.00 | $1,800 |
| Cartesia Sonic (list on AA) | $49 per 1M | $22.05 | $2,205 |
| Cartesia Pro plan | $5 incl 100K + $65 per 1M | $27.75 (one month) | n/a |
| Cartesia Startup / Scale plan | $49 per 1.25M / $299 per 8M | about $17 to $18 at full use | about $1,680 to $1,900 |
| Amazon Polly Long-Form | $100 per 1M | $45.00 | $4,500 |
| Amazon Polly Generative | $30 per 1M | $13.50 | $1,350 |
| Amazon Polly Neural | $16 per 1M | $7.20 | $720 |
| Amazon Polly Standard | $4 per 1M | $1.80 | $180 |
| OpenAI tts-1-hd | $30 per 1M | $13.50 | $1,350 |
| OpenAI gpt-4o-mini-tts | about $0.015 per min (secondary) | about $8 | about $800 |
| OpenAI tts-1 | $15 per 1M | $6.75 | $675 |
| Google Chirp 3 HD | $30 per 1M, 1M free/month | $13.50 ($0 within free tier) | about $1,320 in one month; about $990 if spread over 12 months using the free tier each month |
| Gemini 3.8 Flash TTS | $9 per 1M audio tokens (to 2026-12-31) | about $7.30 | about $730 |
| Gemini 3.8 Flash TTS | $18 per 1M audio tokens (from 2027-01-01) | about $14.50 | about $1,450 |
| Gemini 3.8 Flash-Lite TTS | $6 per 1M audio tokens (to 2026-12-31) | about $4.90 | about $490 |
| Gemini 3.8 Flash-Lite TTS | $12 per 1M audio tokens (from 2027-01-01) | about $9.70 | about $970 |
| Azure Neural / HD Flash | $15 per 1M, 0.5M free/month on F0 | $6.75 ($0 on free tier if one book per month) | about $675 |
| Deepgram Aura-2 | $30 per 1M | $13.50 | $1,350, minus $200 free credit |
| Deepgram Aura-1 | $15 per 1M | $6.75 | $675, minus $200 free credit |
| Kokoro via API | about $0.7 per 1M (AA) | about $0.32 | about $32 |
| Kokoro self-hosted | compute only | $0 | $0 (hours of CPU time per book per HN) |
| ElevenReader Ultra | $99 per year, unlimited own imports | in-app listening only, no export | $99 per year |
| NaturalReader Lite/Plus/Pro | 1M MP3 chars/month cap (secondary) | about 0.45 of a month's quota | about 45 months of subscription; $79 to $159 per year each |
| Speechify Premium | $139 per year, 1M words/mo in 2026 | within cap (80K words per book) | 8M words, about 8 months at 1M words per month; export unverified |

- Source prices: [OpenAI](https://developers.openai.com/api/docs/pricing), [ElevenLabs](https://elevenlabs.io/pricing/api), [Google](https://cloud.google.com/text-to-speech/pricing), [Polly](https://aws.amazon.com/polly/pricing/), [Azure](https://azure.microsoft.com/en-us/pricing/details/speech/), [Cartesia](https://cartesia.ai/pricing), [Deepgram](https://deepgram.com/pricing), [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice), [ElevenReader](https://elevenreader.io/), [Speechify limits](https://speechify.com/usage-limits).
- Cross-check: Artificial Analysis lists Gemini 3.8 Flash at $16.5 per 1M characters and Flash-Lite at $11.0, which gives $7.43 and $4.95 per book, matching my token-based estimate.
- Cross-check from users: HN reports $5.50 for a 240 page book and $10 for a 300 page book on OpenAI TTS, consistent with the $6.75 to $13.50 range. — [HN 42006973](https://news.ycombinator.com/item?id=42006973), [AI-Audiobook-Maker README via search summary](https://github.com/wowitsjack/AI-Audiobook-Maker) (secondary)

### Inferences
- Best quality per dollar (hosted, personal use): Gemini 3.8 Flash TTS (Elo 1279, about $7.30 per book now). Cheaper but lower: Flash-Lite (1251, about $4.90). Cheapest strong non-Google options on the board: Simba 3.2 (1245, $6.6 per 1M, about $3 per book) and Qwen-Audio-3.1 Plus (1298, $19.3 per 1M, about $8.70 per book), whose terms and pricing I did not verify on vendor pages.
- Best absolute quality: ElevenLabs v4 Turbo (1330, about $18 per book) is nearly tied with v4 (1328, $36), so v4 is poor value versus Turbo for audiobooks.
- Best free route: Google Chirp 3 HD 1M free characters per month covers two books per month at no cost; Azure F0 covers about one book per month; Polly Standard free 5M characters (about 11 books) is the cheapest but lowest quality.
- Avoid for this job: Polly Long-Form ($45 per book, Elo 1029), Google Studio ($160 per 1M), Hume (shutting down), OpenAI gpt-realtime/gpt-audio models ($64 per 1M audio tokens).
- Consumer apps beat APIs only if listening in-app is enough (ElevenReader Ultra at $99 a year for unlimited own imports) and lose when you want portable files for 100 books.
- Prices are list; add 10 to 30 percent for regenerated chunks if you tune pronunciation (my assumption, not sourced).

### Gaps
- Real-world audio duration per 450K characters varies by voice and speaking rate; the 25 tokens per second and 150 words per minute assumptions drive the Gemini and gpt-4o-mini-tts numbers.
- Qwen, Simba, Fish, Voxtral and other new entrants: pricing is from Artificial Analysis only; limits and terms not checked, and some may require non-US accounts.
- Gemini TTS free tier in AI Studio was not found on the pages I read.
- Google 2027 price doubling applies to the Preview 3.8 models; whether other models also change is not stated on the page.
