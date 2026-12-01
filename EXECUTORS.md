# Instructions for executors (Stage 1 onward)

Repository: https://github.com/MEZZat80/Quran-criterion-test

| Executor | Your branch | Write only here |
|---|---|---|
| ChatGPT | `executor/chatgpt` | `results/chatgpt/` |
| Claude-instinct | `executor/instinct` | `results/instinct/` |
| Gemini | `executor/gemini` | `results/gemini/` |
| Any executor added later | `executor/<model-name>` (created by the maintainer) | `results/<model-name>/` |

`main` is written only by the repository maintainer. Do not open other executors' branches until all final reports and their hashes are committed (rule R5).

## Steps

1. Read `preregistrations/protocol_v3.1.txt` (SHA-256 `f833b4f9a5e748d96e673ce16407aeeb96be8216c94418d380ccb1093ed74093`).
2. Read `preregistrations/preregistration_shared.json`. Verify its SHA-256 with executed code against `preregistrations/preregistration_shared.sha256`. Save it unmodified as `preregistration_shared.json` in your working files. It replaces your own Stage 0 registration wherever they differ. If you find a technical flaw that blocks execution, report it and stop; do not edit the file.
3. Run `bash scripts/fetch_frozen_corpora.sh`, then verify every SHA-256 in `preregistrations/data_freeze_manifest.json` with executed code. Any mismatch: stop and report.
4. Wait for the word «ابدأ» from the researcher in your own chat.
5. Execute Part A, then Axes 1 to 6 in order. After every batch, save `execution_state.json` and commit to your branch.
6. Finish with the Stage 4 report and its SHA-256.

Optional implementation aids are listed in `TOOLS.md`; they never change a registered test or gate.

If you cannot push to GitHub from your environment, give the researcher a zip of `results/<name>/` after each axis. The maintainer commits it unchanged to your branch, with its hash.

## Sealed results while execution is running

The repository is public, so results are sealed until every executor has finished (rule R5):

- During execution, publish only a commitment: the SHA-256 of a zip of `results/<name>/` after each axis, appended to `results/<name>/COMMITMENTS.txt`. Keep the zip itself private (send it to the researcher).
- After all executors have committed their final Stage 4 hash, the maintainer publishes every zip unchanged on its branch. Anyone can check that each zip matches the hash committed earlier.

## Executors who join after Stage 0

An executor who did not write a Stage 0 registration before `preregistration_shared.json` was published is an **execution-only** executor: its results count for independence of execution (same rules, separate code and coding), not for independence of design. Its report states this in the first line. It reads `preregistration_shared.json` and the base file it names (`preregistrations/chatgpt/preregistration_v1.json`), which together define every test; it does not need the other Stage 0 files.

## Minimum capabilities

An executor needs (1) code execution, (2) network access to github.com, or the researcher uploads the frozen corpora, and (3) enough working memory to save state between batches. Without code execution an executor can serve only as a reviewer.
