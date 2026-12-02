# MD7 — How a permuted ending gets a score (A4, B3a)

Date: 2026-12-02. Taken from the base registration text only (ChatGPT preregistration_v1, A4 and B3a), without reading any A4 or B3a result.

Gap reported by Claude-instinct: the frozen texts say "10000 constrained permutations" but give no score for a verse paired with an ending it does not really have.

The base already answers it: A4 extraction says "Freeze all candidate-context labels before permutation", and B3a uses "same score and constraints". So:

1. Inside each permutation stratum (A4 constraints), every verse is labeled against every distinct ending found in that stratum, on the same 0/1/2 scale (clear 2, link by inference 1, definition 0, no link 0, unclear = missing), with the current and previous verse as context.
2. Labeling is blind: for each verse the coder sees its stratum's candidate endings in random order (seed 20261201), without being told which one is the real ending. The real-ending label used for the observed statistic is taken from this same sheet.
3. The full verse × candidate matrix is hashed and committed before the first permutation. Permutation then only looks scores up; no label is added or changed afterwards.
4. Strata with one distinct ending cannot move and are counted as frozen (the 20% movable rule stays).
5. If the matrix is too large for the executor, the no-link proportion is still reported, and the permutation part is "not evaluable (executor capacity)". Strata are never merged or relaxed to make it smaller.
6. The second coder labels the same blind matrix for a hashed 20% of strata (order by SHA-256 of '20261201|A4|' + stratum id).
