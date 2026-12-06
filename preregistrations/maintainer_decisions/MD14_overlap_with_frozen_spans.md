# MD14 — Candidates inside a frozen family's verse span (2026-12-06)

Clarifies MD13 items 3–4. Decided from MD13 text only; no audit results read.

A passage whose verses lie inside the verse span of a frozen family is already coded in that family.
To avoid coding the same text twice:
1. It stays in the cumulative log under the key it was given (keys stay frozen), with a flag
   "inside span of F##".
2. When grouping keys into new families after the last block, flagged passages are NOT counted
   toward any new key's surah count and are NOT coded again.
3. If removing them leaves a key in fewer than two surahs, that key does not become a family.
4. The report lists every flagged overlap. Sensitivity: B2 verdict with and without counting
   them in the new families; if the verdicts differ, the weaker stands.

## Addendum A (2026-12-06): partial overlap
Flagging is done at verse level. In a partially overlapping passage, the verses inside a frozen
span are flagged and treated per items 1–3; the remaining verses stay as an unflagged candidate
under the same key and count normally. Families created from the entity blocks (e.g. AYYUB) are
frozen families for this rule.
