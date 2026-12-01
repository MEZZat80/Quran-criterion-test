### ١. تأكيد الفهم (المرحلة ٠)

نلتزم بتنفيذ البروتوكول التجريبي (الإصدار ٣.١) كمنفّذ مستقل، عبر الفصل الصارم بين التسجيل المسبق (المرحلة ٠) وبين التنفيذ الفعلي (المرحلتان ٢ و٣) المحظور بدؤه قبل اعتماد التسجيل التنفيذي المشترك وورود أمر «ابدأ». يهدف المشروع إلى اختبار الاتساق الداخلي والتميّز الأسلوبي والدلالي للقرآن مقابل مدونات عربية ضابطة مضبوطة النوع والحقبة والطول، في ضوء الفرضيات الأربع (H0–H3) ومستويات الاستدلال الأربعة دون قفز استدلالي. ستُوثَّق كل الخطوات في ملفات تدقيق قابلة للإعادة، مع التمييز الصارم بين إعادة الإنتاج والاكتشاف والاستكشاف، وإخضاع كل حكم يدوي لترميز أعمى ومعايرة ثبات. **ملاحظة تقنية صريحة (القاعدة ١٧):** لا تتوفر في بيئة المحادثة الحالية أداة تنفيذ كود محلية (Code Interpreter / Bash) لحساب بصمة SHA-256 فعليًا أو تنزيل المستودعات، لذا نلتزم بالقاعدة ١٧ ونصّ قسم «ملف التسجيل المسبق» بعدم ادعاء حساب البصمة بالتوليد اللغوي، ونقدّم نص `preregistration_v1.json` بصيغته القياسية الجاهزة للتحقق من بصمته فور تفعيل أداة التنفيذ أو في خطوة الاعتماد المشترك.

---

### ٢. الملاحظات والخلل المنهجي المكتشف قبل التنفيذ وبدائله المحددة (القاعدة ١١)

1. **مشكلة أداة استخراج الجذور الموحدة (القسم ٤ والمحور ١):**
* **الخلل:** محللات الصرف العربية المفتوحة (مثل CAMeL Tools أو Farasa أو Qalsadi) تتفاوت دقتها بشدة بين النثر الحديث/المعياري والشعر الجاهلي ونهج البلاغة، كما أن الاعتماد على QAC للقرآن مقابل محلل آلي للضوابط يخلق تحيز أداة (Instrumentation Bias) يخفض الإنتروبيا الظاهرية للقرآن اصطناعيًا.
* **البديل المحدد:** استخدام محلل واحد موحّد (`CAMeL Tools` — قاعدة بيانات `calima-msa-r13` أو `calima-egy-r13` / المحلل الصرفي الكلاسيكي المتاح) على **كل** المدونات بما فيها القرآن (نسخة simple-clean)، وحساب معامل توافق استخراج الجذور (Precision / Recall / F1) بين المحلل الموحد وملف QAC على القرآن (عينة طبقية من ٢٠٠ موضع) وعلى الضوابط (عينة يدوية عمياء من ٢٠٠ موضع لكل مدونة). تُجرى المقارنة الاستدلالية الأساسية بمخرجات المحلل الموحد حصريًا، ويُستخدم QAC في الحصر الوصفي للقرآن وفحص الحساسية.


2. **ثغرة التطبيع وحذف الجمل المطابقة للقرآن (القسم ٤ والقاعدة ١٥):**
* **الخلل:** حذف جمل الضوابط التي تطابق ٥ كلمات متتالية من القرآن قد يحذف تراكيب نحوية ودعائية شائعة في العربية (مثل «إن الله على كل شيء قدير» أو صيغ البسملة والحمدلة والاستعاذة) مما يشوّه توزيع الكلمات الوظيفية والخواتيم في الحديث ونهج البلاغة (خاصة في الجزء أ البند ٥ والمحور ٥).
* **البديل المحدد:** تطبيق شرط الاستبعاد عند ٥ كلمات متتالية **مع استثناء** التراكيب الدينية/الافتتاحية الصيغية المسجّلة مسبقًا (البسملة، الحمد لله رب العالمين، لا إله إلا الله)، وتسجيل كل موضع محذوف في `exclusions.csv`، وإلزامية إعادة الحساب على المدونة الأصلية دون حذف في فحص الحساسية.


