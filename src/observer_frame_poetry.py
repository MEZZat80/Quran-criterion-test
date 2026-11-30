"""Observer-frame (D1), hawa/afala (D2) and revolving (D3) scans of pre-Islamic poetry
(Sections 4 and 6). One diwan per poet, the Abu Talib diwan excluded.

Expected: D1 candidates as classified in data/classifications/observer_frame.csv
(corpus = jahili: 10 marked, 4 unmarked, 3 excluded as personification);
D2 two borderline uses, zero mixings; D3 zero.

Usage: python src/observer_frame_poetry.py
"""
import re
from collections import defaultdict

from common import BODY, DAWR, FALAK, HAWA, JAHILI_ROOT, VERB_RES, WINDOW, norm


def pick_diwans():
    by_poet = defaultdict(list)
    for p in sorted(JAHILI_ROOT.glob('0001*/*.Diwan/*-ara*')):
        if p.suffix in ('.yml', '.md') or 'AbuTalib' in p.name:
            continue
        by_poet[p.parts[-3]].append(p)
    for poet, ps in sorted(by_poet.items()):
        pref = [p for p in ps if 'ShamAY' in p.name or 'Shamela' in p.name]
        yield poet, (pref or ps)[0]


def clean(t):
    t = re.sub(r'#META#.*', ' ', t)
    t = re.sub(r'PageV\d+P\d+|ms\d+|[%~#|\d]', ' ', t)
    return norm(t)


if __name__ == '__main__':
    out = {'D1': [], 'D2': [], 'D3': []}
    diwans = list(pick_diwans())
    for poet, path in diwans:
        toks = re.findall(r'[ء-ي]+', clean(path.read_text(encoding='utf-8')))
        for i, t in enumerate(toks):
            is_body = bool(BODY.match(t))
            if not (is_body or FALAK.match(t)):
                continue
            ctx = ' '.join(toks[max(0, i - 10):i + 11])
            for j in range(max(0, i - WINDOW), min(len(toks), i + WINDOW + 1)):
                if j == i:
                    continue
                w = toks[j]
                if is_body and any(VERB_RES[k].match(w) for k in ('طلع', 'غرب', 'افل', 'بزغ')):
                    out['D1'].append((poet, t, w, ctx))
                if is_body and HAWA.match(w):
                    out['D2'].append((poet, t, w, ctx))
                if DAWR.match(w):
                    out['D3'].append((poet, t, w, ctx))
    print(f'# diwans scanned: {len(diwans)}')
    seen = set()
    for k, rows in out.items():
        print(f'===== {k}')
        for poet, b, v, ctx in rows:
            if ctx not in seen:
                seen.add(ctx)
                print(f'{poet}\t[{b}/{v}]\t{ctx}')
