#!/usr/bin/env bash
# Run one round from plan_rounds.py: one run_batch.sh worker per roundNN_wK.tsv, sharing the GPU.
# Usage: run_round.sh N   (logs to $T/logs/roundNN_wK.log, writes $T/logs/roundNN.done when finished)
set -u
H=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
source "$H/config.sh"
T=$WORK
R=$(printf "%02d" "$1")
mkdir -p "$T/logs"
python3 -I "$H/scripts/fah.py" pause
trap 'python3 -I "$H/scripts/fah.py" resume; date +%T > "$T/logs/round$R.done"' EXIT
pids=()
for list in "$T"/rounds/round${R}_w*.tsv; do
  w=$(basename "$list" .tsv); w=${w##*_}
  NO_FAH=1 bash "$H/pipeline/run_batch.sh" "$list" "$T/work/$w" >> "$T/logs/round${R}_$w.log" 2>&1 &
  pids+=($!)
  sleep 60  # stagger so the workers don't load models and start checking at the same moment
done
wait "${pids[@]}"
