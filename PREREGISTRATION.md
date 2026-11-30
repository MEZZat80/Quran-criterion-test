# Pre-registration log

Each entry was written to the project log, with its date, before the corresponding data were opened. Thresholds and weights below are as registered; nothing was changed after results were seen. Where a correction was made later, it is recorded as a dated addition.

Evidence scale: strongly supported · probable but unsettled · viable but needs evidence · weak. Failure criteria come from the text: Q 4:82 ("much inconsistency") and Q 2:23 ("a surah like it").

## 1. Observer frame against post-Islamic texts (registered 2026-11-25)

- **Question.** Is the Quran's observer-frame discipline found in human Arabic texts from the same linguistic environment?
- **Controls.** al-Mutanabbi's diwan, *Nahj al-Balagha*; al-Sharif al-Radi's diwan added after registration because the al-Mutanabbi edition was small.
- **D1, observer frame.** Uniqueness if the control's unmarked share exceeds 20%; failure if its marked share is 95% or more. Result: 11 of 15 unmarked (73%). Passed.
- **D2, *hawa* vs *afala*.** Uniqueness if the control mixes them at least once. Result: one mixing (al-Radi, a simile). Passed narrowly.
- **D3, revolving.** Uniqueness if the control applies *d-w-r* to a celestial body or orbit at least once. Original result: zero, failed. **Correction (2026-11-30):** "and a shining moon, in a revolving orbit" in the first sermon of *Nahj al-Balagha* had been missed by the search; D3 passed.
- **Weights as registered.** All three pass: uniqueness of celestial-motion discipline becomes strongly supported.

## 2. Hadith as a control (registered 2026-11-30)

- **Question.** Does the Prophet's own speech, same speaker, era and language, show the Quran's observer-frame discipline?
- **Corpus.** Sahih al-Bukhari and Sahih Muslim; only the Prophet's quoted words; variant narrations counted once.
- **Asymmetry, written before the result.** A single human author predicts no difference. A divine source allows a difference but does not require one.
- **Thresholds.** Difference if the unmarked share exceeds 20%; no difference if the marked share is 95% or more; 80–95% inconclusive.
- **Result.** 4 of 27 unmarked (15%). Inconclusive under every reasonable reading.
- **Secondary test (registered before opening six further collections).** Prediction: at least one new Prophetic cosmological text mixes apparent and real motion beyond the Abu Dharr hadith. Failure: zero. Result: zero, failed.

## 3. Register-controlled stylometry (registered 2026-11-30)

- **Question.** With register controlled, is the Prophet's formal speech closer in style to the Quran or to another human author?
- **Corpora, features, segments and distance** as in `src/stylometry.py`, fixed before any corpus was built.
- **Hypothesis.** d(Quran, Prophetic) > d(Prophetic, Nahj).
- **Success.** Positive difference with a 95% bootstrap CI (2,000 resamples) excluding zero. **Failure.** Negative difference with a CI excluding zero. **Inconclusive.** CI includes zero.
- **Validity rule.** At least 5 Prophetic segments.
- **Result.** +0.055, CI [0.013, 0.100]. Passed.

## 4. Pre-Islamic poetry baseline (registered 2026-11-30)

- **Question.** Is the Quran's celestial-motion discipline already present in Arabic before the Quran?
- **Corpus.** 24 pre-Islamic diwans, one edition per poet, Abu Talib excluded.
- **Tests.** D1, D2 and D3 worded exactly as in entry 1, with search patterns extended to all suffixes and tanween.
- **Results.** D1: 4 of 14 unmarked (29%), passed, at the margin. D2: zero mixings, failed. D3: zero, failed.

## 5. Corrections log

| Date | Error | Effect |
| --- | --- | --- |
| 2026-11-25 | A popular distinction (*sana* = hardship, *ʿam* = ease) was tested as if the Quran claimed it | Recorded as a failed human reading |
| 2026-11-25 | Early design judged by speaker rather than observer frame | Rule restated before confirmatory counts |
| 2026-11-30 | Field chosen for the hadith test was rare in Prophetic speech and dominated by legal timing | Replaced by register-controlled stylometry |
| 2026-11-30 | D3 search missed "in a revolving orbit" in *Nahj al-Balagha* | D3 against post-Islamic texts corrected from failed to passed |

## 6. Negative control for the j-r-y field (registered 2026-11-30, after the first external review)

- **Question.** Is the Quran's restriction of *j-r-y* to physical motion (0 abstract uses in 64) a feature of the Quran or of Arabic?
- **Controls.** *Nahj al-Balagha*; the 24 pre-Islamic diwans.
- **Rule.** H = a physical body moving; M = abstract sense (destiny, time, ruling, speech, "jara majra"); other roots, girls, names, neighbours, commentary prose and exact duplicate lines excluded.
- **Thresholds.** Distinctive if a control's abstract share exceeds 10%; failure if both controls are at 2% or less; between, inconclusive.
- **Result.** *Nahj al-Balagha* 35 of 43 abstract (81%); pre-Islamic poetry 4 of 50 (8%; Fisher exact vs the Quran's 0 of 64, p = 0.035). Distinctive against *Nahj al-Balagha*; inconclusive band against pre-Islamic poetry; failure condition not met.
- **Scripts.** `src/negative_control_jry.py`, `src/classify_jry.py`.

## 7. Next phase: whole-text protocol

Six axes covering the entire text (random root sampling with a fixed seed, narrative consistency, context and endings, reference frame and address, whole-text stylometry across eras and genres, imitability). This phase will be registered on OSF before any data are opened.
