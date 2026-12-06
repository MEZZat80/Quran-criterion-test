# MD13 — Contemporary events and new families found in the B2 audit (2026-12-06)

Decided from the protocol and registration text only. No audit results were read.

## Text
Protocol, axis 2: "every story that appears in two or more surahs" (كل قصة وردت في سورتين أو أكثر).
The listed examples are all past prophets, followed by "and others". The text neither includes nor
excludes events contemporary with the Prophet (e.g. Badr, the plot of al-Anfal 30).

## Decision
1. Unresolvable from the text. Same rule as MD4 Q1: bound both ways. The B2 verdict is computed
   (a) without contemporary-event families and (b) with them. If the two verdicts differ, the weaker stands.
2. During the audit, log every narrative candidate, past or contemporary, with surah and verse range,
   tag (past / contemporary / undeterminable), and no coding. Freeze each block's candidate file before
   coding, as now.
3. After the last audit block: group candidates mechanically. A candidate that appears in 2+ surahs
   becomes a NEW family. New families are coded after the audit in ascending SHA-256 of
   '20261201|B2|' + new family id, under MD8 block rules and MD9 timing.
4. Frozen families are not reopened. A later retelling of an already-frozen family is logged as
   a missed occurrence of the original extraction (counts toward the miss rate) and is not coded.
   Stage 5 reports the count.
5. Candidates appearing in one surah only stay uncoded and are listed in the report.
