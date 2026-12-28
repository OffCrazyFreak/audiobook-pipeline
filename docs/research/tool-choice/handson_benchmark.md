# Hands-on TTS benchmark on GTX 1060 6 GB (Kokoro, Piper, voice cloning)

STATUS: NOT RUN. The disk-space precondition in the task ("check free disk first with df -h and stop if under 20 GB free") failed, so no engine was installed or tested. No measurements exist in this file. Nothing was created under handson/, nothing was downloaded, no processes were started.

## Did the machine pass the pre-flight check?

### Takeaway
No. Free disk on the filesystem holding the work directory is about 18.98 GB (17.7 GiB), below the 20 GB floor, so the run was stopped before any install.

### Cited Findings
- Command: `df -h <work-folder>`. Output: `/dev/sda5  108G  85G  18G  83% /` (size, used, avail, use%, mount). Measured on 2026-10-20.
- Command: `df -B1 --output=avail <same path>`. Output: `18976411648` bytes available (18.98 GB decimal, 17.7 GiB). Both units are under 20 GB.
- The work directory is on the root filesystem `/`, so there is no separate larger mount to use under the "work only under handson/" rule. Moving the work elsewhere would break the setup rules, so it was not tried.
- GPU check: `nvidia-smi --query-gpu=name,memory.total,memory.used,driver_version,compute_cap --format=csv` gave `NVIDIA GeForce GTX 1060 6GB, 6144 MiB, 587 MiB, 580.178.04, 6.1`. So compute capability is 6.1 (Pascal), driver 580.178.04, and 587 MiB VRAM is already used by something else (about 5.5 GiB free).
- Command `free -h` gave: 19 GiB total, 326 MiB free, 9.6 GiB available (9 GiB in buff/cache), swap 6.0 GiB with 1.3 GiB used. "Available" RAM matches the roughly 9 GB in the brief.
- Tooling found with `which uv python3 ffmpeg espeak-ng espeak`: only `/usr/bin/python3` (3.12.3) and `/usr/bin/ffmpeg` exist. `uv`, `espeak-ng` and `espeak` are NOT installed. Kokoro (via misaki) and some Piper builds need espeak-ng; without sudo that would need a pip wheel that bundles it (for example `espeakng-loader`) or a user-space build. This is a hypothesis about install friction, unverified, because nothing was installed.
- The directory `handson/` did not exist at the time of the check (`ls` returned "No such file or directory"), and was not created.

### Inferences
- Rough footprint of the plan (hypothesis, not measured): a CUDA PyTorch wheel set is commonly several GB per virtualenv, and three separate virtualenvs (Kokoro, Piper, a cloning engine) plus model weights could approach the 12 GB download cap. With 18.98 GB free on a disk already 83% full, the 20 GB floor in the brief looks designed to catch exactly this situation, which is why the stop rule was honoured rather than overridden.
- Real-time factor, peak RAM/VRAM, word error rate and the 80,000-word book estimate are all unavailable. No extrapolation is given because there is no measured RTF to extrapolate from.

### Gaps
- Kokoro CPU and GPU run: not attempted. Unknown whether torch's CUDA wheels still support compute capability 6.1 as of October 2026 (not verified; no torch install was made).
- Piper CPU run: not attempted.
- Voice-cloning engine (Chatterbox, then F5-TTS or another): not attempted. The sibling notes in this folder (`local_tts_models.md`, `ready_made_tools.md`, `cloud_and_commercial.md`) were not read for this file, since no test was run.
- faster-whisper word error rate check: not attempted. I also cannot listen to audio, so any future run would rely solely on the whisper transcript comparison.
- Test text (about 300 words, public domain) was not written to handson/scripts/, since that directory was not created.

## What is needed to proceed

### Takeaway
Free at least about 2 GB more on `/` (to pass the 20 GB floor) and preferably 8 to 10 GB more, or explicitly waive the floor with a lower download cap. Then the test can run as specified.

### Cited Findings
- Current free: 18,976,411,648 bytes (command above). Floor in the brief: 20 GB. Shortfall: about 1 GB against 20 GB decimal, about 1.5 GB against 20 GiB.
- Candidate options for the owner to choose between (none were taken by this run, since deleting anything outside handson/ is forbidden and relaxing the floor is not mine to decide): (a) free disk space yourself, (b) tell me to lower the floor and the download cap (for example Kokoro-onnx plus Piper only, which avoid the large PyTorch CUDA stack, about 1 to 2 GB total, unverified), (c) point me at another mount with more space.

### Inferences
- Option (b) is the cheapest way to get partial real numbers for Kokoro (ONNX, CPU) and Piper; the GPU and voice-cloning questions are the ones that need the large disk budget.

### Gaps
- No install commands, versions, timings or accuracy figures exist yet.
