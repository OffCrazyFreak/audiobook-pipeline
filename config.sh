# Paths shared by the run scripts. Override any of them in config.local.sh (git-ignored) or the environment.
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
[ -f "$REPO/config.local.sh" ] && source "$REPO/config.local.sh"
: "${ENV_DIR:=$HOME/audiobook-envs}"           # holds gpu_env/, check_venv/ and transcribe_cpp/ (see README)
: "${WORK:=$HOME/tts_work}"                     # chapter audio, logs and round lists; needs roughly 5 GB per book in flight
: "${GPU_PY:=$ENV_DIR/gpu_env/bin/python}"      # narration: Kokoro on CUDA
: "${CHECK_PY:=$ENV_DIR/check_venv/bin/python}" # word check: Whisper through transcribe_cpp
: "${TRANSCRIBE_LIBRARY:=$ENV_DIR/transcribe_cpp/transcribe-native-linux-x86_64-cpu-vulkan/libtranscribe.so}"
: "${AUDIOBOOK_LIBRARY:=}"                      # your ebook folder; empty means see pipeline/paths.py
export TRANSCRIBE_LIBRARY AUDIOBOOK_LIBRARY
[ -z "${WHISPER_MODEL:-}" ] || export WHISPER_MODEL
