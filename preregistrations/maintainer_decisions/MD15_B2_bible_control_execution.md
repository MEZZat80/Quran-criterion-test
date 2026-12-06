# MD15 — Executing the B2 Bible controls (2026-12-06)

Decided from the protocol, S7, MD2 Q1 and MD5 only. No B2 results were read.

1. Texts: only the frozen files in preregistrations/translated_sources/ (Van Dyck USFM, primary;
   original-language files for the MD5 sensitivity). Verify every file against SHA256SUMS.txt before use.
2. Control units (protocol axis 2): (a) parallel narratives across the four Gospels;
   (b) doublets in Genesis. Build each list from a mechanical/declared rule BEFORE reading any
   pair, freeze it, and commit its hash. The rule used must be written in the frozen file.
3. Order: ascending SHA-256 of '20261201|B2ctrl|' + control unit id. Blocks of 3 units.
   MD8 stopping rule (block boundaries only), MD9 timing.
4. Same codebook, same fact fields, same three categories and the same contradiction definition as
   the Quran side. Same freeze sequence: inputs → dimensions → propositions → exceptions → pairs.
5. Mandatory label on every output (protocol, S7): translated, multi-editor, non-Arabic control;
   no verdict in either direction rests on it alone.
6. MD5: after the Van Dyck pass, code the same units again on the original-language texts as a
   sensitivity that cannot change any verdict.
7. The second coder pack is not built until the maintainer names the coder.
