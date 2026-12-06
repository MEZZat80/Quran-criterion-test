# MD12 — Block unit for the unnamed-stories full-verse audit (2026-12-06)

Decided from MD4/MD8 text only. No audit results were read.

1. Order: ascending SHA-256 of '20261201|audit|' + surah number (MD4 Q2). This is the
   same order MD4 fixes for the second coder's sample, so the second coder's 12 surahs
   are always inside what the executor has audited and the miss rate stays computable
   even under partial coverage.
2. Block = 10 surahs in that order; 12 blocks (the last has 4). Full verses read (MD4 Q2).
3. MD8 stopping rule applies: stop only at a block boundary; report covered surahs.
4. Block 1 began on the executor's proposal before this decision. The proposal equals this
   decision, so block 1 stands. Logged as a timing note, not a deviation.
5. Known limitation for Stage 5: the executor knows which surahs the second coder will
   sample (MD4 is public). The report states this.
