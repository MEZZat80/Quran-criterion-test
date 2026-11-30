"""Observer-frame test, hadith control (Section 4 of the paper).

Step 1: extract every hadith in Sahih al-Bukhari and Sahih Muslim with an apparent-motion
verb within six words of a celestial noun. Expected: 138 candidates (Bukhari 73, Muslim 65).
Step 2: the manual classification of the 27 independent Prophetic texts is in
data/classifications/observer_frame.csv (corpus = hadith).

Usage: python src/observer_frame_hadith.py > candidates_hadith.tsv
"""
import re
import sys
from collections import Counter

from common import BODY_V1, HAWA_V1, VERB_RES, WINDOW, load_hadith, norm

VERBS = dict(VERB_RES, **{'هوي': HAWA_V1})


def candidates(book):
    for h in load_hadith(book)['hadiths']:
        toks = re.findall(r'[ء-ي]+', norm(h.get('arabic') or ''))
        hits = set()
        for i, t in enumerate(toks):
            if not BODY_V1.match(t):
                continue
            for j in range(max(0, i - WINDOW), min(len(toks), i + WINDOW + 1)):
                if j != i:
                    for root, rx in VERBS.items():
                        if rx.match(toks[j]):
                            hits.add((root, t, toks[j]))
        if hits:
            yield book, h['idInBook'], sorted(hits)


if __name__ == '__main__':
    counts = Counter()
    print('book\tid\troot\tbody\tverb')
    for book in ('bukhari', 'muslim'):
        for b, i, hits in candidates(book):
            counts[b] += 1
            for root, body, verb in hits:
                print(f'{b}\t{i}\t{root}\t{body}\t{verb}')
    print(f'# candidates: {sum(counts.values())} {dict(counts)}', file=sys.stderr)
