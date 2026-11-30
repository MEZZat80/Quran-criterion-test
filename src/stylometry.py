"""Register-controlled stylometry (Section 5 of the paper).

Corpora: Q = Quran; P = the Prophet's quoted words in Bukhari's Kitab al-Da'awat (chapter 80),
Muslim's Kitab al-Dhikr wa-l-Du'a (chapter 48) and every Bukhari/Muslim hadith mentioning a
sermon (khutba); N = Nahj al-Balagha. Five-word runs shared with the Quran are removed from P and N.

Expected output (main setting): d(Q,P)=1.193 d(P,N)=1.138 d(Q,N)=1.119,
difference +0.055 with 95% CI about [0.013, 0.100], 8 of 9 P segments nearer N.

Usage: python src/stylometry.py            main pre-registered result
       python src/stylometry.py --sens     plus all sensitivity settings
"""
import re
import sys
from collections import Counter

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage

from common import NAHJ, load_hadith, norm, quran_tokens, tokens

FW = ['من', 'في', 'علي', 'الي', 'عن', 'حتي', 'مع', 'عند', 'بين', 'ثم', 'او', 'ام', 'بل', 'ان', 'انما',
      'لا', 'ما', 'لم', 'لن', 'قد', 'الا', 'اذا', 'اذ', 'لو', 'لولا', 'كل', 'الذي', 'التي', 'الذين',
      'ذلك', 'هذا', 'كان', 'ليس', 'غير', 'كما', 'كيف', 'يوم', 'شيء']
PREF = ['و', 'ف', 'ب', 'ل', 'ك']
QUOTE = re.compile(r'"([^"]+)"')
BRACE = re.compile(r'\{[^}]*\}')


def strip_quran(t, q5):
    keep = [True] * len(t)
    for i in range(len(t) - 4):
        if tuple(t[i:i + 5]) in q5:
            for k in range(i, i + 5):
                keep[k] = False
    return [w for w, k in zip(t, keep) if k]


def prophetic(q5, dua_only=False):
    out, used = [], set()

    def add(h):
        key = (h['bookId'], h['idInBook'])
        if key in used:
            return
        used.add(key)
        text = BRACE.sub(' ', (h['arabic'] or '').replace('‏', '').replace('‎', ''))
        for qt in QUOTE.findall(text):
            out.extend(strip_quran(tokens(qt), q5))

    for book, chap in (('bukhari', 80), ('muslim', 48)):
        hs = load_hadith(book)['hadiths']
        for h in hs:
            if h['chapterId'] == chap:
                add(h)
        if not dua_only:
            for h in hs:
                if re.search(r'خطب(?:نا|هم|ه)?\b', norm(h['arabic'] or '')):
                    add(h)
    return out, len(used)


def nahj(q5):
    lines = NAHJ.read_text(encoding='utf-8').split('\n')
    start = next(i for i, l in enumerate(lines) if l.startswith('### | باب المختار من خطب'))
    buf = []
    for l in lines[start:]:
        if l.startswith('###') or l.startswith('#META'):
            continue
        buf.append(re.sub(r'PageV\d+P\d+|ms\d+', ' ', l).lstrip('#~ '))
    text = re.sub(r'(قال السيد|قال الرضي|قال الشريف)[^.]*\.', ' ', ' '.join(buf))
    return strip_quran(tokens(text), q5)


def features(seg, use_pref):
    n, c = len(seg), Counter(seg)
    v = [c[w] / n for w in FW]
    if use_pref:
        v += [sum(1 for w in seg if w.startswith(p) and len(w) > 2 and w not in FW) / n for p in PREF]
    return v


def run(C, seg=1000, use_pref=True, boot=2000, seed=0, verbose=False):
    segs = lambda t: [t[i:i + seg] for i in range(0, len(t) - seg + 1, seg)]
    X = {k: np.array([features(s, use_pref) for s in segs(v)]) for k, v in C.items()}
    A = np.vstack(list(X.values()))
    mu, sd = A.mean(0), A.std(0)
    sd[sd == 0] = 1
    Z = {k: (X[k] - mu) / sd for k in X}
    cd = lambda a, b: np.abs(a[:, None] - b[None]).mean(2).mean()
    dQP, dPN, dQN = cd(Z['Q'], Z['P']), cd(Z['P'], Z['N']), cd(Z['Q'], Z['N'])
    rng = np.random.default_rng(seed)
    r = lambda k: Z[k][rng.integers(0, len(Z[k]), len(Z[k]))]
    bs = []
    for _ in range(boot):
        q, p, n = r('Q'), r('P'), r('N')
        bs.append(cd(q, p) - cd(p, n))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    nearN = sum(np.abs(p - Z['N'].mean(0)).mean() < np.abs(p - Z['Q'].mean(0)).mean() for p in Z['P'])

    def purity(a, b):
        M = np.vstack([Z[a], Z[b]])
        lab = np.array([0] * len(Z[a]) + [1] * len(Z[b]))
        cl = fcluster(linkage(M, 'ward'), 2, 'maxclust')
        return sum(max(np.sum((cl == c) & (lab == l)) for l in (0, 1)) for c in set(cl)) / len(lab)

    nP = len(Z['P'])
    valid = 'valid' if nP >= 5 else 'BELOW VALIDITY RULE (<5 P segments)'
    print(f'seg={seg} prefixes={use_pref} segments Q/P/N={len(Z["Q"])}/{nP}/{len(Z["N"])} [{valid}]')
    if verbose:
        print(f'  d(Q,P)={dQP:.3f}  d(P,N)={dPN:.3f}  d(Q,N)={dQN:.3f}')
        print(f'  P segments nearer N centroid than Q centroid: {nearN}/{nP}')
    print(f'  difference d(Q,P)-d(P,N) = {dQP - dPN:+.3f}  95% CI [{lo:.3f}, {hi:.3f}]')
    print(f'  Ward purity Q/P={purity("Q", "P"):.2f}  P/N={purity("P", "N"):.2f}  Q/N={purity("Q", "N"):.2f}')


if __name__ == '__main__':
    Q = quran_tokens()
    q5 = set(tuple(Q[i:i + 5]) for i in range(len(Q) - 4))
    P, nh = prophetic(q5)
    N = nahj(q5)
    print(f'Quran {len(Q)} words | Prophetic {len(P)} words from {nh} hadith | Nahj {len(N)} words')
    C = {'Q': Q, 'P': P, 'N': N}
    run(C, verbose=True)
    if '--sens' in sys.argv:
        for seg, pref in ((1000, False), (500, True), (500, False), (2000, True)):
            run(C, seg, pref, boot=1000, seed=1)
        Pd, nd = prophetic(q5, dua_only=True)
        print(f'--- supplications only: {len(Pd)} words from {nd} hadith')
        Cd = {'Q': Q, 'P': Pd, 'N': N}
        for seg, pref in ((500, True), (500, False), (1000, True)):
            run(Cd, seg, pref, boot=1000, seed=1)
