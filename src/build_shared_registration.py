"""Builds preregistrations/preregistration_shared.json (Stage 1, protocol 3.1 item 8) and its SHA-256.
UTF-8 without BOM, LF line endings, sorted keys, indent 2, trailing newline."""
import hashlib, json
from pathlib import Path

D = Path(__file__).resolve().parent.parent / 'preregistrations'
def sha(p): return hashlib.sha256((D / p).read_bytes()).hexdigest()

reg = {
  "registration_id": "preregistration_shared_v1",
  "protocol_version": "3.1",
  "stage": 1,
  "date": "2026-12-01",
  "protocol_file": {"path": "preregistrations/protocol_v3.1.txt", "sha256": sha("protocol_v3.1.txt")},
  "adjudication_authority": "Stage 1 adjudication was delegated by the researcher (Moataz Al-Mekkawy) to the repository maintainer (Claude, main branch) on 2026-12-01 with the instruction to continue without waiting. Every decision below records its source registration. The researcher may veto any decision before any result is reported; a veto is committed as a new file, never by editing this one.",
  "maintainer_independence_note": "The maintainer has seen earlier results of this project and is therefore NOT an executor. Executors are ChatGPT, Claude-instinct (fresh session, outside the project, no memory) and Gemini, each on its own branch.",
  "source_registrations": [
    {"executor": "ChatGPT", "path": "preregistrations/chatgpt/preregistration_v1.json", "sha256": sha("chatgpt/preregistration_v1.json"), "status": "hash verified by independent code"},
    {"executor": "Claude-instinct", "path": "preregistrations/instinct/preregistration_v1.json", "sha256": sha("instinct/preregistration_v1.json"), "status": "hash verified by rerunning the executor's build script"},
    {"executor": "Gemini", "path": "preregistrations/gemini/stage0_response.md", "sha256": None, "status": "no hash (no code tool); used as a design review only"}
  ],
  "base_registration": {
    "path": "preregistrations/chatgpt/preregistration_v1.json",
    "rule": "Every test definition, variable, lexicon, unit of analysis, resampling unit, permutation scheme, cluster rule, ambiguity rule and quality gate in the base applies to ALL executors. Fields marked PROPOSED in the base become binding. Where this file states a decision, the decision overrides the base. Where the base and the protocol text conflict and no decision below resolves it, the protocol text governs."
  },
  "data_freeze": {
    "manifest": {"path": "preregistrations/data_freeze_manifest.json", "sha256": sha("data_freeze_manifest.json")},
    "fetch_script": "scripts/fetch_frozen_corpora.sh",
    "rule": "Before any Stage 2 step every executor downloads the corpora with the fetch script (or equivalent at the same commits) and verifies the SHA-256 of every file listed in the manifest with executed code. Any mismatch: stop and report; do not substitute another edition. Witness choice is the frozen metadata rule written in src/build_freeze_manifest.py."
  },
  "global_rules": {
    "R1_failure_semantics": {
      "source": "protocol rule 12 (governs the protocol's own failure wording); issue missed or only flagged by all three executors",
      "rule": "For each test the five-state verdict is assigned as follows. FAILURE according to the registered criterion is recorded only when (i) the observed effect is in the opposite direction to the prediction or equal to the control, or (ii) a registered counterexample rule is met (for example one confirmed contradiction, 'no link' >= 5%, Quran (B) > 5%, a human corpus inside the Quran's internal spread). When the observed effect is in the predicted direction but the adjusted p >= 0.05 or the 95% CI includes the null value, the verdict is INCONCLUSIVE STATISTICALLY, with the achieved power and the minimum detectable effect reported. The literal protocol phrase that maps p >= 0.05 to failure is reported next to the verdict as 'protocol-literal label' for transparency; it does not set the verdict, because protocol rule 12 forbids reading non-significance as failure.",
      "applies_to": ["A1", "A2", "A4", "A5", "B1a", "B1b", "B2", "B3a", "B3b", "B4", "B5"]
    },
    "R2_weights": "Weights follow the protocol definition exactly. No executor may add a ceiling (for example 'yellow at most') that the protocol does not state.",
    "R3_reliability": "Single scale for all tests: alpha/kappa >= 0.80 valid; 0.67 to < 0.80 provisional; < 0.67 methodologically invalid. Reported before and after adjudication.",
    "R4_second_coder": "The second coder is a different coder (a person or a different model family working only from the blind sheets), never the same model in another session.",
    "R5_executor_isolation": "Executors do not read other executors' branches or results until every executor's final Stage 4 report and its SHA-256 are committed.",
    "R6_multiple_testing": {"F_A": ["A1", "A2", "A4", "A5"], "F_B": ["B1a", "B1b", "B2", "B3a", "B3b", "B4", "B5"], "descriptive": ["A3a", "A3b", "A6a", "A6b", "A6c", "A7", "B1c"], "exploratory_BH": ["B6"], "method": "Holm-Bonferroni within F_A and within F_B; Benjamini-Hochberg for exploratory", "source": "instinct family structure, extended to the base test ids"}
  },
  "decisions": [
    {"id": "S1_morphology_reference", "decision": "Primary Quran morphology: QAC 0.4 mirror bnjasim/quranic-corpus at commit 74416e4881d79e09713c170c7234226cb1785555 (1,642 roots). The modified fork mustafa0x/quran-morphology at 8f38b39 (1,651 roots) is a sensitivity analysis only.", "source": "ChatGPT (primary), instinct (fork); counts re-verified by maintainer"},
    {"id": "S2_unified_analyzer", "decision": "One analyzer for every corpus including the Quran in all cross-corpus comparisons: CAMeL Tools 1.6.0 with calima-msa-r13; installed package and database bytes are hashed before use. QAC is used for the Quran's descriptive inventory and as the accuracy reference. Gate: root precision and recall measured on 200 blind-coded tokens per corpus; if F1 < 0.85 for any corpus, cross-corpus root-based comparisons involving that corpus are 'methodologically invalid' and only within-corpus description is reported.", "source": "all three executors converged; gate value set by the maintainer under delegation"},
    {"id": "S3_hadith_extraction", "decision": "Prophetic speech = direct speech explicitly attributed to the Prophet in Sahih al-Bukhari and Sahih Muslim, after removing the isnad at a documented boundary. Opening formulas include قال رسول الله، قال النبي، عن النبي ... قال، أن رسول الله ... قال، أنه قال (when the antecedent is the Prophet). Mawquf sayings, narrator actions and ambiguous boundaries are excluded. Duplicate matns are grouped by the base rule (normalized identity, then 5-gram Jaccard >= 0.80, then manual event check). Gate: blind audit of 100 extracted items; if precision < 0.90 the dependent tests (A2 hadith arm, A5, B4 hadith arm, B5 hadith arm) are 'not evaluable due to insufficient data'.", "source": "all three executors converged; extra formulas and gate value from maintainer"},
    {"id": "S4_pre_islamic_poetry", "decision": "Diwan folders only, one witness per poet by the frozen metadata rule; 0001Quran and Abu Talib excluded; Mu'allaqa folders excluded as duplicates. The 24 poets with prefix 0001 are the primary control. The six mukhadram poets (Hadira, al-A'sha, Amir ibn al-Tufayl, Amr al-Zubaydi, al-Shammakh, al-Khansa) enter a sensitivity analysis only.", "source": "instinct (mukhadram issue), ChatGPT (witness rule)"},
    {"id": "S5_witnesses", "decision": "Witness files are those listed in the data-freeze manifest (Nahj al-Balagha Shia20200618 mARkdown; al-Radi diwan JK007608; al-Mutanabbi JK007610.completed; al-Hariri JK009202; Ibn al-Muqaffa AdabKabir JK009203 and DurraYatima Hindawi094852947). A second witness may be used only as a labelled post-result sensitivity check."},
    {"id": "S6_early_prose", "decision": "Ibn al-Muqaffa (d. c.139 AH), al-Adab al-Kabir and al-Durra al-Yatima, enter Axis 5 only, labelled 'epistolary prose of a secretary, 2nd century AH; not sermons; not contemporaneous with the Quran'. Kalila wa-Dimna excluded (translation). Letters attributed to Zayd ibn Ali excluded (contested attribution). No 1st-century sermon corpus is registered; the report states this gap.", "source": "instinct proposal accepted in part; ChatGPT's exclusion argument kept for the label"},
    {"id": "S7_translated_texts", "decision": "Van Dyck Arabic Bible (for A7, B2 Gospel and Genesis controls, B3b Psalms control) and the official Arabic Book of Mormon text of Moroni 10:4 are supplied by the researcher as files, hashed and committed to preregistrations/translated_sources/ before use. Until then the dependent arms are 'not evaluable due to insufficient data'; the Quran-internal parts of B2 and B3 proceed."},
    {"id": "S8_axis1_scope_and_order", "decision": "The target remains every Quran root, as the protocol requires. Execution order is random and fixed in advance: roots are processed in ascending SHA-256 of the ASCII string '20261201|' + Buckwalter root. Descriptive inventory covers all 1,642 roots. The inferential set is the roots with >= 5 occurrences in the Quran and >= 5 in the control. Because the order is random, any stopping point is an unbiased random sample: an interim analysis is reported once 150 inferential roots per control are coded, labelled 'interim, coverage x%'; the final verdict uses everything coded, with coverage stated, and the phrase 'complete count' is used only at 100% coverage.", "source": "instinct (batches with coverage), maintainer (random order makes partial coverage unbiased)"},
    {"id": "S9_axis1_blinding_gate", "decision": "Sense coding follows the protocol (meanings extracted from each corpus's own contexts). In addition, for every inferential root a blinded replication is mandatory: the contexts of the Quran and the control for that root are pooled, shuffled with the fixed seed, stripped of source labels and coded again by the same codebook in a separate session. If the direction of the entropy contrast differs between the protocol coding and the blinded replication for the inferential set as a whole, the Axis 1 verdict is 'methodologically invalid'. Recognisability of Quranic wording is acknowledged as a limit of blinding.", "source": "maintainer; issue not raised by any executor"},
    {"id": "S10_A1_success", "decision": "Adopt base D01: success = Quran abstract share <= 0.02, each named control > 0.10 and a Holm-significant Quran deficit; both controls <= 0.02 = failure; every other pattern = inconclusive.", "source": "ChatGPT"},
    {"id": "S11_B3_overlap", "decision": "Adopt base D03: the confirmatory B3b analysis uses surahs with >= 10 verses (no overlap between first five and last five); the all-surah analysis is reported as literal reproduction and cannot support a strong conclusion alone.", "source": "ChatGPT"},
    {"id": "S12_B6", "decision": "B6 is exploratory. The surah split is the base split (deterministic SHA-256 rank of '20261201|surah_id'; development 57, calibration 28, held-out 29), re-derived independently by the maintainer. Historical imitations and the 20 model-generated imitations are supplied by the researcher with model names, versions, prompts and dates, committed to preregistrations/imitation_inputs/ before any B6 measurement; without them B6 is 'not evaluable due to insufficient data'.", "source": "ChatGPT split; instinct and ChatGPT agree on exploratory status"},
    {"id": "S13_quote_filter", "decision": "Protocol rule is primary (delete sentences with >= 5 consecutive Quran-identical words, logged). Sensitivity 1: raw text. Sensitivity 2: deletion that exempts the fixed formulas بسم الله الرحمن الرحيم، الحمد لله رب العالمين، لا إله إلا الله، إنا لله وإنا إليه راجعون. Sensitivities cannot change the verdict.", "source": "Gemini proposal as sensitivity; ChatGPT D07"}
  ],
  "start_rule": "An executor starts Stage 2 only after (1) verifying with executed code that the SHA-256 of this file equals the value published in preregistrations/preregistration_shared.sha256 on the main branch, (2) saving this file unmodified as preregistration_shared.json in its own working files, and (3) receiving the word «ابدأ» from the researcher in its own chat.",
  "outputs_rule": "Each executor commits only to its own branch executor/<name>, under results/<name>/, every file named in protocol rule 14, its execution_state.json after each batch, and its final report with SHA-256."
}

s = json.dumps(reg, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
out = D / "preregistration_shared.json"
out.write_bytes(s.encode("utf-8"))
h = hashlib.sha256(out.read_bytes()).hexdigest()
(D / "preregistration_shared.sha256").write_bytes(f"{h}  preregistration_shared.json\n".encode())
print(h, len(s.encode()))
