# Testing the Quran's Self-Declared Falsification Criterion

Pre-registered, reproducible tests of the Quran against human Arabic control texts.

The Quran names its own failure condition: a text "from other than God" would show "much inconsistency" (Q 4:82), and no one can produce "a surah like it" (Q 2:23). This repository holds everything needed to rerun the tests reported in the paper: the source corpora at pinned commits, the scripts, the hand classifications and a blind sheet for an independent second coder.

**Paper:** *Testing the Quran's Self-Declared Falsification Criterion: Pre-Registered, Reproducible Tests Against Human Arabic Controls* (Moataz Al-Mekkawy, 2026). Preprint DOI: to be added on Zenodo release.

## Main results

| Test | Quran | Human controls | Section |
| --- | --- | --- | --- |
| Apparent motion (rise, set) stated as a plain fact about a celestial body | 0 of 11 | Prophetic speech 4 of 27 (15%) · pre-Islamic poetry 4 of 14 (29%) · post-Islamic poetry and prose 11 of 15 (73%) | 4 |
| Register-controlled stylometry: is the Prophet's formal speech closer to the Quran or to *Nahj al-Balagha*? | — | Closer to *Nahj al-Balagha*: d(Q,P) − d(P,N) = +0.055, 95% CI [0.013, 0.100] | 5 |
| Exhaustive lexical fields (*j-r-y* 64/64, *mustaqarr* 10/10, *d-w-r* for celestial bodies 0/55) | no inconsistency | — | 3 |
| Negative control: *j-r-y* used in an abstract sense | 0 of 64 | *Nahj al-Balagha* 35 of 43 (81%) · pre-Islamic poetry 4 of 50 (8%, Fisher p = 0.035) | 3.2 |

Negative and inconclusive results are reported in full in the paper (Section 6) and in `PREREGISTRATION.md`.

## Reproduce

Requires Python 3.10+, git and about 1 GB of disk.

```bash
pip install -r requirements.txt
bash scripts/fetch_data.sh                 # corpora at the exact commits used
export DATA_DIR=corpora

python src/stylometry.py --sens            # Section 5: distances, bootstrap CI, sensitivity table
python src/observer_frame_hadith.py > candidates_hadith.tsv   # Section 4: 138 hadith candidates
python src/observer_frame_poetry.py        # Sections 4 and 6: pre-Islamic scans (D1, D2, D3)
python src/make_classification_files.py    # prints the observer-frame shares from the classification table
python src/classify_jry.py                 # Section 3.2: negative control for the j-r-y field
```

Expected stylometry output, main setting:

```
Quran 78248 words | Prophetic 9068 words from 487 hadith | Nahj 67846 words
seg=1000 prefixes=True segments Q/P/N=78/9/67 [valid]
  d(Q,P)=1.193  d(P,N)=1.138  d(Q,N)=1.119
  P segments nearer N centroid than Q centroid: 8/9
  difference d(Q,P)-d(P,N) = +0.055  95% CI [0.013, 0.100]
```

## Repository layout

| Path | Contents |
| --- | --- |
| `PREREGISTRATION.md` | Each test's question, prediction, failure threshold and weights, as registered before the data were opened |
| `scripts/fetch_data.sh` | Downloads the four source repositories at pinned commits |
| `src/common.py` | Arabic normalization, search patterns, corpus paths |
| `src/stylometry.py` | Burrows' Delta on 38 function words + 5 proclitic rates, bootstrap, clustering, sensitivity |
| `src/observer_frame_hadith.py` | Candidate extraction from Sahih al-Bukhari and Sahih Muslim |
| `src/observer_frame_poetry.py` | Candidate extraction from 24 pre-Islamic diwans |
| `src/make_classification_files.py` | The single-coder classification table and the blind second-coder sheet |
| `data/classifications/observer_frame.csv` | Every classified case with its class (A marked, B unmarked, X excluded) and marker |
| `second_coder/` | Blind sheet and instructions for independent reliability coding |

## Data sources

| Corpus | Repository | Commit |
| --- | --- | --- |
| Hadith (nine books) | [AhmedBaset/hadith-json](https://github.com/AhmedBaset/hadith-json) | `70b83d6` |
| Quran, Tanzil simple-clean | [risan/quran-json](https://github.com/risan/quran-json) | `6523a9a` |
| *Nahj al-Balagha*, al-Sharif al-Radi | [OpenITI/0425AH](https://github.com/OpenITI/0425AH) | `3a3c829` |
| Pre-Islamic diwans | [OpenITI/0025AH](https://github.com/OpenITI/0025AH) | `05bfb1c` |

Quran concordance counts in Section 3 come from the [quran.ai](https://mcp.quran.ai) concordance (edition ar-uthmani-hafs); Quranic excerpts in the classification table follow edition ar-imlaei. The post-Islamic poetry controls (al-Mutanabbi, al-Radi's diwan) come from OpenITI and are listed in the paper.

## Help wanted: independent second coder

All hand classifications so far were made by one coder who knew the hypothesis. If you read Classical Arabic, you can make the study stronger: follow `second_coder/INSTRUCTIONS.md`, classify the blind sheet without opening `data/`, and open an issue with your results. Agreement will be reported as Cohen's kappa, whatever it shows.

## Roles

Research directed by Moataz Al-Mekkawy. Test design, scripts and classification by an AI research assistant (Claude, Anthropic) under pre-registration.

## License

Code: MIT. Text and classification data: CC BY 4.0. Source corpora keep their own licenses.

---

### ملخص بالعربي

القرآن حدّد بنفسه معيار فشله: «ولو كان من عند غير الله لوجدوا فيه اختلافًا كثيرًا» (النساء ٨٢). المستودع ده فيه كل اللي يلزم عشان أي باحث يعيد الاختبارات بنفسه: النصوص بنسخها المثبتة، والكود، والتصنيفات، وورقة عمياء لمصنّف تاني مستقل. أهم النتايج: القرآن عمره ما وصف طلوع أو غروب جرم كخبر مطلق (صفر من ١١)، وكل النصوص البشرية فعلت ده (الحديث ١٥٪، الشعر الجاهلي ٢٩٪، ما بعد الإسلام ٧٣٪). وكلام النبي ﷺ الرسمي أقرب في أسلوبه لنهج البلاغة منه للقرآن.
