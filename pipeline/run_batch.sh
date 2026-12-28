#!/usr/bin/env bash
# Narrate every book in $1 (lines of "voice<TAB>path", from build_list.py), working in $2.
# Per book the GPU narrates then checks (sharing the GPU slowed both); packaging and delivery run on the CPU in the background.
# A book is copied to "Audiobooks (generated)/<same folders>/<name>.m4b" in the library (see paths.py) only when the word check passes; otherwise it is held in $2 for review.
set -u
H=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
source "$H/config.sh"
LIST=$1; WORK=$2
export VERIFY_BACKEND=${VERIFY_BACKEND:-vulkan}
# Lets PyTorch hand back freed GPU memory in pieces instead of holding fragmented blocks the other worker needs.
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=$GPU_PY
FILTER='Warning|warn|WeightNorm|super\(\).__init__|^\s*$'
MAX_WER=0.05  # whole-book WER above this is reviewed by hand; short books (<2000 words) use a higher cutoff
SHORT_MAX_WER=0.20
SHORT_WORDS=2000

mkdir -p "$WORK"
# Two runners on one work folder overwrite each other's files, so a second one refuses to start.
exec 9>"$WORK/.batch.lock"
flock -n 9 || { echo "!!! another batch is already running in $WORK"; exit 1; }

# NO_FAH=1: run_round.sh owns the pause, so one worker finishing early doesn't resume folding under the other.
if [ -z "${NO_FAH:-}" ]; then
  python3 -I "$H/scripts/fah.py" pause
  # Folding@home must come back even if the batch crashes or is killed.
  trap 'wait; python3 -I "$H/scripts/fah.py" resume' EXIT
else
  trap 'wait' EXIT
fi

deliver() {  # book dir dest: package, then copy and free the chapter audio if the check passed
  local book=$1 dir=$2 dest=$3
  "$PY" -I "$H/pipeline/narrate.py" "$book" "$WORK" --stage package < /dev/null 2>&1 | grep -v -E "$FILTER"
  [ -f "$dir/book.m4b" ] || { echo "!!! $(date +%T) FAILED packaging $(basename "$dir")"; return; }
  read wer words held < <(python3 -I -c 'import json,sys; v=json.load(open(sys.argv[1])); print(v["wer"], sum(c["words"] for c in v["chapters"]), len(v["held"]))' "$dir/verify.json")
  cutoff=$MAX_WER; [ "$words" -lt "$SHORT_WORDS" ] && cutoff=$SHORT_MAX_WER
  if [ "$held" -eq 0 ] && python3 -I -c 'import sys; sys.exit(float(sys.argv[1]) > float(sys.argv[2]))' "$wer" "$cutoff"; then
    cp "$dir/book.m4b" "$dest.tmp" && cmp -s "$dir/book.m4b" "$dest.tmp" && mv "$dest.tmp" "$dest" \
      && rm -f "$dir"/ch[0-9][0-9][0-9].wav || { echo "!!! $(date +%T) COPY FAILED $dest"; rm -f "$dest.tmp"; return; }
    echo "=== $(date +%T) DELIVERED (WER $wer, $words words) $dest"
  else
    echo "!!! $(date +%T) HELD (WER $wer, limit $cutoff, chapters missing text: $held, $words words) $dir"
  fi
}

pack_pid=""
while IFS=$'\t' read -r voice book; do
  [ -z "$book" ] && continue
  name=$(python3 -I -c 'import re,os,sys; print(re.sub(r"[^\w\-. ]+", "_", os.path.splitext(os.path.basename(sys.argv[1]))[0]).strip()[:120])' "$book")
  dir="$WORK/$name"
  dest=$(python3 -I "$H/pipeline/paths.py" "$book"); mkdir -p "$(dirname "$dest")"
  if [ -f "$dest" ]; then echo "=== $(date +%T) SKIP (already delivered) $name"; continue; fi
  echo "=== $(date +%T) START [$voice] $name"
  # Two workers share 6 GB of GPU memory, so a step can die out of memory; a retry resumes from the finished chapters.
  for try in 1 2 3; do
    "$PY" -I "$H/pipeline/narrate.py" "$book" "$WORK" --voice "$voice" --stage gen < /dev/null 2>&1 | grep -v -E "$FILTER"
    [ -f "$dir/run.json" ] && break
    echo "--- $(date +%T) narration attempt $try crashed, retrying $name"; sleep 30
  done
  if [ ! -f "$dir/run.json" ]; then echo "!!! $(date +%T) FAILED narration $name"; continue; fi
  rm -f "$dir/verify.json"
  for try in 1 2 3; do
    "$CHECK_PY" -I "$H/pipeline/verify.py" "$dir" < /dev/null 2>&1 | grep -E 'VERIFY|FLAG|Traceback|Error'
    [ -f "$dir/verify.json" ] && break
    echo "--- $(date +%T) check attempt $try crashed, retrying $name"; sleep 30
  done
  if [ ! -f "$dir/verify.json" ]; then echo "!!! $(date +%T) FAILED check $name"; continue; fi
  [ -n "$pack_pid" ] && wait "$pack_pid"
  deliver "$book" "$dir" "$dest" &
  pack_pid=$!
done < "$LIST"
wait
echo "=== $(date +%T) BATCH DONE"
