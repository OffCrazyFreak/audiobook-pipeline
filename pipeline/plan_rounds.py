"""Cut the batch list into rounds of about HOURS of GPU time, each split into WORKERS balanced lists.

Usage: plan_rounds.py LIST.tsv OUT_DIR [HOURS] [WORKERS]
Writes OUT_DIR/roundNN_wK.tsv and OUT_DIR/plan.tsv (round, worker, words, voice, path).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import extract_epub, extract_pdf  # noqa: E402

# Measured on the Frankl test: 14 min narration + 12 min checking for 49k words.
SEC_PER_WORD = 1560 / 49014
# Workers share one GPU: 2 Kokoro processes ran only ~1.15x faster than 1 in the benchmark.
SPEEDUP = 1.15

src, out = sys.argv[1:3]
hours = float(sys.argv[3]) if len(sys.argv) > 3 else 6
workers = int(sys.argv[4]) if len(sys.argv) > 4 else 2
os.makedirs(out, exist_ok=True)

books = []
for line in open(src):
    voice, path = line.rstrip("\n").split("\t")
    _, sections = (extract_epub if path.lower().endswith(".epub") else extract_pdf)(path)
    books.append((sum(len(t.split()) for _, t in sections), voice, path))
    print(f"{books[-1][0]:>8} {os.path.basename(path)}", file=sys.stderr)

# Rounds are filled in library order; each round's books go to the least-loaded worker, biggest first.
speedup = SPEEDUP if workers > 1 else 1
budget = hours * 3600 / SEC_PER_WORD * speedup
rounds, cur = [], []
for b in books:
    if cur and sum(x[0] for x in cur) + b[0] > budget:
        rounds.append(cur)
        cur = []
    cur.append(b)
rounds.append(cur)

with open(f"{out}/plan.tsv", "w") as plan:
    for r, books_r in enumerate(rounds, 1):
        lists = [[] for _ in range(workers)]
        for b in sorted(books_r, reverse=True):
            min(lists, key=lambda lst: sum(x[0] for x in lst)).append(b)
        for w, lst in enumerate(lists, 1):
            with open(f"{out}/round{r:02d}_w{w}.tsv", "w") as f:
                for words, voice, path in lst:
                    f.write(f"{voice}\t{path}\n")
                    plan.write(f"{r}\t{w}\t{words}\t{voice}\t{path}\n")
        print(f"round {r:2d}: {len(books_r):3d} books, {sum(x[0] for x in books_r):>8} words, "
              f"~{sum(x[0] for x in books_r) * SEC_PER_WORD / speedup / 3600:.1f} h",
              file=sys.stderr)
