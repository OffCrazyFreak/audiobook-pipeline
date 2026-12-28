# Free GPU compute and free hosted TTS for ebook to audiobook (as of 2026-10-20)

Access date for every "read live" item below: 2026-10-20 unless a different date is stated. Items marked "third party" were not read on the vendor's own page and should be treated as estimates.

## 1. Free GPU notebooks and platforms: exact limits and long-job rules

### Takeaway
Only two free options give enough GPU time to finish heavier voice-cloning books at zero cost: Kaggle (about 30 GPU hours per week, 12 hour sessions, 20 GB saved output) and Colab free (T4 usually, but limits are explicitly unpublished and fluctuate). Lightning AI and Modal give one-time or monthly pools that cover a handful of books; HF ZeroGPU (5 minutes a day) and the other cloud free tiers (Oracle, GCP trial, AWS Studio Lab) do not help.

### Cited Findings
**Google Colab (free)**
- Free notebooks "can run for at most 12 hours, depending on availability and your usage patterns"; "Runtimes will time out if you are idle." | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html) (read live 2026-10-20)
- Limits are dynamic and unpublished: "overall usage limits as well as idle timeout periods, maximum VM lifetime, GPU types available, and other factors vary over time. Colab does not publish these limits." | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- GPU model is not guaranteed: "The types of GPUs and TPUs that are available in Colab vary over time." The FAQ names no free GPU model; the commonly reported free GPU is a T4 | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html); T4 claim from third-party guides in [WebSearch result set incl. aicreditmart](https://aicreditmart.com/ai-credits-providers/google-colab-free-tier-t4-gpu-access-guide-2026/)
- The FAQ says Colab "prioritizes interactive compute" and the same page says background execution is a paid-plan feature ("on higher plans, additional capabilities such as background execution") | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html). So a free session needs the browser tab open.
- Roughly 90 minute idle disconnect and 15 to 30 GPU hours per week are third-party estimates only, not Google figures | Source: [aicreditmart Colab guide (third party)](https://aicreditmart.com/ai-credits-providers/google-colab-free-tier-t4-gpu-access-guide-2026/)
- Google Drive can be mounted to persist files; the FAQ notes Drive mounting does not work with local runtimes or GCP Marketplace VMs | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)

