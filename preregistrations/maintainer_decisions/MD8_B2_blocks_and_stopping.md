# MD8 — B2 work blocks and stopping rule

Date: 2026-12-02. Set before any B2 family is frozen or coded (Claude-instinct status: "No B2 result exists").

1. Work goes in blocks of 10 entities, in the MD4 order already committed (rank 1–10, 11–20, …).
2. For each block, in this order: full-verse audit for those entities, freeze the event families and hash them, then extract propositions and code pairs. Families already frozen in an earlier block are not reopened.
3. The executor announces the next block (its rank range) in the status message before starting it. Stopping happens only at a block boundary, and the reason written is capacity only.
4. Because the order is fixed by hash, any finished prefix of blocks is an unbiased sample (as S8). The report gives coverage: entities, families and pairs coded out of the totals.
5. Verdict with partial coverage follows R1: a confirmed contradiction in any coded family counts as found. If none is found, the verdict covers the coded blocks only, and the rest is "not evaluated", not "no contradiction".
6. The full-audit search for unnamed stories (MD4) is its own last block. The Genesis and Gospel control side uses the same block rule, ordered by SHA-256 of '20261201|B2|' + family id, as MD4.
