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
