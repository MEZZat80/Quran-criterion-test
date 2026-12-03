# Pre-registrations — Protocol 3.1

This folder holds the frozen protocol and the independent Stage 0 pre-registrations, exactly as each executor delivered them. Nothing here is edited after commit; corrections go into new files.

| File | Executor | SHA-256 | Hash computed by code? |
|---|---|---|---|
| `protocol_v3.1.txt` | Researcher (frozen 2026-12-01) | `f833b4f9a5e748d96e673ce16407aeeb96be8216c94418d380ccb1093ed74093` | Yes (repository maintainer) |
| `chatgpt/preregistration_v1.json` | ChatGPT | `f173036cbf0c1f3a2446e2e1692db2c1ffbec4f2dc4d377a18e1ba6a955120a6` | Yes, by the executor; re-verified independently |
| `instinct/preregistration_v1.json` | Claude (separate session, outside the project, no memory) | `af1c9bf9f56a0219c3e6dfbef73183b36a61ecfcdf57b7ce21d387fce5f07179` | Yes, by the executor; re-verified by rerunning `build_preregistration.py` |
| `gemini/stage0_response.md` | Gemini | — | No: the executor had no code tool and declined to invent a hash. Kept as a design review, not as a protected registration |

Independent re-verification on 2026-12-01:

- ChatGPT's bundle carries a copy of the protocol whose bytes match `protocol_v3.1.txt`, so all executors received the same text.
- ChatGPT's QAC 0.4 file was recounted with separate code: 1,642 roots, 128,219 morphological segments, 77,429 word positions.
- instinct's figure of 1,651 roots comes from a modified fork of QAC (root corrections), not from a counting error.

Next file in this folder: `preregistration_shared.json`, the common execution registration (Stage 1).

## Stage 1 (committed 2026-12-01)

| File | SHA-256 |
|---|---|
| `preregistration_shared.json` | see `preregistration_shared.sha256` |
| `data_freeze_manifest.json` | listed inside `preregistration_shared.json` |

Built by `src/build_shared_registration.py`; corpora fixed by `scripts/fetch_frozen_corpora.sh` and `src/build_freeze_manifest.py`. Executor instructions: `EXECUTORS.md`.

## Aggregation layer (committed 2026-12-03, before any 3.1 result is unsealed)

| File | SHA-256 |
|---|---|
| `aggregation_layer/aggregation_preregistration_ar.md` | `4a7fc88b0f111baf699547acadc56b66db6804a5b2e33ecb64b6edb149200732` |

Written by the repository maintainer (this project's Claude, not an executor). It fixes in advance how each axis's sealed result will be converted into a likelihood-ratio weight and combined into one source-question ledger: symmetric conversion rule (Sellke–Bayarri–Berger bound for registered successes, its reciprocal for registered failures, 1 for inconclusive), contemporary controls as the governing comparison, Axis 6 excluded from the sum to avoid double counting, the least favourable executor's weight per axis, and prior-sensitivity reporting. It sits outside protocol 3.1 and does not modify it. Part of the Al-Mekkawi inferential framework (المنهج الاستدلالي المكاوي); borrowed tools are credited inside the file.