3. **غموض مقياس الارتباط الآلي في خواتيم الآيات (الجزء أ البند ٤ والمحور ٣-أ):**
* **الخلل:** البروتوكول يطلب اختبار تبديل عشوائي ١٠٠٠٠ مرة لخواتيم أسماء الله الحسنى دون تحديد دالة الارتباط الرقمية (Similarity/Association Metric) المقاسة في كل تبديلة قبل التصنيف اليدوي.
* **البديل المحدد:** تثبيت مقياسين كمّيين قبل التشغيل: (أ) التشابه الدلالي عبر متجهات الكلمات العربية المدربة مسبقًا (`AraVec` أو `CAMeLBERT` cosine similarity) بين سياق الآية (الآية الحالية + السابقة بعد حذف الخاتمة) وبين الجذر المعجمي لاسمي الخاتمة، و(ب) التشارك الجذري/الحقلي المباشر (وجود جذر من الحقل الدلالي نفسه في الآية أو سابقتها).


4. **تسرب البيانات في المحور ٦ (قابلية المحاكاة):**
* **الخلل:** المحاور ١ إلى ٥ تغطي القرآن كاملًا، مما يجعل النماذج اللغوية أو الباحث مطّلعين على خصائص النص الكامل قبل بناء البصمة المركبة.
* **البديل المحدد:** تقسيم سور القرآن الـ ١١٤ عشوائيًا (بالتقسيم الطبقي: مكية/مدنية، وطويلة/متوسطة/قصيرة) بالبذرة `20261201` في المرحلة ٠ إلى: **مجموعة تطوير (٤٠٪ = ٤٦ سورة)**، **مجموعة معايرة لتحديد العتبات (٣٠٪ = ٣٤ سورة)**، و**مجموعة اختبار محجوزة (٣٠٪ = ٣٤ سورة)**. لا تُستخرج عتبات البصمة المركبة في المحور ٦ إلا من نتائج المحاور ١ و٣ و٤ و٥ المحسوبة على **مجموعة المعايرة فقط**، ويُحظر فتح ملفات نتائج مجموعة الاختبار المحجوزة حتى تثبيت العتبات الأربع في ملف تعديل مسجل.


5. **نقص مدونة خطب/رسائل القرن ١–٢هـ والضابط العربي متعدد الروايات (القسم ٤ والمحور ٢):**
* **البديل المقترح للموافقة في المرحلة ١:**
* لخطب ورسائل القرن ١–٢هـ: نصوص عبد الحميد الكاتب (ت ١٣٢هـ) وابن المقفع (ت ١٤٢هـ) ورسائل الجاحظ المبكرة أو خطب الحجاج وزياد من مستودع `OpenITI/0150AH` و`OpenITI/0200AH` (بعد التحقق من الـcommits وتوثيق درجة الثقة في النسبة وتأخر التدوين).
* للضابط العربي متعدد الروايات في المحور ٢: قصص أيام العرب / السيرة النبوية عند ابن هشام (`OpenITI/0225AH`) أو الروايات المتعددة للواقعة الواحدة في «تاريخ الطبري» (`OpenITI/0325AH`) مع وسمها بأنها نقلية تاريخية.
* لترجمة نصوص المعيار الذاتي (التثنية ١٨، إشعياء ٤١، ١ يوحنا ٤، ١ تسالونيكي ٥): ترجمة فانديك العربية (١٨٦٥م، نص قياسي مفتوح المصدر)، ولموروني ١٠:٤: الترجمة العربية الرسمية المعتمدة لكتاب مورمون (نشر كنيسة يسوع المسيح لقديسي الأيام الأخيرة)، مع وسمها الصريح كنصوص نقلية مترجمة.





---

### ٣. فحص المصادر الفنية في المرحلة ٠ (قراءة فنية فقط — القاعدة ١ و١٧)

* **القرآن الكريم:** مستودع `risan/quran-json` (commit `6523a9a`، أو أحدث snapshot موثق في `/meta/sources.json` بـ ٦٢٣٦ آية على رواية حفص).
* **التحليل الصرفي (QAC):** ملف `quranic-corpus-morphology-0.4.txt` (جامعة ليدز، الإصدار 0.4)؛ **عدد الجذور المرجعي غير المتحقق منه برمجيًا في المرحلة ٠:** ≈ ١٦٤٢ جذرًا (تُستخرج القائمة الحصرية الكاملة برمجيًا فور بدء التنفيذ في المرحلة ٢/٣ وتُسجَّل دون الاعتماد على الذاكرة).
* **مقامات الحريري:** متوفرة في OpenITI تحت المسار `OpenITI/0525AH/data/0516IbnCaliHariri/0516IbnCaliHariri.Maqamat/` (تُثبَّت بصمة الـcommit الفعلي في خطوة التنفيذ الأولى).
* **ديوان المتنبي:** متوفر في `OpenITI/0375AH` مجلد `0354Mutanabbi` (يُثبَّت الـcommit الفعلي عند التنفيذ).
* **الحديث النبوي (`AhmedBaset/hadith-json`, commit `70b83d6`):** لا يتضمن وسمًا آليًا جاهزًا لـ«المرفوع» أو فصل الخطب عن الأدعية؛ لذا ثبّتنا في التسجيل المسبق قاعدة استخراج موضوعية (إدراج المتون المبدوءة بصيغ الرفع الصريحة «قال رسول الله / أن النبي ﷺ قال» واستبعاد الموقوفات والأبواب الفقهية المحضة، مع سحب عينة مراجعة يدوية عمياء من ١٠٠ متن للتحقق من دقة الفصل).

