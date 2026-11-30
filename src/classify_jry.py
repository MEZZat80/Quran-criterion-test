"""Classification of every j-r-y candidate from src/negative_control_jry.py (single coder, rule registered
2026-11-30 before extraction). H = physical motion; M = abstract sense; X = excluded
(other root such as j-r-' / j-r-r / j-w-r / ajr / Najran, a girl, a name, a neighbour, commentary prose,
exact duplicate line in the same diwan, or ambiguous). Writes data/classifications/jry_negative_control.csv."""
import csv, subprocess, sys
from pathlib import Path
from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parent.parent
H = {0,1,2,8,13,17,23,24, 56,57,59,63,64,66,73,75,77,79,81,82,87,89,91,93,95,99,101,103,118,120,138,141,142,144,
     146,147,151,152,154,155,156,158,162,164,165,166,167,169,171,173,174,175,176,178}
M = {3,4,5,7,10,15,16,18,19,20,21,25,26,27,28,29,30,31,32,33,36,37,38,39,40,42,43,44,46,47,48,49,50,51,52,
     109,143,168,172}
AMBIG = {11,12,53}
NOTES = {109:'war brought on (abstract)', 143:'trickle of sleep ran in his brain (metaphor)', 168:'its days ran (time)',
         172:'wealth flows among them (borderline)', 26:'one passage, six tokens (rights run for/against)'}

out = subprocess.run([sys.executable, str(ROOT/'src/negative_control_jry.py')], capture_output=True, text=True, check=True).stdout
rows = [l.split('\t') for l in out.strip().split('\n')]
counts = {'nahj': {'H':0,'M':0}, 'jahili': {'H':0,'M':0}}
with open(ROOT/'data/classifications/jry_negative_control.csv','w',newline='',encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['idx','source','token','context','class','note'])
    for idx, src, tok, ctx in rows:
        i = int(idx)
        c = 'H' if i in H else 'M' if i in M else 'ambiguous' if i in AMBIG else 'X'
        w.writerow([i, src, tok, ctx, c, NOTES.get(i,'')])
        g = 'nahj' if src == 'nahj' else 'jahili'
        if c in ('H','M'): counts[g][c] += 1
for g, c in counts.items():
    n = c['H'] + c['M']
    p = fisher_exact([[0, 64], [c['M'], c['H']]])[1]
    print(f"{g:7s} physical={c['H']:3d} abstract={c['M']:3d}  abstract share={c['M']/n:.0%}  Fisher exact vs Quran 0/64: p={p:.2g}")
print('Quran   physical= 64 abstract=  0  abstract share=0%')
