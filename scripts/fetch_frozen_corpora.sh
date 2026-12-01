#!/usr/bin/env bash
# Stage 1 data freeze: every corpus at the exact commit named in preregistration_shared.json.
# Usage: bash scripts/fetch_frozen_corpora.sh   (creates ./corpora; then run: python src/verify_freeze.py)
set -euo pipefail
DEST="${DATA_DIR:-corpora}"
mkdir -p "$DEST"; cd "$DEST"
fetch () {  # name url commit [sparse-path ...]
  local name=$1 url=$2 commit=$3; shift 3
  [ -d "$name" ] || git clone -q --filter=blob:none --no-checkout "$url" "$name"
  git -C "$name" fetch -q --depth 1 origin "$commit"
  if [ "$#" -gt 0 ]; then git -C "$name" sparse-checkout init --no-cone; git -C "$name" sparse-checkout set "$@"; fi
  git -C "$name" checkout -q "$commit"
}
fetch quran-json        https://github.com/risan/quran-json.git           6523a9ad3b73bb7e8cb3a9cdf0ea774b8bab3123 '/data/tanzil/*'
fetch quranic-corpus    https://github.com/bnjasim/quranic-corpus.git     74416e4881d79e09713c170c7234226cb1785555 '/quranic-corpus-morphology-0.4.txt'
fetch quran-morph-fork  https://github.com/mustafa0x/quran-morphology.git 8f38b39016824284f9ed16ae15069ff9102c4acf '/quran-morphology.txt'
fetch hadith-json       https://github.com/AhmedBaset/hadith-json.git     70b83d6d21995bb32f8d7271cd75501be5a922a7 '/db/by_book/the_9_books/*'
fetch 0025AH            https://github.com/OpenITI/0025AH.git             05bfb1cad632ff98d62c925c6a28c0e3b4e67a64 '/data/*'
fetch 0425AH            https://github.com/OpenITI/0425AH.git             3a3c829e55a1e4fb614aa857e0d85f51d6a9f0ee '/data/0406SharifRadi/*'
fetch 0375AH            https://github.com/OpenITI/0375AH.git             16ef2958043f734f4296c596e254846e4a33c3e1 '/data/0354Mutanabbi/*'
fetch 0525AH            https://github.com/OpenITI/0525AH.git             6290621b58e063ed1aa47ffd0a6fc1630191e7cb '/data/0516IbnCaliHariri/*'
fetch 0150AH            https://github.com/OpenITI/0150AH.git             f9a52b5bbc3a65673fc73fb32331e7f33811c480 '/data/0139IbnMuqaffac/*'
echo "Frozen corpora ready in $DEST"