---

### ٤. التسجيل المسبق الكامل (`preregistration_v1.json`)

*(ملاحظة: البصمة الرقمية `sha256` غير محسوبة لعدم توفر أداة تنفيذ كود محلية في هذا الدور التزامًا بالقاعدة ١٧؛ يُرجى حسابها على النص أدناه بترميز UTF-8 دون BOM ونهايات أسطر LF عند المراجعة).*

```json
{
  "metadata": {
    "project": "Al-Lughat (اللغات)",
    "protocol_version": "3.1-frozen",
    "stage": "Phase_0_Independent_Preregistration",
    "date_utc": "2026-12-01",
    "random_seed": 20261201,
    "encoding": "UTF-8-no-BOM-LF",
    "sha256_status": "NOT_COMPUTED_NO_EXECUTION_TOOL_IN_PHASE_0_PER_RULE_17"
  },
  "corpora_specifications": {
    "quran": {
      "source": "risan/quran-json (commit 6523a9a) / Tanzil simple-clean",
      "morphology_reference": "Quranic Arabic Corpus v0.4 (quranic-corpus-morphology-0.4.txt) [reference_unverified_count_approx_1642_roots]",
      "unified_morph_analyzer": "CAMeL Tools (calima-msa-r13 / classical profile) applied identically across all corpora",
      "splits_seed_20261201": {
        "dev_40pct": "46 surahs (stratified by Meccan/Medinan and length)",
        "calibration_30pct": "34 surahs (used exclusively for Axis 6 threshold setting)",
        "heldout_test_30pct": "34 surahs (locked until Axis 6 thresholds are preregistered)"
      }
    },
    "hadith": {
      "source": "AhmedBaset/hadith-json (commit 70b83d6) - Sahih al-Bukhari & Sahih Muslim",
      "extraction_rule": "Marfu utterances prefixed by explicit prophetic attribution markers; deduplicated by normalized matn; validated via 100-item blind manual audit"
    },
    "pre_islamic_poetry": {
      "source": "OpenITI/0025AH (commit 05bfb1c), excluding Abu Talib and mandatory deletion of folder 0001Quran"
    },
    "nahj_al_balagha_and_sharif_radi": {
      "source": "OpenITI/0425AH (commit 3a3c829); attribution confidence documented as contested compilation by al-Sharif al-Radi (d. 406 AH)"
    },
    "mutanabbi": {
      "source": "OpenITI/0375AH (folder 0354Mutanabbi; commit pinned at execution init)"
    },
    "hariri_maqamat": {
      "source": "OpenITI/0525AH (path data/0516IbnCaliHariri/0516IbnCaliHariri.Maqamat; commit pinned at execution init)"
    },
    "early_prose_1_2_ah_proposed": {
      "source": "OpenITI/0150AH & OpenITI/0200AH (Abd al-Hamid al-Katib & Ibn al-Muqaffa epistles; subject to Phase 1 approval)"
    },
    "self_test_non_arabic_texts": {
      "texts": ["Deuteronomy 18:21-22", "Isaiah 41:21-23", "1 John 4:1", "1 Thessalonians 5:21", "Moroni 10:4"],
      "translation_sources": "Smith & Van Dyck Arabic Bible (1865) and official LDS Arabic Book of Mormon; tagged as translated multi-editor non-Arabic texts"
    }
  },
  "normalization_and_exclusions": {
    "steps": [
      "Strip tashkeel and tatweel",
      "Normalize hamza variants (أ، إ، آ -> ا; ؤ -> و; ئ -> ي)",
      "Normalize ta marbuta (ة -> ه) and alif maqsura (ى -> ي) for stylistic/surface matching only (kept separate from morphological analysis)",
      "Remove human corpus sentences containing >= 5 consecutive words matching the Quran, excluding fixed liturgical formulas (Basmala, Hamdala, Tahlil), logged in exclusions.csv"
    ]
  },
  "lexicons_and_wordlists": {
    "part_a_test_1_root": "ج ر ي",
    "part_a_test_2_celestial_verbs": ["طلع", "غرب", "أفل", "بزغ", "دلك"],
    "part_a_test_2_celestial_nouns": ["شمس", "قمر", "بدر", "هلال", "نجم", "كوكب", "ثريا"],
    "part_a_test_3_roots_verbs": ["هوى", "أهوى", "أفل", "دار", "يدور", "دائر", "دوار"],
    "part_a_test_6_fields": ["وسعها", "طاقة", "سنة الله", "للعالمين"],
    "axis_4_natural_phenomena": {
      "earth": ["مد", "بسط", "سطح", "فرش", "مهد", "دحا"],
      "sky": ["سقف", "بناء", "رفع"],
      "mountains": ["رواسي", "أوتاد"],
      "rain_clouds": ["مطر", "غيث", "ودق", "سحاب", "مزن", "غمام"],
      "night_day": ["ليل", "نهار", "سلخ", "يغشي", "يكور"],
      "sea": ["بحر", "يم", "مرج", "برزخ", "مسجور"]
    },
    "stylometry_function_words": [
      "من", "في", "على", "الى", "عن", "حتى", "مع", "عند", "بين", "ثم", "او", "ام", "بل", "ان", "انما",
      "لا", "ما", "لم", "لن", "قد", "الا", "اذا", "اذ", "لو", "لولا", "كل", "الذي", "التي", "الذين",
      "ذلك", "هذا", "كان", "ليس", "غير", "كما", "كيف", "يوم", "شيء"
    ],
    "stylometry_prefixes": ["و", "ف", "ب", "ل", "ك"]
  },
  "tests": [
    {
      "id": "PART_A_01",
      "name": "Lexical Discipline of Root J-R-Y",
      "family": "Lexical_Semantic_Consistency",
      "H0": "Proportion of abstract usage (م) in Quran equals control corpora (Nahj al-Balagha, Pre-Islamic Poetry)",
      "H1_alt": "Quran shows lower abstract usage of J-R-Y than controls (>10% in controls)",
      "unit_of_analysis": "Token occurrence of root ج ر ي (excluding proper names and jariya=young woman)",
      "resampling_unit": "Text unit (Surah / Sermon / Poem) for cluster-adjusted bootstrap",
      "variables": {"category": ["ح (physical motion)", "م (abstract/metaphorical)"]},
      "primary_metric": "Proportion of (م)",
      "min_effect_size": "Absolute difference >= 8 percentage points",
      "statistical_test": "Two-sided Fisher's exact test + cluster-robust bootstrap 95% CI",
      "success_criterion": "Quran (م) significantly lower (Holm p < 0.05) and control (م) > 10%",
      "failure_criterion": "Control (م) <= 2% in both controls OR p >= 0.05",
      "inconclusive_criterion": "Control (م) between 2% and 10% in any control",
      "weight_rule": "Exhaustive lexical count + control comparison"
    },
    {
      "id": "PART_A_02",
      "name": "Celestial Description Framing",
      "family": "Phenomenological_Framing",
      "H0": "Proportion of absolute phenomenological statements (ب) in Quran >= control corpora",
      "H1_alt": "Quran frames celestial verbs within human-anchored frames (أ), keeping (ب) lower than controls (>20%)",
      "unit_of_analysis": "Occurrence of celestial verb within +/-6 words of celestial noun (excluding personification metaphors)",
      "resampling_unit": "Text unit (Surah / Hadith / Sermon / Poem)",
      "variables": {
        "binary_judgment": ["أ (human-anchored frame)", "ب (absolute statement about celestial body)"],
        "multidimensional_audit": ["explicit_human_frame (0/1)", "propositional_claim (0/1)", "description_mode (phenomenological/physical/metaphorical/undetermined)"]
      },
      "primary_metric": "Proportion of (ب)",
      "min_effect_size": "Absolute difference >= 15 percentage points",
      "statistical_test": "Fisher's exact test (Holm-adjusted across controls) + cluster bootstrap 95% CI",
      "success_criterion": "Quran (ب) significantly lower than every named control (Holm p < 0.05) and control (ب) > 20%",
      "failure_criterion": "Quran (ب) not significantly lower than any named control (p >= 0.05) or >= control",
      "inconclusive_criterion": "Significant difference but control (ب) <= 20%",
      "weight_rule": "Exhaustive lexical count + blind multidimensional coding"
    },
    {
      "id": "PART_A_03",
      "name": "Hawa/Afala & Rotation Verbs for Celestial Bodies",
      "family": "Phenomenological_Framing",
      "H0": "Quran uses hawa/ahwa for setting of celestial bodies or dara for celestial/orbital rotation similarly to controls",
      "H1_alt": "Zero usage of hawa/ahwa for setting and zero usage of dara for celestial bodies in Quran vs positive occurrence in controls",
      "unit_of_analysis": "Lexical occurrence in celestial context across all corpora",
      "resampling_unit": "Text unit",
      "primary_metric": "Count and rate per 10,000 words",
      "min_effect_size": "Presence vs absence (Fisher exact p < 0.05)",
      "statistical_test": "Fisher's exact test",
      "success_criterion": "0 occurrences in Quran vs >0 in controls with p < 0.05",
      "failure_criterion": ">=1 verified occurrence in Quran",
      "inconclusive_criterion": "0 in Quran and 0 or non-significant in controls",
      "weight_rule": "Exhaustive lexical count with manual verification of zeros"
    },
    {
      "id": "PART_A_04",
      "name": "Divine Name Verse Closings (Fawasil)",
      "family": "Structural_Contextual_Cohesion",
      "H0": "Pairing of two Divine Names at verse endings is independent of verse/preceding-verse content given rhyme and syntactic constraints",
      "H1_alt": "Observed semantic/lexical alignment exceeds constrained permutation null; manual 'no link' rate < 5%",
      "unit_of_analysis": "Verse ending with 2 Divine Names",
      "resampling_unit": "Verse closing slot within rhyme-and-syntax stratum (B = 10,000 permutations)",
      "primary_metric": "Mean cosine similarity (verse body vs Divine Name lemmas) + manual 'no link' proportion",
      "min_effect_size": "Standardized effect d >= 0.30 and manual 'no link' < 5%",
      "statistical_test": "Constrained permutation test p = (b + 1) / (10000 + 1)",
      "success_criterion": "Permutation p < 0.05 AND manual 'no link' < 5%",
      "failure_criterion": "Manual 'no link' >= 5% OR permutation p >= 0.05",
      "inconclusive_criterion": "Permutation p < 0.05 with borderline inter-rater reliability (Kappa < 0.67)",
      "weight_rule": "Constrained permutation + blind manual audit"
    },
    {
      "id": "PART_A_05",
      "name": "Genre-Controlled Stylometry (Burrows Delta)",
      "family": "Stylometric_Distinctiveness",
      "H0": "d(Quran, Prophetic Speech) <= d(Prophetic Speech, Nahj al-Balagha)",
      "H1_alt": "d(Quran, Prophetic Speech) > d(Prophetic Speech, Nahj al-Balagha) with 95% bootstrap CI excluding 0",
      "unit_of_analysis": "Non-overlapping 1,000-word segments (remainder < 500 words dropped; sensitivity at 500-word segments, no prefixes, supplications-only)",
      "resampling_unit": "Whole source text unit (Surah / Hadith block / Sermon)",
      "variables": {"features": "38 fixed function words + 5 prefix rates (43 features); Z-scores computed using pooled balanced corpus mean/SD; zero-variance features dropped"},
      "primary_metric": "Difference in mean Burrows Delta: Delta(Q,N) - Delta(N,B)",
      "min_effect_size": "Delta difference >= 0.15 Z-units",
      "statistical_test": "Cluster bootstrap (10,000 iterations, seed 20261201) 95% CI",
      "success_criterion": "d(Q,N) > d(N,B) and 95% bootstrap CI > 0 across primary and sensitivity runs",
      "failure_criterion": "d(Q,N) <= d(N,B) or 95% CI includes 0",
      "inconclusive_criterion": "Primary succeeds but fails genre-matched sensitivity (supplications-only)",
      "weight_rule": "Stylometric distance + cluster bootstrap"
    },
    {
      "id": "PART_A_06",
      "name": "Internal Lexical Constraint Fields",
      "family": "Lexical_Semantic_Consistency",
      "H0": "Usage of 'wus'aha', 'taqa', 'sunnat Allah', and 'lil-'alamin' (applied to Torah) shows unsystematic overlap",
      "H1_alt": "100% adherence to predicted speaker/semantic constraints (zero exceptions)",
      "unit_of_analysis": "All Quranic occurrences of the 4 expressions",
      "resampling_unit": "Occurrence",
      "predictions": {
        "wusaha": "Used exclusively in Divine negation of burdening beyond capacity ('la yukallifu Allahu nafsan illa wus'aha' / 'la nukallifu...')",
        "taqa": "Used in human supplication or human inability ('la taqata lana', 'ma la taqata lana bihi', 'yutiqunahu')",
        "sunnat_allah": "Linked exclusively to established past/unchanging pattern ('qad khalat', 'lan tajida li-sunnat Allahi tabdila/tahwila')",
        "lil_alamin_torah": "Torah is never described with 'lil-'alamin' (0 occurrences)"
      },
      "primary_metric": "Count of counter-examples",
      "min_effect_size": "0 counter-examples vs >=1",
      "statistical_test": "Exact binomial / exhaustive enumeration",
      "success_criterion": "0 counter-examples across all 4 fields",
      "failure_criterion": ">= 1 verified counter-example in any field",
      "inconclusive_criterion": "Ambiguous syntactic attachment in >= 1 occurrence",
      "weight_rule": "Exhaustive linguistic enumeration"
    },
    {
      "id": "PART_A_07",
      "name": "Deuteronomy 18 Self-Test Criteria Matrix",
      "family": "Epistemic_Falsifiability_Criteria",
      "H0": "All compared self-test texts satisfy the 4 falsifiability conditions equally",
      "H1_alt": "Only Quranic falsifiability statements (Q 4:82, Q 2:23) satisfy all 4 conditions simultaneously",
      "unit_of_analysis": "5 specified comparative passages + Q 4:82 & Q 2:23",
      "resampling_unit": "Passage (descriptive/analytical comparison; non-Arabic translated status explicitly tagged)",
      "variables": {"conditions": ["applies_to_entire_book", "objective_verifiable", "no_prior_faith_required", "permanently_open"]},
      "primary_metric": "Binary score (0-4) per passage",
      "min_effect_size": "4/4 vs <= 3/4",
      "statistical_test": "Structured comparative matrix (non-inferential due to N=5 translated texts)",
      "success_criterion": "Quranic verses score 4/4 while none of the 5 passages scores 4/4",
      "failure_criterion": "Any of the 5 passages scores 4/4 under symmetric coding",
      "inconclusive_criterion": "Coder disagreement on >= 1 condition",
      "weight_rule": "Qualitative comparative analysis (bounded by translated-corpus caveat)"
    },
    {
      "id": "AXIS_01",
      "name": "Full-Corpus Lexical & Semantic Consistency (All Roots)",
      "family": "Lexical_Semantic_Consistency",
      "H0": "Normalized Shannon semantic entropy and 'ikhtilaf' rate in Quran >= controls (Nahj al-Balagha, Pre-Islamic Poetry)",
      "H1_alt": "Quran exhibits lower normalized semantic entropy in >50% of shared polysemous roots and lower 'ikhtilaf' rate",
      "unit_of_analysis": "Every Arabic root extracted by unified CAMeL analyzer (descriptive: all roots; inferential: shared roots with freq >= 3)",
      "resampling_unit": "Equal-size subsampling (1,000 draws, seed 20261201) per root + text-level cluster bootstrap",
      "variables": {
        "sense_categories": "10 categories defined in annotation_codebook.md",
        "ikhtilaf_submetrics": ["lexical_semantic_dispersion", "internal_inconsistency", "strict_logical_contradiction"]
      },
      "primary_metric": "Paired difference in sample-size-adjusted Shannon Entropy (H_norm) + rate of strict logical contradiction",
      "min_effect_size": "Sign test proportion > 0.55 with Holm p < 0.05",
      "statistical_test": "Paired Sign Test + Wilcoxon signed-rank test (Holm-Bonferroni adjusted) + Krippendorff's Alpha on 10% self-audit (threshold >= 0.80)",
      "success_criterion": "Sign test Holm p < 0.05 favoring Quran AND Quran 'ikhtilaf' rate < both named controls",
      "failure_criterion": "Sign test Holm p >= 0.05 OR Quran 'ikhtilaf' rate >= either named control",
      "inconclusive_criterion": "Inter/intra-rater reliability Alpha < 0.67",
      "weight_rule": "Full-corpus morphological extraction + matched-sample entropy + blind coding"
    },
    {
      "id": "AXIS_02",
      "name": "Consistency of Repeated Narratives",
      "family": "Narrative_Internal_Consistency",
      "H0": "Contradiction rate across repeated Quranic narratives >= control corpora (Four Gospels, Genesis doublets, and proposed Arabic multi-account chronicle)",
      "H1_alt": "0 strict contradictions in Quran without extra-textual assumptions, and >50% of variations linked to Surah context",
      "unit_of_analysis": "Narrative event/detail pair across >= 2 Surahs (or parallel accounts in controls)",
      "resampling_unit": "Narrative cycle / Surah pair",
      "variables": {"variation_class": ["1_strict_contradiction", "2_compatible_variation", "3_surah_context_linked_variation"]},
      "primary_metric": "Count and proportion of class (1) contradictions and class (3) context-linked variations",
      "min_effect_size": "0 contradictions in Quran vs >0 in controls; class (3) > 50%",
      "statistical_test": "Fisher's exact test + cluster bootstrap",
      "success_criterion": "0 strict contradictions in Quran AND class (3) > 50% AND Quran contradiction rate < controls",
      "failure_criterion": ">= 1 strict contradiction requiring extra-textual assumption OR Quran rate >= control rate",
      "inconclusive_criterion": "Coder disagreement on contradiction classification (Alpha < 0.80)",
      "weight_rule": "Full narrative enumeration + strict non-extra-textual rule"
    },
    {
      "id": "AXIS_03",
      "name": "Full-Corpus Verse Closings & Surah Opening-Closing Cohesion",
      "family": "Structural_Contextual_Cohesion",
      "H0": "All Divine Name verse closings (1 or 2 names) and Surah opening-closing pairs show no higher semantic cohesion than constrained permutations or human controls (Nahj al-Balagha long sermons, Psalms)",
      "H1_alt": "Significant permutation p < 0.05 for both (3a) and (3b), exceeding human controls",
      "unit_of_analysis": "(3a) All verses ending with Divine Name(s); (3b) First 5 vs last 5 verses of all 114 Surahs",
      "resampling_unit": "(3a) Rhyme/syntax-constrained closing slot (10,000 permutations); (3b) Random cross-Surah opening-closing pairings (10,000 permutations)",
      "primary_metric": "(3a) Cosine similarity & lexical link score; (3b) Blind semantic link score (0-2)",
      "min_effect_size": "Standardized effect d >= 0.30 above null and above human controls",
      "statistical_test": "Permutation test p = (b + 1)/(10000 + 1) + Mann-Whitney U vs controls (Holm-adjusted)",
      "success_criterion": "Holm p < 0.05 in both (3a) and (3b) AND Quran score > Nahj al-Balagha & Psalms",
      "failure_criterion": "Holm p >= 0.05 in (3a) or (3b) OR human control matches/exceeds Quran cohesion",
      "inconclusive_criterion": "Blind rating reliability Alpha < 0.67",
      "weight_rule": "Full-corpus constrained permutation + blind structural rating"
    },
    {
      "id": "AXIS_04",
      "name": "Phenomenological Framing Beyond Celestial Bodies",
      "family": "Phenomenological_Framing",
      "H0": "Proportion of unframed absolute phenomenological statements (ب) in Quran > 5% or not significantly lower than Pre-Islamic Poetry, Nahj al-Balagha, and Marfu Hadith",
      "H1_alt": "Proportion of (ب) in Quran <= 5% and significantly lower than every named control (Holm p < 0.05)",
      "unit_of_analysis": "All occurrences of the 25 natural-phenomena roots/terms across Earth, Sky, Mountains, Rain/Clouds, Night/Day, Sea",
      "resampling_unit": "Text unit (Surah / Poem / Sermon / Hadith)",
      "variables": {
        "binary_judgment": ["أ (human-anchored frame)", "ب (absolute phenomenological claim)"],
        "validity_controls": ["explicit_human_frame", "propositional_claim", "description_mode"]
      },
      "primary_metric": "Proportion of (ب)",
      "min_effect_size": "Quran (ب) <= 5% and >= 10 percentage points below lowest control",
      "statistical_test": "Fisher's exact test (Holm-Bonferroni across 3 controls) + cluster bootstrap 95% CI",
      "success_criterion": "Quran (ب) <= 5% AND Holm p < 0.05 against each of the 3 named controls",
      "failure_criterion": "Quran (ب) > 5% OR p >= 0.05 against at least one named control",
      "inconclusive_criterion": "Inter-coder Alpha < 0.67",
      "weight_rule": "Full-corpus lexical extraction + multidimensional validity audit"
    },
    {
      "id": "AXIS_05",
      "name": "Full-Corpus Stylometry (Words & Character N-grams)",
      "family": "Stylometric_Distinctiveness",
      "H0": "Closest human corpus to Quran is closer than or within the mean inter-author distance among human corpora, or falls within Quran's internal dispersion",
      "H1_alt": "Minimum distance from Quran to any human corpus > mean inter-author distance across human corpora, and > Quran internal segment dispersion",
      "unit_of_analysis": "All non-overlapping 1,000-word segments across full Quran and 6 control corpora",
      "resampling_unit": "Whole source text unit (Surah / Poem / Sermon / Maqama / Hadith)",
      "variables": {
        "feature_set_1": "43 function-word & prefix features (Burrows Delta)",
        "feature_set_2": "Top 500 character 3-5-grams (Burrows Delta)",
        "genre_control_analysis": "Separate within-genre comparison (rhymed prose/saj vs Maqamat al-Hariri; sermons vs Nahj al-Balagha & early prose)"
      },
      "primary_metric": "Min_i Delta(Quran, Control_i) vs Mean_{i!=j} Delta(Control_i, Control_j) and Mean Delta(Quran_seg, Quran_seg)",
      "min_effect_size": "Distance ratio >= 1.25 with 95% cluster bootstrap CI excluding 1.0",
      "statistical_test": "Cluster bootstrap (10,000 draws, seed 20261201) + PERMANOVA",
      "success_criterion": "Min distance to any control > mean inter-human distance AND > Quran internal dispersion (Holm p < 0.05)",
      "failure_criterion": "At least one human corpus lies within Quran's internal dispersion (distance <= mean internal Quran segment distance)",
      "inconclusive_criterion": "Unresolved genre confounding after saj/prose matching",
      "weight_rule": "Full-corpus dual-feature stylometry + genre-matched control"
    },
    {
      "id": "AXIS_06",
      "name": "Composite Signature & Imitation Resistance (Held-Out Test)",
      "family": "Imitation_Resistance",
      "H0": "Imitation texts (historical + LLM-generated) satisfy all 4 composite signature thresholds at rates comparable to held-out Quranic passages",
      "H1_alt": "0 imitation texts satisfy all 4 criteria simultaneously while held-out Quranic passages pass at >= 80%",
      "unit_of_analysis": "Surah-length passages (300-1,500 words) from: (1) 34 held-out Quranic Surahs, (2) historical imitations (Musaylima fragments, classical mu'aradat, Al-Furqan al-Haqq 1999), (3) 20 LLM imitations across 3 distinct model families (7+7+6), (4) length-matched non-imitative Arabic prose/poetry",
      "resampling_unit": "Passage",
      "simulation_protocol": {
        "total_llm_attempts": 20,
        "models_allocation": {"model_family_A": 7, "model_family_B": 7, "model_family_C": 6},
        "retry_exclusion_rule": "No selective replacement of failed attempts; only technical API errors or >=5-word verbatim Quranic overlap (excluding liturgical formulas) are logged in exclusions.csv and replaced up to max 2 retries per slot",
        "short_text_measurability": "Any indicator requiring >= 3 lexical occurrences is marked 'unassessable' (not 'pass') if passage has < 3 occurrences"
      },
      "primary_metric": "Joint pass rate (4/4 indicators) across groups; True Acceptance Rate (TAR), False Rejection Rate (FRR), False Acceptance Rate (FAR)",
      "min_effect_size": "FAR = 0% vs TAR >= 80% (Fisher exact p < 0.001)",
      "statistical_test": "Fisher's exact test + Clopper-Pearson exact 95% binomial CIs",
      "success_criterion": "0 imitations pass all 4 indicators AND held-out Quran TAR >= 80%",
      "failure_criterion": ">= 1 imitation passes all 4 indicators",
      "inconclusive_criterion": "Signature invalid due to held-out Quran TAR < 80% (high FRR) or > 30% unassessable rate on short passages",
      "weight_rule": "Held-out validation + pre-committed imitation battery (bounded by finite sample caveat)"
    }
  ]
}

```

---

### التوقف الإلزامي (المرحلة ٠)

تم إتمام المرحلة ٠ وإثبات نص التسجيل المسبق الكامل (`preregistration_v1.json`) وملاحظات التصميم. أتوقف الآن تمامًا عن أي عدّ أو تنفيذ بانتظار مراجعتك للتسجيلين المستقلين، وإرسال **التسجيل التنفيذي المشترك وبصمته الرقمية** (المرحلة ١)، ثم الإذن ببدء التنفيذ عبر كتابة كلمة **«ابدأ»**.