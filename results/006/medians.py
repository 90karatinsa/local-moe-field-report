# Recomputes the Note 006 numbers from turns.csv (Python 3, standard library only).
import csv
from statistics import median

rows = list(csv.DictReader(open('turns.csv', newline='')))
def runs(tag):
    return [r for r in rows if r['run'] == tag]

med = {}
for tag in ('w0', 'w1', 'w0b', 'w1b'):
    warm = [r for r in runs(tag) if int(r['turn']) >= 2]   # the 8 follow-ups
    med[tag] = median(float(r['decode_tok_s']) for r in warm)
    print(f"{tag:4} decode median {med[tag]:6.2f} tok/s | follow-up wall median "
          f"{median(float(r['total_s']) for r in warm):5.2f} s | whole conversation "
          f"{sum(float(r['total_s']) for r in runs(tag)):6.1f} s")
a = median([med['w0'], med['w0b']]); b = median([med['w1'], med['w1b']])
print(f"--pool-workers 9: {a:.2f} tok/s -> three settings: {b:.2f} tok/s ({b / a - 1:+.1%})")

for tag in ('L0', 'L1'):
    t = runs(tag)
    print(f"{tag}: prompt read {float(t[0]['prefill_ms']) / 1000:.1f} s, decode "
          f"{' / '.join(r['decode_tok_s'] for r in t)} tok/s, all requests "
          f"{sum(float(r['total_s']) for r in t):.1f} s")
