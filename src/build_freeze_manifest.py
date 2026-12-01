"""Builds data_freeze_manifest.json: the exact file and SHA-256 of every corpus witness used in Stage 2+.
Witness rule (frozen, metadata only, no text read): inside each work folder take text files (no .yml/.md);
prefer name ending '.completed', then '.mARkdown', then the first name in byte order."""
import hashlib, json, os, sys
from pathlib import Path
ROOT = Path(os.environ.get('DATA_DIR', 'corpora'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def witness(folder):
    c = sorted(f for f in folder.iterdir() if f.is_file() and f.suffix not in ('.yml', '.md'))
    for suf in ('.completed', '.mARkdown'):
        hit = [f for f in c if f.name.endswith(suf)]
        if hit: return hit[0], c
    return (c[0] if c else None), c
def entry(corpus, path, extra=None):
    d = {'corpus': corpus, 'path': str(path.relative_to(ROOT)), 'bytes': path.stat().st_size, 'sha256': sha(path)}
    if extra: d.update(extra)
    return d
out = []
out.append(entry('quran_text', ROOT/'quran-json/data/tanzil/simple-clean.json'))
out.append(entry('quran_morphology_primary_QAC0.4', ROOT/'quranic-corpus/quranic-corpus-morphology-0.4.txt'))
out.append(entry('quran_morphology_sensitivity_fork', ROOT/'quran-morph-fork/quran-morphology.txt'))
for f in sorted((ROOT/'hadith-json/db/by_book/the_9_books').glob('*.json')):
    out.append(entry('hadith', f, {'role': 'primary' if f.stem in ('bukhari', 'muslim') else 'not_used_in_confirmatory_tests'}))
MUKHADRAM = {'0005Hadira', '0007MaymunIbnQaysAcsha', '0011CamirIbnTufayl', '0021CamrZubaydi', '0022ShammakhIbnDirar', '0024TumadirBinCamrKhansa'}
for poet in sorted((ROOT/'0025AH/data').iterdir()):
    if not poet.is_dir() or poet.name in ('0001Quran', '0001AbuTalibCabdManaf'): continue
    for work in sorted(poet.iterdir()):
        if not work.is_dir() or not work.name.endswith('.Diwan'): continue
        w, cands = witness(work)
        if w: out.append(entry('pre_islamic_poetry', w, {'poet': poet.name, 'era': 'mukhadram' if poet.name in MUKHADRAM else 'jahili',
                                                       'role': 'sensitivity_only' if poet.name in MUKHADRAM else 'primary', 'n_witnesses': len(cands)}))
for corpus, folder in [('nahj_al_balagha', '0425AH/data/0406SharifRadi/0406SharifRadi.NahjBalagha'),
                       ('radi_diwan', '0425AH/data/0406SharifRadi/0406SharifRadi.Diwan'),
                       ('mutanabbi', '0375AH/data/0354Mutanabbi/0354Mutanabbi.Diwan'),
                       ('hariri_maqamat', '0525AH/data/0516IbnCaliHariri/0516IbnCaliHariri.Maqamat'),
                       ('ibn_muqaffa_adab_kabir', '0150AH/data/0139IbnMuqaffac/0139IbnMuqaffac.AdabKabir'),
                       ('ibn_muqaffa_durra_yatima', '0150AH/data/0139IbnMuqaffac/0139IbnMuqaffac.DurraYatima')]:
    w, cands = witness(ROOT/folder)
    out.append(entry(corpus, w, {'n_witnesses': len(cands)}) if w else {'corpus': corpus, 'status': 'MISSING'})
print(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True))
