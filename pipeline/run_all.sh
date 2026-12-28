#!/usr/bin/env bash
# Run rounds FIRST..LAST back to back; stop after any round where a book crashed or several were held.
# Start it outside the T3 app (systemd-run --user), which kills its own process tree when it restarts.
# Usage: run_all.sh FIRST LAST
set -u
H=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
source "$H/config.sh"
T=$WORK
MAX_HELD=2  # a few held books are expected (names the checker can't spell); more suggests a pattern worth a look
for r in $(seq "$1" "$2"); do
  R=$(printf "%02d" "$r")
  echo "=== $(date '+%F %T') ROUND $R start"
  rm -f "$T/logs/round$R.done"
  bash "$H/pipeline/run_round.sh" "$r"
  logs=("$T"/logs/round${R}_w*.log)  # one per worker
  held=$(cat "${logs[@]}" | grep -c '^!!!.*HELD')
  finished=$(grep -l 'BATCH DONE' "${logs[@]}" | wc -l)
  if [ "$finished" -lt "${#logs[@]}" ] || grep -qE '^!!!.*FAILED|^!!!.*COPY' "${logs[@]}" || [ "$held" -gt "$MAX_HELD" ]; then
    echo "!!! $(date '+%F %T') ROUND $R needs a look, stopping"; exit 1
  fi
  echo "=== $(date '+%F %T') ROUND $R ok ($held held)"
done
echo "=== $(date '+%F %T') ALL DONE"
