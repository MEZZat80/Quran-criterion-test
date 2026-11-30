"""Shared paths, Arabic normalization and corpus loaders."""
import json
import os
import re
from pathlib import Path

DATA = Path(os.environ.get('DATA_DIR', 'corpora'))
HADITH = DATA / 'hadith-json/db/by_book/the_9_books'
QURAN = DATA / 'quran-json/data/tanzil/simple-clean.json'
NAHJ = DATA / '0425AH/data/0406SharifRadi/0406SharifRadi.NahjBalagha/0406SharifRadi.NahjBalagha.Shia20200618-ara1.mARkdown'
JAHILI_ROOT = DATA / '0025AH/data'

_DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')


def norm(t: str) -> str:
    """Remove diacritics and tatweel; unify hamza-alef forms, alef maqsura and ta marbuta."""
    t = _DIAC.sub('', t)
    t = re.sub('[إأآٱ]', 'ا', t)
    return t.replace('ى', 'ي').replace('ة', 'ه')


def tokens(t: str) -> list:
    return re.findall(r'[ء-ي]+', norm(t))


def load_hadith(book: str) -> dict:
    return json.load(open(HADITH / f'{book}.json', encoding='utf-8'))


def quran_tokens() -> list:
    q = json.load(open(QURAN, encoding='utf-8'))
    out = []
    for s in q.values():
        vs = s.get('verses') or s.get('ayahs') or s if isinstance(s, dict) else s
        items = vs.values() if isinstance(vs, dict) else vs
        for v in items:
            out += tokens(v if isinstance(v, str) else (v.get('text') or ''))
    return out


# Apparent-motion verbs (roots t-l-ʿ, gh-r-b, ʾ-f-l, b-z-gh, d-l-k) and hawa
VERB_RES = {
    'طلع': re.compile(r'^(?:[وفبل]{0,2})(?:ال)?(?:ت|ي|ا|ن)?(?:طلع|طالع|مطلع|طلوع|اطلع|يطلع|تطلع|طلعت)'),
    'غرب': re.compile(r'^(?:[وفبل]{0,2})(?:ال)?(?:ت|ي)?(?:غرب|غروب|مغرب|غارب|غربت)'),
    'افل': re.compile(r'^(?:[وفبل]{0,2})(?:ال)?(?:ت|ي)?(?:افل|افول|افلت|آفل)'),
    'بزغ': re.compile(r'^(?:[وفبل]{0,2})(?:ال)?(?:ت|ي)?(?:بزغ|بازغ|بزوغ)'),
    'دلك': re.compile(r'^(?:[وفبل]{0,2})(?:ال)?(?:ت|ي)?(?:دلك|دلوك|دلكت)'),
}
HAWA = re.compile(r'^(?:[وفبل]{0,2})(?:ت|ي)?(هوي|هوت|اهوي|اهوت|يهوي|تهوي|هاو|هاوي)$')
DAWR = re.compile(r'^(?:[وفبلك]{0,2})(?:ال)?(?:ت|ي)?(دار|دارت|يدور|تدور|دوران|دائر|دائره|دوار|دواره|دائرا)$')
# Celestial nouns with any proclitic, article, tanween alef or pronoun suffix
BODY = re.compile(r'^(?:[وفبلك]{0,2})(?:ال)?(شمس|قمر|بدر|هلال|نجم|نجوم|انجم|كوكب|كواكب|ثريا|سها)(?:ا|ان|ين|ها|هم|ه)?$')
FALAK = re.compile(r'^(?:[وفبلك]{0,2})(?:ال)?(فلك|افلاك)(?:ا|ها|ه)?$')
WINDOW = 6

# Version-1 patterns, used for the hadith tests exactly as run (reproduces the 138 candidates)
BODY_V1 = re.compile(r'^(?:[وفبلك]{0,2})(?:ال)?(شمس|قمر|بدر|هلال|نجم|نجوم|كوكب|كواكب|ثريا)(?:ها|هم|ه)?$')
HAWA_V1 = re.compile(r'^(?:[وفبل]{0,2})(?:ت|ي)?(?:هوي|هوت|اهوي|يهوي|تهوي)$')
