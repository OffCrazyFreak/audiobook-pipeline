# Male American donor voices for zero-shot TTS audiobook cloning (legally free), as of 2026-10-21

URL bases used below:
- HF = https://huggingface.co/kyutai/tts-voices/resolve/main/
- VZ = https://raw.githubusercontent.com/OwenTyme/voice-zero/main/voices/

## Which male American voices do tool authors, lists and users recommend or default to?

### Takeaway
No community ranking of male American donor clips exists for audiobooks. I found no Reddit or HN thread comparing them (Voice-Zero README, Kyutai card, ezlocalai PR and the Pocket TTS HN thread give no ranking). The only "endorsements" are structural: Kyutai put bill_boerst, peter_yearsley, stuart_bell, caro_davy (Voice-Zero) and VCTK p360 (michael), p315 (george) into the Pocket TTS catalog. Of those, only bill_boerst, michael and george are plausibly male American.

### Cited Findings
- Kyutai's built-in Pocket TTS English catalog: bill_boerst = voice-zero/bill_boerst.wav, caro_davy, peter_yearsley, stuart_bell (voice-zero); charles p254, george p315, michael p360, paul p259 (vctk); javert = voice-donations/Butter.wav, marius = voice-donations/Selfie.wav, jean = ears/p010. Source files listed — [pocket-tts README](https://raw.githubusercontent.com/kyutai-labs/pocket-tts/main/README.md)
- The kyutai/tts-voices voice-zero folder holds only Pocket TTS's "default selection"; licences: voice-zero CC0, voice-donations CC0, vctk CC BY 4.0, expresso and ears CC BY-NC 4.0 (non-commercial, so excluded) — [kyutai/tts-voices](https://huggingface.co/kyutai/tts-voices)
- vctk subset: only mic1 recordings, sentence 23 per speaker, also `_enhanced.wav` versions (ai-coustics); voice-donations: 228 of 374 anonymous volunteer submissions passed verification, CC0, no metadata — [tts-voices README](https://huggingface.co/kyutai/tts-voices/raw/main/README.md)
- Pocket TTS card advises cleaning the sample because "the audio quality of the sample is also reproduced"; prohibits cloning "without explicit and lawful consent" — [pocket-tts README](https://raw.githubusercontent.com/kyutai-labs/pocket-tts/main/README.md)
- Voice-Zero: CC0 clips from LibriVox, Archive.org, freesound, trimmed to about 7-12 s, noise-reduced, Kanade-resynthesized, upscaled; built for Chatterbox and Pocket TTS; README gives no recommended voices and no gender — [Voice-Zero repo](https://github.com/OwenTyme/voice-zero)
- Voice-Zero accent labels "are often based on guesswork"; only the two Celebration of Dialects and Accents (CDA) volumes are described as accurate; some Canadians may be labelled American — [voices/README.md](https://raw.githubusercontent.com/OwenTyme/voice-zero/main/voices/README.md)
- ezlocalai imported 154 Voice-Zero clips then curated down to 22 (it kept names like bill_mosley, robert_middleton); the PR discusses no gender and recommends nothing specific — [ezlocalai PR 100](https://github.com/DevXT-LLC/ezlocalai/pull/100)
- HN Pocket TTS thread: Javert "skips over parts of sentences" (mgaudet, sbarre, _ache: "Javer seems to be the worst"); Marius "seems better"; a 9 s cloning clip "captured the speaker pretty well" (andhuman). No audiobook-voice ranking — [HN thread](https://news.ycombinator.com/item?id=46628329)
- Chatterbox Space discussion: a user reports Chatterbox drifting to a British accent and end-of-sentence hallucinations from some American samples (so test, do not assume) — [HF Chatterbox discussion 14](https://huggingface.co/spaces/ResembleAI/Chatterbox/discussions/14) (seen only via search snippet)
- Pocket TTS "javert" and "marius" are donation clips with no metadata; one guide calls Javert deep and Marius youthful, labels not verified identities — [offlinetts guide](https://offlinetts.com/blog/pocket-tts-browser-voice-cloning-guide/) (search snippet only)
- A tool-authored audiobook HF Space organises voices as folders like `narrator_male_deep/reference.wav`; no specific clip recommended — [ebook2audiobook space](https://huggingface.co/spaces/jujutechnology/https-huggingface-co-spaces-jujutechnology-ebook2audiobook/blob/main/AUDIOBOOK_FEATURES.md) (snippet only)

### Inferences
- Because there is no community ranking, ranking below is mine, based on Kyutai selection, verified metadata, accent neutrality and clip length.
- Kyutai's choice of bill_boerst, michael and george is the strongest "tool author" signal available.

### Gaps
- No Reddit or YouTube threads with a male-voice ranking found (searches returned none; the T3 browser was not used, so Reddit remains unchecked directly).
- abogen and other audiobook tools' default male voices were not found to use donor clips (they use Kokoro built-ins, which are not cloning donors).
- Gender and accent of voice-donations clips (Butter, Selfie) are unknown, so they are excluded.

## Candidate details (licence, gender, accent, length, URL)

### Takeaway
Seven viable candidates with a clear licence trail. Gender is verified from VCTK speaker-info only for the VCTK voices; LibriVox reader pages do not state gender, so Voice-Zero genders are inferred from first names and listener reviews and should be confirmed by ear.

### Cited Findings
VCTK speaker-info (age, gender, accent, region; via [VCTK duration gist containing speaker-info columns](https://gist.github.com/proger/566d0303f41967235dfa0cee03ce0eb5), cross-checked for p334/p345 by a search result citing the ESPnet VITS table). American males in VCTK: p311 (21, Iowa), p315 (18, New England), p334 (18, Chicago), p345 (22, Florida), p360 (19, New Jersey). Note p254 "charles" (English, Surrey) and p259 "paul" (English, Nottingham) are male but NOT American.

VCTK clips (CC BY 4.0, attribution required; one sentence, WAV mono 48 kHz, length computed from file size via HF API and WAV header; enhanced version is 32 kHz):
- p360 "michael" (M, 19, New Jersey, in Pocket catalog): original 11.7 s — HF + `vctk/p360_023.wav`; enhanced 11.7 s — HF + `vctk/p360_023_enhanced.wav`
- p345 (M, 22, Florida): 11.6 s — HF + `vctk/p345_023.wav`; enhanced `vctk/p345_023_enhanced.wav`
- p334 (M, 18, Chicago): 9.6 s — HF + `vctk/p334_023.wav`; enhanced `vctk/p334_023_enhanced.wav`
- p311 (M, 21, Iowa): 10.8 s — HF + `vctk/p311_023.wav`; enhanced `vctk/p311_023_enhanced.wav`
- p315 "george" (M, 18, New England, in Pocket catalog; only 9.4 min of total VCTK audio and its text is missing): 10.0 s — HF + `vctk/p315_023.wav`; enhanced `vctk/p315_023_enhanced.wav`

Voice-Zero clips (CC0, FLAC, README states about 7-12 s; sizes 0.2 to 0.4 MB; all URLs return HTTP 200):
- bill_boerst: accent "America" (unspecified guess), source Short Story Collection Vol. 042 Track 9, LibriVox reader 4788. Also on HF as `voice-zero/bill_boerst.wav` (44.1 kHz, 10.8 s). URLs: VZ + `bill_boerst.flac`; HF + `voice-zero/bill_boerst.wav`. Male inferred: he read most of LibriVox's 20 h *The Deerslayer* and *The Pioneers*, reviewers praise his Cooper reading — [LibriVox Deerslayer](https://librivox.org/the-deerslayer-by-james-fenimore-cooper/), [reader page](https://librivox.org/reader/4788) (page lists no gender).
- ben_gr (American, Western; CDA Vol 1 Track 34, 50 s source) — VZ + `ben_gr.flac` — [CDA Vol 1](https://librivox.org/celebration-of-dialects-and-accents-vol-1/)
- donald_malone (American, Midwestern; CDA Vol 2 Track 5, listed "Malone (1945-2023)") — VZ + `donald_malone.flac` — [CDA Vol 2](https://librivox.org/celebration-of-dialects-and-accents-vol-2-by-aesop/)
- ryan_bradburn (Midwest/Kansas; CDA Vol 2 Track 16) — VZ + `ryan_bradburn.flac`
- greg_giordano (SE Pennsylvania; CDA Vol 2 Track 7) — VZ + `greg_giordano.flac`
- sean_daeley (Pacific Northwest; CDA Vol 2 Track 17, LibriVox name sdaeley17) — VZ + `sean_daeley.flac`
- bill_mosley (Metropolitan Texas; CDA Vol 2 Track 1) — VZ + `bill_mosley.flac` (regional accent, less neutral)
- alan_davis_drake (New York City, 1945-2010; two clips, the other is `alan_davis_drave2.flac` from *Abraham Lincoln Walks at Midnight*) — regional accent
- CDA pages say LibriVox recordings are public domain in the USA; they give no reader gender.

### Inferences
- Genders for Voice-Zero names (Ben, Donald, Ryan, Greg, Sean, Bill) are inferred from first names only; sean/ben could theoretically be ambiguous. Confirm by listening.
- Clip length: VCTK p-clips are about 10-12 s of read newspaper text; Voice-Zero clips target the same range, both ideal for Pocket TTS and fine for Chatterbox (which likes about 10 s).
- VCTK speakers are 18-22, so they sound young; Voice-Zero LibriVox readers are real narrators and tend to sound more mature, better for audiobooks. Clips are one-sentence, so prosody variety is limited.
- Attribution: CC BY clips need credit (VCTK, University of Edinburgh); CC0 needs none.

### Gaps
- Exact FLAC durations not measured (no downloads allowed); relied on the README's 7-12 s statement.
- Reader gender for Voice-Zero clips unverified by an authoritative source.
- voice-donations (Butter, Selfie and others) have no gender or accent metadata.

## Top 5 for a calm audiobook narrator

### Takeaway
1. bill_boerst (CC0), 2. VCTK p360 "michael" (CC BY), 3. VCTK p345 (CC BY), 4. VCTK p334 (CC BY), 5. Voice-Zero donald_malone (CC0, Midwestern). Alternates: ryan_bradburn, ben_gr, VCTK p311.

### Cited Findings
- Reasoning per pick, all based on the findings above:
  1. bill_boerst: Kyutai-picked for the Pocket catalog, a real long-form audiobook reader (Deerslayer), CC0, no attribution needed. Caveat: accent only guessed "America", gender inferred.
  2. p360 michael: Kyutai catalog voice, speaker-info verified male American (NJ, near-General American), CC BY 4.0; enhanced version available.
  3. p345: verified male American (Florida), longest clip of the set, 11.6 s; CC BY 4.0.
  4. p334: verified male American (Chicago, close to General American); shortest clip (9.6 s); CC BY 4.0.
  5. donald_malone: Midwestern from a curated dialect volume where accents are described as accurate; CC0; gender by name only.
  Alternates: ryan_bradburn (Kansas/Midwest, CDA), ben_gr (Western, CDA), p311 (Iowa, verified male).

### Inferences
- For a clean A/B test pick bill_boerst + p360 + p345 + one Midwestern CDA voice (donald_malone or ryan_bradburn), covering CC0 and CC BY.
- Excluded: expresso, ears (jean) as CC BY-NC; voice-donations (no metadata); p254/p259 (English not American); Canadian-risk clips.
- The ranking is my judgement, not a community consensus. Listening is still required.

### Gaps
- Calmness and narration suitability were not assessed by ear; no audio was downloaded.
