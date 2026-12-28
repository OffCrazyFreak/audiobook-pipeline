# Things learned

- Two Kokoro workers share the 6 GB card; a step that runs out of memory retries and resumes from the finished chapters.
- The NVIDIA driver does not boost for the Vulkan checker and can hold the card at one third speed. `pipeline/gpu_boost.py` keeps a tiny CUDA job running while `verify.py` checks, which holds full clocks; it needs only the driver.
- `scripts/fah.py` pauses and resumes Folding@home around runs. It is optional and harmless if Folding@home is not installed.
- Packaging: loudnorm to -18 LUFS, Opus (see [audio format](audio-format.md)), chapters from ffmetadata, cover as attached picture, brand `M4B `.
- Run multi-day jobs as user systemd units; a restart of the launching app kills plain background jobs.

## What is not in this repo, and why

| Item | Size | Where it comes from | Where it lives |
|---|---|---|---|
| Kokoro-82M voice model | 340 MB | Hugging Face `hexgrad/Kokoro-82M`; downloaded by itself on the first narration | `~/.cache/huggingface/hub` |
| Whisper Large v3 Turbo GGUF (`whisper-large-v3-turbo-Q8_0.gguf`) | 886 MB | Hugging Face `handy-computer/whisper-large-v3-turbo-gguf` | `~/.cache/huggingface/hub` |
| `gpu_env` (PyTorch CUDA 12.6, Kokoro, PyMuPDF) | about 7 GB | `envs/requirements-gpu.txt` | `$ENV_DIR/gpu_env` |
| `check_venv` (transcribe-cpp wrapper) | 184 MB | `envs/requirements-check.txt` | `$ENV_DIR/check_venv` |
| transcribe.cpp native library with Vulkan | 64 MB | GitHub release `handy-computer/transcribe.cpp` v0.4.0 | `$ENV_DIR/transcribe_cpp` |

Reasons: model files and environments are many times larger than GitHub's 100 MB file limit, they can be downloaded again from their owners, the requirement files pin the versions of the packages the code uses, and each model keeps its own licence (check it before sharing audio or files outside your own use).
