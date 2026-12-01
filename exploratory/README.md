# Exploratory (not part of the registered tests)

Scripts here test claims from earlier literature. They are outside Protocol 3.1 and do not change any registered test, gate, or hash.

- `kaheel_unique_words_per_surah.py`: tests al-Kaheel's claim that every surah contains word forms found in no other surah, against Nahj al-Balagha and pooled Jahili poetry cut into 114 chunks of the same sizes as the surahs. Needs the frozen corpora (see `scripts/fetch_frozen_corpora.sh`).
