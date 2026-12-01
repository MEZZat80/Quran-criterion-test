# ChatGPT execution checkpoint, 2026-12-01 (not a results report)

- Attempt 1 (earlier chat): corpus fetch failed (git exit 128), 1 of 48 files verified. Not counted.
- Attempt 2 (this checkpoint): shared registration hash matched; all 48 frozen corpus files matched. Execution stopped correctly at the dependency preflight because CAMeL Tools 1.6.0 was not installed (S2). No analysis was run.
- checkpoint zip SHA-256 (as reported by the executor and verified by the maintainer): cd5c96fbf29d140bb73819ac2923171ba8373eea462de113421d1d11e88cc3c5
- Next: maintainer supplied an offline CAMeL Tools 1.6.0 + calima-msa-r13 bundle (camel_tools_1.6.0_offline.zip, SHA-256 d8ee9df4f2b1b1d181abdefacf4e40c94e1adca8cd66bf6532e8a38d56286d88). Requires Python >= 3.11.
