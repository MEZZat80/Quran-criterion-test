# Instructions for executors (Stage 1 onward)

Repository: https://github.com/MEZZat80/quran-criterion-test

| Executor | Your branch | Write only here |
|---|---|---|
| ChatGPT | `executor/chatgpt` | `results/chatgpt/` |
| Claude-instinct | `executor/instinct` | `results/instinct/` |
| Gemini | `executor/gemini` | `results/gemini/` |

`main` is written only by the repository maintainer. Do not open other executors' branches until all final reports and their hashes are committed (rule R5).

## Steps

1. Read `preregistrations/protocol_v3.1.txt` (SHA-256 `f833b4f9a5e748d96e673ce16407aeeb96be8216c94418d380ccb1093ed74093`).
2. Read `preregistrations/preregistration_shared.json`. Verify its SHA-256 with executed code against `preregistrations/preregistration_shared.sha256`. Save it unmodified as `preregistration_shared.json` in your working files. It replaces your own Stage 0 registration wherever they differ. If you find a technical flaw that blocks execution, report it and stop; do not edit the file.
3. Run `bash scripts/fetch_frozen_corpora.sh`, then verify every SHA-256 in `preregistrations/data_freeze_manifest.json` with executed code. Any mismatch: stop and report.
4. Wait for the word «ابدأ» from the researcher in your own chat.
5. Execute Part A, then Axes 1 to 6 in order. After every batch, save `execution_state.json` and commit to your branch.
6. Finish with the Stage 4 report and its SHA-256.

If you cannot push to GitHub from your environment, give the researcher a zip of `results/<name>/` after each axis. The maintainer commits it unchanged to your branch, with its hash.
