# Optional tools for executors

These tools may save implementation time. They are **aids, not rules**: none changes a test, a threshold or a gate in `preregistrations/preregistration_shared.json`. Whatever an executor uses, it records the package name, version and installed-file hashes in `requirements.txt` and `corpus_manifest.csv`, and every registered quality gate (S2 root-accuracy gate, S3 extraction audit, R3 reliability) still applies to the tool's output.

| Need in the protocol | Tool | Licence | Note |
|---|---|---|---|
| Unified morphological analyzer (S2) | CAMeL Tools, database `calima-msa-r13` (registered) | MIT | Built for Modern Standard Arabic; the S2 gate decides whether it is accurate enough on each classical corpus. `calima-msa-s31` has wider coverage but needs a separate licence and is **not** registered. |
| Classical-Arabic root extraction, for checking the S2 gate | AlKhalil Morpho Sys 2; Ibn-Ginni (BAMA + AlKhalil hybrid); Qutuf (uses the AlKhalil database) | various | Use only to help build the 200-token gold sample or as a labelled sensitivity analysis; never as a silent replacement for the registered analyzer. |
| Isnad / matn boundary (S3) | `pyHadith` (pip) | GPL-3.0 | Segments a hadith into isnad and matn. The registered 100-item blind audit and the precision ≥ 0.90 gate still decide. |
| Reliability (R3) | `krippendorff` (pip) | GPL-3.0 | Krippendorff's alpha for nominal and ordinal data; use scikit-learn `cohen_kappa_score` for kappa. |
| Burrows' Delta (A5, B5) | `faststylometry` (pip) | MIT | Its default tokenizer is English; use the registered Arabic tokenization, function-word list and z-score reference set. |
| "Confirmed quotation" sensitivity (S13, base D07) | KITAB text-reuse data (passim run on OpenITI, on Zenodo) | open | Optional cross-check that a deleted 5-word overlap is a real quotation. The primary rule stays the registered 5-word deletion. |

Do not add a tool that needs the Quran's own analysis to make a decision about a control text, or the reverse (protocol rule 6).
