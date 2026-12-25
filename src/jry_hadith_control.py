"""jry contemporary-prose control (pre-registered 2026-12-25, preregistrations/jry_hadith_control).
Lists every j-r-y match in Bukhari and Muslim with the same JRY regex and context window as the
Nov 30 negative control, deduplicated by identical normalized window.
Usage: python src/jry_hadith_control.py > candidates.tsv
"""
import re, sys
from common import load_hadith, norm
from negative_control_jry import JRY

seen, rows = set(), []
for book in ('bukhari', 'muslim'):
    for h in load_hadith(book)['hadiths']:
        toks = re.findall(r'[ء-ي]+', norm(h.get('arabic') or ''))
        for i, t in enumerate(toks):
            if JRY.match(t):
                ctx = ' '.join(toks[max(0, i - 7):i + 6])
                if ctx in seen:
                    continue
                seen.add(ctx)
                rows.append((book, h['idInBook'], t, ctx))
print('k\tbook\tid\ttoken\tcontext')
for k, r in enumerate(rows):
    print(k, *r, sep='\t')
print(f'# unique windows: {len(rows)}', file=sys.stderr)
