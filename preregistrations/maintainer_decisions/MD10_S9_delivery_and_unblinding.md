# MD10 — S9 delivery, supplements, and the unblinding code

Date: 2026-12-02. Follows MD9 item 6. No S9 code from the new session exists yet.

1. Only the S9 blind pack (and later supplements in the same format) goes to the S9 session. No Axis 1 batch zip, annotation file, unblinding code or source label goes there.
2. The pack is large (239 sheets, 26,132 lines). The S9 coding may run over several fresh chat sessions, in ascending rank order, stopping only at sheet boundaries. None of these sessions may contain the protocol coding of Axis 1. A session that has coded only S9 sheets may continue to the next sheets.
3. Roots past rank 290 get a supplementary blind pack in the same format when Axis 1 stops, built the same way (same seed rule), hashed before delivery.
4. The unblinding script (s9_unblind.py and any change to it) is hashed and committed by the executor BEFORE any S9 codes come back. The direction comparison uses that frozen script only.
5. Known limit, stated in the report: the codebook tells the coder that verse-format contexts are Quran and bayt/sentence contexts are controls, and Quranic wording is recognisable anyway. S9 tests coding stability under removed labels, not full blindness.
