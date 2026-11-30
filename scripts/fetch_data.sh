#!/usr/bin/env bash
# Downloads every source corpus at the exact commit used in the paper.
# Usage: bash scripts/fetch_data.sh   (creates ./corpora)
set -euo pipefail
DEST="${DATA_DIR:-corpora}"
mkdir -p "$DEST"
cd "$DEST"

fetch () {  # name url commit [sparse-path ...]
  local name=$1 url=$2 commit=$3; shift 3
  if [ ! -d "$name" ]; then
    git clone --filter=blob:none --no-checkout "$url" "$name"
  fi
  git -C "$name" fetch --depth 1 origin "$commit"
  if [ "$#" -gt 0 ]; then
    git -C "$name" sparse-checkout init --no-cone
    git -C "$name" sparse-checkout set "$@"
  fi
  git -C "$name" checkout -q "$commit"
}

fetch hadith-json https://github.com/AhmedBaset/hadith-json.git 70b83d6d21995bb32f8d7271cd75501be5a922a7
fetch quran-json  https://github.com/risan/quran-json.git      6523a9ad3b73bb7e8cb3a9cdf0ea774b8bab3123
fetch 0425AH      https://github.com/OpenITI/0425AH.git        3a3c829e55a1e4fb614aa857e0d85f51d6a9f0ee 'data/0406SharifRadi/*'
fetch 0025AH      https://github.com/OpenITI/0025AH.git        05bfb1cad632ff98d62c925c6a28c0e3b4e67a64 'data/0001*'
echo "Corpora ready in $DEST"
