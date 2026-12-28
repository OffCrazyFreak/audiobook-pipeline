#!/usr/bin/env bash
# Narrate, check and package one book. Usage: ./audiobook.sh BOOK.epub|BOOK.pdf [VOICE]
set -eu
H=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
source "$H/config.sh"
[ $# -ge 1 ] && [ -f "$1" ] || { echo "usage: $0 BOOK.epub|BOOK.pdf [VOICE]" >&2; exit 2; }
book=$(realpath -s "$1")
voice=${2:-$(python3 -I "$H/pipeline/voices.py" "$book")}
list=$(mktemp)
trap 'rm -f "$list"' EXIT
printf '%s\t%s\n' "$voice" "$book" > "$list"
bash "$H/pipeline/run_batch.sh" "$list" "$WORK/single"
# A held or failed book is not delivered; the log above says why.
[ -f "$(python3 -I "$H/pipeline/paths.py" "$book")" ]
