"""Negative control for the lexical field j-r-y (registered 2026-11-30).
Lists every occurrence of the root in Nahj al-Balagha and the 24 pre-Islamic diwans with context,
for classification as physical motion (H), abstract sense (M), or excluded (girl/name/neighbour/ambiguous).
Usage: python src/negative_control_jry.py
"""
import re
from common import NAHJ, norm
from observer_frame_poetry import clean, pick_diwans

JRY = re.compile(r'^(?:[وفبلك]{0,2})(?:ال)?(?:ي|ت|ا|ن|س)?(?:جري|جرت|جرين|جروا|جريا|جريان|جاري|جاريه|جاريات|مجري|مجرا|اجري|اجرا|جرا)(?:ه|ها|هم|ن|ت|ا|ك)?$')


def scan(name, text):
    toks = re.findall(r'[ء-ي]+', text)
    for i, t in enumerate(toks):
        if JRY.match(t):
            yield name, t, ' '.join(toks[max(0, i - 7):i + 6])


if __name__ == '__main__':
    lines = NAHJ.read_text(encoding='utf-8').split('\n')
    start = next(i for i, l in enumerate(lines) if l.startswith('### | باب المختار من خطب'))
    nahj = norm(' '.join(re.sub(r'PageV\d+P\d+|ms\d+', ' ', l) for l in lines[start:] if not l.startswith('###')))
    rows = list(scan('nahj', nahj))
    for poet, path in pick_diwans():
        rows += list(scan(poet[4:], clean(path.read_text(encoding='utf-8'))))
    for k, (src, tok, ctx) in enumerate(rows):
        print(f'{k}\t{src}\t{tok}\t{ctx}')