**Kaggle Notebooks (free)**
- "Kaggle provides free access to NVIDIA TESLA P100 GPUs." "You can use up to a quota limit per week of GPU. The quota resets weekly and is 30 hours or sometimes higher depending on demand and resources." | Source: [Kaggle: Efficient GPU Usage Tips](https://www.kaggle.com/docs/efficient-gpu-usage) (read live in browser)
- "12 hours execution time for CPU and GPU notebook sessions and 9 hours for TPU notebook sessions"; "20 Gigabytes of auto-saved disk space (/kaggle/working)"; the environment spec lists both "1 Nvidia Tesla P100 GPU" and "2 Nvidia Tesla T4 GPUs" (T4 x2) options | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks)
- Interactive editing: "you are provided with 20 minutes of idle time for your interactive session"; for longer runs use "Save & Run All", which "creates a new session with a completely clean state and runs your notebook from top to bottom" and must finish within 12 hours | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks). (The efficiency page separately says interactive sessions have a "60 minute idle timeout limit", so the two official pages disagree on idle timeout, 20 vs 60 minutes | Source: [Kaggle: Efficient GPU Usage Tips](https://www.kaggle.com/docs/efficient-gpu-usage))
- Internet: "make sure 'Internet' is enabled in the Settings pane (it will be by default if it's a new notebook)" | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks). Free GPU "availability is limited: in busy times, you might be placed in a queue"; same page.
- Phone verification is required to see accelerators and the internet toggle, per Kaggle forum threads (not an official docs page): [Kaggle forum: GPU switch](https://www.kaggle.com/general/97939), [Kaggle forum: no option for Internet](https://www.kaggle.com/product-feedback/255038). Some numbers/VoIP are rejected per [Kaggle forum](https://www.kaggle.com/product-feedback/135367).
- Weekly reset day/time (one source says Saturday midnight CET) is single-source and unverified | Source: [aicreditmart Kaggle guide](https://aicreditmart.com/ai-credits-providers/kaggle-free-gpu-tpu-30-hours-week-access-guide-2026/)

**Lightning AI Studios (free)**
- Live pricing page: "Get up to 80 free GPU hours to start. Then pay-as-you-go." "Free GPU hrs with up to 30 free credits to start": T4 75 h, L4 31 h, L40S 5 h, RTX Pro 6000 3 h, A100 40GB 10 h. FAQ: "You get 5 free Lightning credits upon registration. Add a card for 25 more. If you don't use them, they expire in 12 months." and "Up to 30 free credits gets you ~80 GPU hours on interruptible machines." | Source: [Lightning pricing](https://lightning.ai/pricing) (read live in browser)
- Free Studio limits: "1 free active Studio (4 hour restarts)", "Free Studios run 24/7 but require restart every 4 hours", max 1 GPU per Studio, up to 2 concurrent GPUs, T4/L4/L40S session limit "Unlimited", A100/H100/H200 session limit 4 hours, 200 GB persistent storage limit, 10 GB free storage, "Unlimited background execution", terminal/SSH access | Source: [Lightning pricing](https://lightning.ai/pricing)
- "Why do you need my phone number? To prevent abuse of the platform." "No credit card" for the free Studio, but 25 of the 30 credits require adding a card | Source: [Lightning pricing](https://lightning.ai/pricing)
- Conflict: third-party sources claim a recurring "15 monthly credits"; the live pricing page I read describes a one-time starter pool (Pro lists "40 monthly", Free lists "Up to 30"). I could not confirm any monthly top-up for Free | Source: [Lightning pricing](https://lightning.ai/pricing) vs [aicreditmart summary](https://aicreditmart.com/ai-credits-providers/lightning-ai-free-plan-22-gpu-hours-month-guide-2026/)

**Modal (Starter, free)**
- "$30 / month free credits", 3 seats, 10 GPU concurrency; GPU prices per second: T4 $0.000164, L4 $0.000222, A10 $0.000306, L40S $0.000542, A100 40GB $0.000583 | Source: [Modal pricing](https://modal.com/pricing) (read live)
- Arithmetic from those prices (my calculation): $30 buys about 50 T4 hours, about 37 L4 hours, or about 27 A10 hours per month.

**Hugging Face ZeroGPU and Spaces**
- ZeroGPU daily quota: Unauthenticated 2 minutes, Free account 5 minutes, PRO 40 minutes; "Included daily quota resets exactly 24 hours after your first GPU usage"; hardware is half or full NVIDIA RTX Pro 6000 Blackwell (48 or 96 GB); default per-call duration 60 s; Gradio SDK only | Source: [HF ZeroGPU docs](https://huggingface.co/docs/hub/spaces-zerogpu)
- Hosting your own: free personal accounts "can host up to 2 ZeroGPU Spaces" (verified email, account older than 30 days) | Source: [HF ZeroGPU docs](https://huggingface.co/docs/hub/spaces-zerogpu)
- Important change: "Static Spaces are free for everyone. Gradio and Docker Spaces run on compute and require a paid plan to create: PRO for personal accounts, Team or Enterprise for organizations." CPU Basic is 2 vCPU, 16 GB RAM, 50 GB non-persistent disk; free-hardware Spaces sleep when unused | Source: [HF Spaces overview](https://huggingface.co/docs/hub/spaces-overview)
- The public ebook2audiobook Space runs on `cpu-basic` (Docker SDK), so it is CPU only | Source: [HF API for the Space](https://huggingface.co/api/spaces/drewThomasson/ebook2audiobook)

**Paperspace (DigitalOcean)**
- Free plan: "Free GPU (M4000)" and "Free CPU (C4)", 5 GB storage, free machines "can only be used for Notebooks in private workspaces" | Source: [DigitalOcean Paperspace pricing docs](https://docs.digitalocean.com/products/paperspace/pricing/). 6 hour cap and 1 hour inactivity stop are third-party | Source: [search summary citing Paperspace pages](https://www.thundercompute.com/blog/best-gpu-clouds-jupyter-notebook-development)

**Oracle, AWS, GCP, Azure free tiers**
- Oracle Always Free has no GPU; Ampere A1 allowance was reported cut to 2 OCPU / 12 GB in June 2026 (Oracle's docs page I could not fetch, 403) | Source: [InfoQ](https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/), [Linuxiac](https://linuxiac.com/oracle-quietly-cuts-free-tier-ampere-a1-resources-in-half/)
- GCP: Free Trial gives "a $300 Welcome credit to spend over 90 days", requires "a credit card or other payment method", and while on a non-billable trial you cannot "Add GPUs to your VM instances" or "Request a quota increase" | Source: [Google Cloud free features](https://docs.cloud.google.com/free/docs/free-cloud-features)
- AWS SageMaker Studio Lab: "no longer open to new customers" (effective 2026-07-30) | Source: [AWS docs](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-lab-availability-change.html)
- AWS SageMaker Studio new sign-in (announced 2026-10): users "receive free credits as part of the AWS Free Tier with no credit card required in most cases"; "Verified customers continue to receive default GPU access to G5, G6, G6e, and G4dn instances" | Source: [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2026/10/sagemaker-studio-new-sign-in-options/). The credit amount is not stated on that page. The classic SageMaker free tier lists "250 hours of ml.t3.medium" (CPU only) for the first 2 months | Source: [SageMaker pricing](https://aws.amazon.com/sagemaker/ai/pricing/)
- Azure free account needs "a phone number, a credit card or a debit card (non-prepaid), and a Microsoft account or a GitHub account" | Source: [Azure free services FAQ](https://azure.microsoft.com/en-us/free/ai-services/)

### Inferences
- Kaggle is the only platform with a stated, repeating weekly GPU pool large enough for cloning-capable models (T4 or P100, 12 hour sessions), and its Save & Run All mode lets a job run to completion without a browser tab.
- Colab free is usable for a few hours a day but cannot be planned around, since Google states it does not publish limits.
- Lightning's pool is one-time (about 75 T4 hours) unless a monthly refresh is later confirmed; Modal's $30 is the only clearly monthly dollar pool (about 50 T4 hours).
- A card is needed on Lightning (for 25 of 30 credits), GCP trial, Azure, and usually AWS; these conflict with a strict "no payment details" rule.
- Since the HF Space for ebook2audiobook is CPU only and new Gradio/Docker Spaces need a paid plan, HF is not a batch route.

### Gaps
- Exact Colab free GPU hours/week: not published; no official number exists.
- Whether Lightning Free refreshes credits monthly: live page says "to start"; third parties say monthly; unresolved.
- Official Kaggle statement on phone verification: only forum threads found; Kaggle Terms did not yield a compute-specific clause in my read.
- AWS SageMaker Studio credit dollar value: a search summary said $100, but the AWS page text I fetched does not contain a dollar figure; unverified.
- Modal signup requirements (card or not): not stated on the pricing page I read.
- Paperspace free-session length and card requirement: only third-party claims.

## 2. Free hosted TTS endpoints with no payment

### Takeaway
Only edge-tts needs no account, but it is unofficial, has no cloning, and was broken by Microsoft token changes as recently as 2026-10-10 (fixed in 7.3.0 and later). Official cloud TTS free tiers (Google 1M to 4M characters, Azure 0.5M) all require a billing account, and Gemini API TTS is free but numeric limits are not published on the pages I read; none of them clone a voice. Browser WebGPU demos (Kokoro, Chatterbox Turbo) are the only free, no-account route that includes cloning, and they run on the user's own GPU.

### Cited Findings
**edge-tts**
- Project is active: latest release 7.3.1 on 2026-10-13; repo not archived; license LGPLv3 (MIT for one file) | Source: [GitHub API](https://api.github.com/repos/rany2/edge-tts/releases/latest), [LICENSE](https://raw.githubusercontent.com/rany2/edge-tts/master/LICENSE)
- It "allows you to use Microsoft Edge's online text-to-speech service from within your Python code"; custom SSML removed "because Microsoft prevents the use of any SSML that could not be generated by Microsoft Edge itself" | Source: [edge-tts README](https://github.com/rany2/edge-tts)
- 2026-10-10 outage: 403 `WSServerHandshakeError` on edge-tts 7.2.8 (issue closed same day, 48 comments); commenters report voice list over HTTPS still works, some saw it only in Europe, one reported a VPN bypass | Source: [edge-tts issue 490](https://github.com/rany2/edge-tts/issues/490). A downstream project reports 7.2.7 failing and 7.3.0 fixing it | Source: [hermes-agent issue 137944](https://github.com/NousResearch/hermes-agent/issues/137944)
- Cloud IP ranges (Colab, HF) reported as more likely to be filtered than home PCs: single secondary source | Source: [search summary of edge-tts 403 reports](https://github.com/Keno42/language-learning-audio/issues/299)
- Author on Hacker News: "there have been occasions where the library was blocked and it took a few weeks to workaround said block" and "it's a very bad idea to use this library for anything serious/mission critical." Commenter: "the Edge API is not licensed for _any_ use, commercial or otherwise (outside of Edge itself)." | Source: [HN Edge TTS thread](https://news.ycombinator.com/item?id=42800321)
- Microsoft moderator (2024-10-07) on edge-tts commercial use: commercial use "without a valid Azure subscription could be a violation of our terms of service"; recommends Azure AI Speech. This is a community moderator, not a legal opinion, and does not speak to personal use | Source: [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2088770/are-opensource-edge-tts-free-for-commercial-use)

**Google Cloud Text-to-Speech** (read live in browser)
- "You must enable billing to use Text-to-Speech, and will be automatically charged if your usage exceeds the number of free characters allowed per month."
- Free monthly characters: Standard 0 to 4 million; WaveNet 0 to 4 million; Neural2 0 to 1 million; Polyglot (Preview) 0 to 1 million; Studio 0 to 1 million; Chirp 3: HD 0 to 1 million. "Instant custom voice": free limit "Not available" (US$60 per 1M characters). Gemini-TTS models listed on this page: free usage "Not available". | Source: [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)

**Azure Speech**
- Free (F0) tier: "0.5 million characters free per month" for Neural voices; HD and custom neural not listed in the free tier | Source: [Azure Speech pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/). Needs an Azure subscription and Speech resource | Source: [Microsoft Learn TTS overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech)

**Gemini API TTS**
- Pricing page (last updated 2026-10-19 UTC): Gemini 2.5 Flash Preview TTS, 3.1 Flash TTS Preview and 3.8 Flash TTS: Standard tier input and output "Free of charge"; 2.5 Pro Preview TTS: "Not available"; Batch/Flex free tier "Not available" | Source: [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- Rate limits page (last updated 2026-10-15 UTC): no RPM/TPM/RPD figures for TTS models; "View your active rate limits in AI Studio"; RPD "reset at midnight Pacific time"; preview models are "more restricted" | Source: [Gemini API rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)
- A community-copied table says 3 RPM / 15 RPD for 2.5 Flash Preview TTS; unofficial and possibly outdated | Source: [search summary](https://glama.ai/mcp/servers/@PSYGER02/mcpserver/blob/5d77f6d5c7534750b9ff561f4272e2e2c111822d/MD%20files/API%20MODEL%20RATE%20LIMIT.md)

**In-browser demos on the user's own machine**
- Kokoro WebGPU: Xenova post says Kokoro v1.0 "can now run 100% locally in your browser" with WebGPU; Space `webml-community/kokoro-webgpu` is a static Space, RUNNING | Source: [Xenova post](https://huggingface.co/posts/Xenova/620657830533509), [Space API](https://huggingface.co/api/spaces/webml-community/kokoro-webgpu). `kokoro-js` supports `device: wasm | webgpu` and streaming for long text (v1.2.0) | Source: [kokoro-js search summary](https://huggingface.co/posts/Xenova/503648859052804)
- Chatterbox in browser: Space `huggingworld/chatterbox-tts-webgpu` (static, RUNNING, last modified 2026-03-03) | Source: [Space API](https://huggingface.co/api/spaces/huggingworld/chatterbox-tts-webgpu); VoxShot library: Chatterbox ONNX on WebGPU with WASM fallback, English only, Chrome/Edge/Brave, "On CPU it runs about 5.8x slower than real time" | Source: [m96-chan/voxshot](https://github.com/m96-chan/voxshot); pocketweb.tools runs Chatterbox Turbo in browser, about 750 MB first download, needs a 6 to 10 second voice sample | Source: [pocketweb.tools](https://pocketweb.tools/voice-cloning)
- Cabeda/audiobook-generator parses EPUB/PDF/TXT and runs Kokoro (WASM or WebGPU), Piper, or Web Speech with no server | Source: [Cabeda/audiobook-generator](https://github.com/Cabeda/audiobook-generator) (repo returned HTTP 200)

### Inferences
- With a GTX 1060 (Pascal, no WebGPU compute advantage guaranteed), the in-browser cloning demos are likely too slow for whole books; the browser route is mostly useful for Kokoro (no cloning).
- For zero cost and no card, edge-tts is the only hosted option, but it should be treated as best-effort (breaks for days to weeks) and cannot clone a voice.
- Google's 4M free characters (Standard/WaveNet) would cover roughly 7 novels per month (assuming about 550k characters per book, my estimate), but those voices are not cloned and billing must be enabled.

### Gaps
- Gemini API TTS free-tier numeric RPM/RPD: AI Studio view requires login; only an unofficial 15 RPD figure found.
- edge-tts ToS: no Microsoft document that explicitly allows or prohibits personal use of the Read Aloud endpoint was found.
- Whether Google/Azure free tiers can be activated without any card: Google page says billing must be enabled; Azure free account needs a card; no card-free route found.

## 3. How ebook2audiobook, abogen and similar projects document Colab/Kaggle

### Takeaway
ebook2audiobook (v26.10.1, 2026-10-05, Apache-2.0) ships a Colab notebook and a Kaggle notebook link, plus an HF Space; the Colab notebook is current but has no Drive checkpointing, and the Kaggle link points to an archived fork. Abogen documents no Colab/Kaggle route and has no voice cloning. Audiblez (Kokoro) links a Colab demo. Qwen3-TTS has community Colab notebooks that clone voices on a free T4.

### Cited Findings
- ebook2audiobook README lists "Free Google Colab" (`DrewThomasson/ebook2audiobook/.../Notebooks/colab_ebook2audiobook.ipynb`), "Kaggle" (`Rihcus/ebook2audiobookXTTS/.../kaggle-ebook2audiobook.ipynb`), and a Hugging Face Space; all of these URLs returned HTTP 200 in my check | Source: [ebook2audiobook README](https://github.com/DrewThomasson/ebook2audiobook), [Colab notebook](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb)
- Release: v26.10.1 published 2026-10-05; repo pushed 2026-10-06; 20,381 stars; Apache-2.0 | Source: [GitHub API](https://api.github.com/repos/DrewThomasson/ebook2audiobook)
- Engines listed: XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS (Colab notebook also lists Piper); "Optional voice cloning using your own voice file"; for XTTSv2 custom models a reference clip is mandatory; "1GB VRAM min, 4GB recommended"; CLI `--session SESSION` to "resume the conversion in case of interruption, crash, or reuse of custom models and custom cloning voices" | Source: [ebook2audiobook README](https://github.com/DrewThomasson/ebook2audiobook)
- The Colab notebook text: "Choose the accelerator in Runtime > Change runtime type", "First-time setup usually takes 20 to 60 minutes", launches `ebook2audiobook.command --share` to get a `gradio.live` URL, and tells the user "Keep this cell running while you use ebook2audiobook." I read the notebook source: it does not mount Google Drive | Source: [colab_ebook2audiobook.ipynb (raw)](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/main/Notebooks/colab_ebook2audiobook.ipynb)
- Kaggle notebook is in `Rihcus/ebook2audiobookXTTS`, which is archived, last pushed 2025-03-21, and is a fork | Source: [GitHub API](https://api.github.com/repos/Rihcus/ebook2audiobookXTTS). Its source still installs Python 3.11 via deadsnakes and references old engines (XTTS, Fairseq, Bark, Vits, Yourtts) | Source: [kaggle-ebook2audiobook.ipynb (raw)](https://raw.githubusercontent.com/Rihcus/ebook2audiobookXTTS/main/Notebooks/kaggle-ebook2audiobook.ipynb)
- Abogen (MIT, latest tag v1.3.1 from 2026-02-06, pushed 2026-10-17): uses Kokoro-82M; no Colab/Kaggle notebook mentioned; "Create custom voices by mixing different voice models" (voice mixer, not cloning); Docker compose targets GPU by default; Windows "only supports NVIDIA GPUs with CUDA" | Source: [abogen README](https://github.com/denizsafak/abogen), [GitHub API](https://api.github.com/repos/denizsafak/abogen)
- Audiblez (Kokoro, MIT, pushed 2026-02-27): README links an "Audiblez running on a Google Colab Notebook with Cuda" (link returned 200) and claims "On a Google Colab's T4 GPU via Cuda, it takes about 5 minutes to convert 'Animal's Farm' by Orwell (which is about 160,000 characters)... about 600 characters per second" | Source: [audiblez README](https://raw.githubusercontent.com/santinic/audiblez/main/README.md)
- Kaggle public notebook "Kokoro TTS Audiobook GIT" (kisarak) exists (HTTP 200), reported as T4 x2, Apache-2.0, takes a JSON input rather than an EPUB | Source: [Kaggle notebook](https://www.kaggle.com/code/kisarak/kokoro-tts-audiobook-git) (page loaded; metadata details from search summary)
- Qwen3-TTS voice cloning on free Colab: Reddit post shares a notebook that "runs on the free Colab tier"; a commenter set it up "in minutes" with the 1.7B model | Source: [r/sdforall post](https://www.reddit.com/r/sdforall/comments/1skeqk5/free_ai_voice_cloning_with_qwen3_tts_google_colab/). A community EPUB/PDF converter with cloning exists for Qwen3-TTS: "Processing speed: ~4-5 minutes per chunk (1.7B model) it is a little slow" (author, local) | Source: [r/LocalLLaMA post](https://www.reddit.com/r/LocalLLaMA/comments/1qlr3wj/i_built_an_opensource_audiobook_converter_using/)
- epub2tts-kokoro "resumes if interrupted" and writes M4B (search summary) | Source: [aedocw/epub2tts-kokoro](https://github.com/aedocw/epub2tts-kokoro)

### Inferences
- The ebook2audiobook Colab notebook is the best-maintained ready route, but because it keeps the app inside the Colab runtime and exposes it via a Gradio share link, a disconnect loses the VM disk unless the user copies the `--session` folder to Drive.
- The Kaggle notebook link is the weak spot: archived fork with old dependencies, so the user should expect to adapt it (or run the current upstream CLI inside a Kaggle notebook).
- For Kaggle's non-interactive "Save & Run All" mode, a headless CLI call (ebook2audiobook `--headless`) is more suitable than the Gradio UI; I did not test this.

### Gaps
- I did not run any notebook, so install success on today's Colab/Kaggle images is unverified.
- ebook2audiobook's own docs on session resume across a destroyed VM were not found beyond the `--session` flag text.
- The ebook2audiobook README mentions many cloning-capable engines in its Roadmap (Chatterbox, F5-TTS, Qwen3-TTS, etc.); which are actually shipped in v26.10.1 was not verified.

## 4. Practical workflow: upload, run, checkpoint, download, resume

### Takeaway
Plan for the VM to disappear: keep source text, per-chapter WAV/MP3 chunks and the session folder on durable storage (Kaggle `/kaggle/working` up to 20 GB, Colab Drive mount, or Lightning persistent storage up to 200 GB), process chapter by chapter with a skip-if-exists loop, and assemble the M4B at the end. The official notebooks I read do not do this for you.

### Cited Findings
- Kaggle saves up to 20 GB of output from `/kaggle/working` automatically and lets later notebooks reuse it as an input dataset | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks)
- Kaggle advises: "Avoid using batch sessions (the commit button) to save or checkpoint your progress" for efficiency, "Stop interactive sessions prior to closing the window" (otherwise they idle for up to 60 minutes, consuming quota), and consider the Kaggle API to push notebook versions without opening an interactive session | Source: [Kaggle: Efficient GPU Usage Tips](https://www.kaggle.com/docs/efficient-gpu-usage)
- Save & Run All must complete within 12 hours or the version fails | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks)
- Colab: "Virtual machines are deleted when idle for a while, and have a maximum lifetime enforced by the Colab service." Recovery by Drive; "Selecting Runtime > Disconnect and delete runtime" resets VMs but Colab limits how often | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- Third-party anecdote: one user lost a 3 hour run when the session disconnected before saving; advice is to mount Drive and checkpoint there | Source: [search summary](https://unanswered.io/guide/google-colab-free-gpu-t4-access)
- Lightning: Studios persist files (200 GB limit), allow SSH and "Unlimited background execution", but free Studios "require restart every 4 hours" | Source: [Lightning pricing](https://lightning.ai/pricing)
- ebook2audiobook CLI `--session` resumes after interruption, and "If the script is stopped and run again, you need to refresh your gradio GUI interface" | Source: [ebook2audiobook README](https://github.com/DrewThomasson/ebook2audiobook)
- Reddit user on a Qwen3 converter: "Intelligent caching to avoid re-processing" is a listed feature of that tool, and users reported MP3 output that would not play until switching to WAV | Source: [r/LocalLLaMA post](https://www.reddit.com/r/LocalLLaMA/comments/1qlr3wj/i_built_an_opensource_audiobook_converter_using/)

### Inferences (suggested procedure, untested)
1. Clean the book to text locally (chapters as separate files); upload as a Kaggle Dataset or to Drive. Convert on the GTX 1060 only for cheap steps.
2. In the notebook, loop over chapters; for each, write `chapNN.wav` (or flac) to `/kaggle/working/out` or Drive and skip chapters whose file already exists, so a restart resumes automatically.
3. Keep clone reference audio (6 to 30 seconds, clean) in the same input dataset so every session uses the same voice.
4. On Kaggle use Save & Run All for unattended runs; the output appears as a downloadable version. On Colab keep the tab open and copy outputs to Drive after every chapter.
5. Join chapters with ffmpeg into M4B with chapter markers locally on the GTX 1060 (cheap), not on the GPU quota.
6. Pitfalls: Kaggle quota is spent while an idle interactive session is open; Colab VM disk is wiped on disconnect; Gradio share links expire when the cell stops; Drive writes can fail with a mount timeout (FAQ mentions `drive.mount()` timed out).

### Gaps
- No source documents a tested, end to end Kaggle Save & Run All workflow for ebook2audiobook; the steps above are my design.
- Exact Drive storage quotas (15 GB default) were not read from a Google page this session.

## 5. Are free tiers allowed for batch TTS? Quoted terms

### Takeaway
Nothing I read forbids personal TTS generation on Colab, Kaggle or Lightning, but each has rules that a long batch job can brush against: Colab wants interactive use, Kaggle and Colab prohibit multi-account tricks, and both can end sessions at will. edge-tts is the real ToS risk because it is an unofficial client of a Microsoft endpoint.

### Cited Findings
- Colab: "Colab prioritizes interactive compute." "The following are disallowed from all managed Colab runtimes: file hosting, media serving, or other web service offerings not related to interactive compute with Colab; downloading torrents...; connecting to remote proxies; mining cryptocurrency; running denial-of-service attacks; password cracking; using multiple accounts to work around access or resource usage restrictions; creating deepfakes; employing techniques such as containerization to circumvent anti-abuse policies." | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- Colab: "Colab resources are not guaranteed and not unlimited, and usage limits sometimes fluctuate." | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- Colab also states that SSH shells and remote desktops are disallowed on free runtimes; background execution is a paid feature | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- Kaggle: "Abuse or misuse of GPU resources may result in the suspension or termination of your Kaggle account." and "Kaggle reserves the right to modify the amount of extra GPU hours... at any time" (about the Colab Pro bonus) | Source: [Kaggle Notebooks docs](https://www.kaggle.com/docs/notebooks). Kaggle Terms list cryptomining as prohibited ("Engages in cryptomining or otherwise encourages, requests or allows any form of cryptomining") | Source: [Kaggle Terms](https://www.kaggle.com/terms). I did not find a clause naming TTS or media generation.
- Lightning: phone verification is "To prevent abuse of the platform." | Source: [Lightning pricing](https://lightning.ai/pricing). I did not read Lightning's full Terms and Conditions page this session.
- Google Cloud Free Trial restrictions on GPUs and quota increases | Source: [Google Cloud free features](https://docs.cloud.google.com/free/docs/free-cloud-features)
- Colab voice cloning content: the Colab list bans "creating deepfakes". Cloning your own or consented voice for personal audiobooks is not obviously within that, but the term is undefined in the FAQ | Source: [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- edge-tts: see Microsoft moderator statement and HN comments in section 2. No official Microsoft document grants rights to the endpoint for third-party clients | Source: [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/2088770/are-opensource-edge-tts-free-for-commercial-use)

### Inferences
- A single-account, personal, consent-based cloning job on Kaggle is within what the pages I read describe; Colab is the more delicate fit because of the "interactive compute" emphasis and "deepfakes" wording.
- Gradio `--share` tunnels in the official Colab notebook may sit close to the "web service offerings" and "remote proxies" lines if left running as a public service; keep the URL private and stop the cell when done. This is my reading, not Google's statement.
- Do not use multiple Google/Kaggle accounts to stack quotas; Colab explicitly lists that as disallowed.

### Gaps
- I could not read Kaggle's Terms section on compute in full via the fetch tool (read only matched fragments in browser).
- Lightning and Modal full Terms of Service not read.
- Hugging Face Spaces acceptable-use for bulk API calls to community Spaces not read.

## 6. Estimated books per week for a cloning-capable model

### Takeaway
Using a 10 hour audiobook (about 90,000 words, about 550,000 characters; my assumption) and published T4 speeds, Kaggle's 30 GPU hours can finish roughly 1 to 3 books per week with Qwen3-TTS 1.7B voice cloning, or roughly 3 to 5 with ebook2audiobook's XTTS; Colab free is an unknown, perhaps 0.5 to 2 if the third-party 15 to 30 hour estimate holds. Lightning and Modal are pools, not weekly rates. All are optimistic upper bounds that ignore setup, retries, queues and quality reruns.

### Cited Findings (inputs)
- faster-qwen3-tts benchmark on Tesla T4 16GB, 1.7B model: baseline RTF 0.453, with CUDA graphs RTF 0.925; "RTF > 1.0 = faster than real-time"; 0.6B model on T4: 0.467 baseline, 1.068 with CUDA graphs. Repo MIT, pushed 2026-10-09 | Source: [faster-qwen3-tts README](https://raw.githubusercontent.com/andimarafioti/faster-qwen3-tts/main/README.md)
- ebook2audiobook XTTS maintainer benchmark (Oct 2024, about 5 hour audiobook): 4 GB NVIDIA GPU "around real time reading speed", about 5 to 6 hours; 12 GB GPU "a bit faster than real time", about 3 to 4 hours; CPU desktop 7 to 8 hours; CPU laptop about 5 days | Source: [ebook2audiobook Discussion 19](https://github.com/DrewThomasson/ebook2audiobook/discussions/19)
- Kokoro (no cloning) on Colab T4: about 600 characters per second | Source: [audiblez README](https://raw.githubusercontent.com/santinic/audiblez/main/README.md)
- Community Chatterbox figures: stock about RTF 1.67 (GPU unnamed) and a fast fork about 0.5 (compute time over audio time, opposite sense from the Qwen table) | Source: [TTS-Model-Comparison-Chart](https://github.com/mirfahimanwar/TTS-Model-Comparison-Chart/); no T4 measurement found.
- Free pools: Kaggle 30 h/week; Lightning about 75 T4 h one-time; Modal about 50 T4 h per month; HF ZeroGPU 5 min/day (sources in section 1).

### Inferences (my arithmetic; 10 hour book)

| Option | GPU time per 10 h book | Books per week/pool |
|---|---|---|
| Kaggle, Qwen3-TTS 1.7B clone, baseline | 10 / 0.453 = 22 h | 30 / 22 = about 1.4 per week |
| Kaggle, Qwen3-TTS 1.7B, CUDA graphs | 10 / 0.925 = 10.8 h | 30 / 10.8 = about 2.8 per week |
| Kaggle, XTTS via ebook2audiobook (6 to 10 h assumed on T4, from 4 GB and 12 GB data points) | about 6 to 10 h | about 3 to 5 per week |
| Colab free, same models | same per book | unknown; with third-party 15 to 30 h/week: about 0.7 to 2.8 (Qwen) |
| Lightning free pool, Qwen3 1.7B | 10.8 to 22 h | 75 T4 h gives about 3 to 7 books in total, one time |
| Modal $30/month on T4 | 10.8 to 22 h | 50 h gives about 2 to 4.7 books per month (about 0.5 to 1 per week) |
| HF ZeroGPU 5 min/day | n/a | 35 minutes of GPU per week; well under one book per week even at 5x real time (about 3 h of audio per week) |
| Kokoro (not cloning), any T4 | about 15 min per 550k characters | dozens per week, limited by workflow not quota |

- The Kaggle row assumes a single T4 matches the benchmark; Kaggle's default P100 was not benchmarked, and quota is consumed per session wall time including setup and model download.
- Real throughput will be lower: model download and install (the Colab notebook itself warns setup takes 20 to 60 minutes), retries on bad chunks, queues, and listening-test rerenders.
- Cloning models (Qwen3-TTS, XTTS) are far slower than Kokoro; if the user accepts non-cloned voices, Kokoro on any option finishes a book in minutes.

### Gaps
- No measured Chatterbox, F5-TTS or XTTS speed on a Colab/Kaggle T4 from a primary source; XTTS figure is from a 2024 maintainer note on unnamed 4 GB and 12 GB cards.
- No measured Kaggle P100 TTS speed.
- Real-world Colab weekly GPU availability for TTS batch jobs: only anecdotes found; no Reddit thread with first-hand numbers was retrievable (Reddit search JSON returned 403; I read only the two threads cited above).
- YouTube sources were not consulted.
