# التسجيل المستقل — المرحلة صفر

فهمت أن النسخة ٣.١ مجمدة وأن عملي الآن تسجيل مسبق مستقل فقط.
أتعامل مع H0–H3 دون نتيجة دينية أو بشرية مفروضة.
أفصل إعادة الإنتاج عن التوسع، وعن التحقق المحجوز.
لم أطلع على تسجيل أو نتائج نموذج آخر، ولم أنفذ الاختبارات.
أتوقف بعد هذه الحزمة حتى يصل التسجيل المشترك وبصمته ثم إذن «ابدأ».

**الحالة:** اكتمل تسجيل التصميم المستقل وحساب بصمته؛ توجد فروع غير جاهزة للتنفيذ، موثقة أدناه. لا أدعي اكتمال تثبيت كل مورد خارجي.

عدد الجذور **١٦٤٢**: مستخرج قراءة فنية في المرحلة صفر من جميع وسوم ROOT غير الفارغة في ملف QAC0.4. تحقق الكود من ١١٤ سورة و٦٢٣٦ معرف آية و١٢٨٢١٩ سجل مقطع صرفي و٧٧٤٢٩ معرف كلمة؛ هذه مقاييس سلامة ملف، وليست نتائج تحليلية. تطابق Git blob للمرآة متحقق، لكن لم تُقارن بايتاتها بتنزيل مستقل من الخادم الرسمي. تفاصيل الحصر والجذور في qac_technical_inventory.json.

التسجيل الكامل موجود في preregistration_v1.json، ويشمل الاختبارات كلها، الحقول المطلوبة، قوائم الألفاظ، المصادر، المقامات، العتبات الأصلية والمقترحة، التبديل، إعادة السحب، ترميز الغموض، تقسيم المحاكاة وقيود الاستدلال. ملف SHA256 يحسب على بايتات UTF8 بلا BOM ونهايات LF ومفاتيح مرتبة. الأرقام التصميمية ليست ملاحظات تجريبية.

**D01 — A1 has an unspecified Quran threshold and mixed-control boundary cases.**

Require Quran abstract proportion <=0.02, each named control >0.10 and significant Quran deficit for success; both controls <=0.02 triggers the literal failure condition; mixed cases inconclusive. This is an operational proposal, requiring the shared registration.

**D02 — B1 entropy, lexical variation, internal inconsistency and logical contradiction measure different things.**

Separate endpoints; never combine them into one contradiction score. No inference about النساء 82 from entropy alone.

**D03 — B3 first/last five verses overlap in short surahs; identical passages inflate association.**

Keep literal all-surah reproduction; add registered non-overlap subset n_verses>=10, with token-identical overlaps masked in the sensitivity analysis. Do not allow the literal overlapping result alone to support a strong conclusion.

**D04 — B2 no bounded definition or mechanical complete detector of every story or implicit logical contradiction.**

Automatic candidate extraction plus full verse-by-verse coverage audit and unresolved-event ledger; absence claims apply only to the registered inventory, never all possible contradictions.

**D05 — A1,A2,B4 Fisher treats clustered occurrences as independent; one Quran is not a random sample of divine or human authors.**

Retain Fisher for reproduction, add document/author cluster resampling; restrict generalization to named texts. If insufficient independent clusters, cluster inference is unavailable, not replaced by token bootstrap.

**D06 — B6 is defined after whole-Quran analyses, and short texts may not contain measurable roots, endings or natural descriptions.**

Predefine split, run only a frozen calibration-based signature, isolate held-out metrics technically; otherwise label exploratory. Missing indicator is unevaluable, never pass. Require eligibility and Quran acceptance gates.

**D07 — Fixed five-word overlap deletes common Arabic expressions and can remove unequal amounts by corpus.**

Retain required deletion as primary, log every deleted sentence without calling all overlaps quotations; raw-text and confirmed-quotation-only sensitivity cannot change primary judgment.

**D08 — Hadith schema has no explicit marfu or formal-speech labels; musnad Ahmad incompleteness is documented by its maintainer.**

Extract direct attributed Prophet utterances using a frozen rule and independent blind audit; report coverage relative to available file, not all historical traditions. Block affected tests if attribution or matn boundaries remain unreliable.

**D09 — A7 absence of an explicit test criterion is not proof that a tradition lacks all criteria.**

Use yes/no/unclear for the five named passages only; no extrapolation to whole religions, no statistical p value on five nonrandom excerpts.

**D10 — H1,H2,H3 have no quantitative generative predictions here; distinguishing a text is not identifying its source.**

Report empirical discrimination only; assign no source probabilities and do not claim H3 established by rejection of H0.

**D11 — The exact unified morphology database and external model snapshots must be independently reproducible.**

Propose CAMeL Tools 1.6.0/calima-msa-r13, but block cross-corpus semantic inference until the installed database/model bytes are hashed and the same configuration passes blinded root QC. Model API identities for B6 are not available; B6 remains blocked until frozen in the shared registration.

**D12 — Original requested effect thresholds are incomplete in A3,A6,A7 and the word human-control association equality is not quantified in B3.**

Record explicit operational proposals below, preserving literal original rules separately; any change must be adopted before results in the common registration.

## ما تم التحقق منه وما بقي

ثُبتت commits كاملة للمستودعات الستة، وأسماء ملفات الضوابط وGit blobs من أشجار غير مبتورة. تحقق وجود مقامات الحريري. اختيار نسخة واحدة لكل ديوان بقاعدة ثابتة: completed ثم mARkdown ثم ترتيب اسم الملف؛ هذا يثبت الاختيار، ولا يضمن اكتمال الديوان أو صحة نسبته. لا تُصنَّف كل مادة ذات بادئة0001 بأنها جاهلية صحيحة قبل مراجعة بيانات الشاعر. الجسم الفعلي لمدونات الضبط لم يُنزَّل في هذه المرحلة.

مخطط الحديث المنشور لا يحمل مرْفوع/دعاء/خطبة. القاعدة المقترحة: تضمين القول المباشر المنسوب صراحة للنبي، إزالة الإسناد بحدود موثقة ومراجعة عمياء؛ الأقوال الموقوفة، أفعال الراوي دون قول مباشر، والحدود الملتبسة لا تدخل الكلام النبوي الرسمي. تجميع الروايات بمتن مطابق مطبّع، ثم مرشحات تشابه Jaccard5-gram>=.80، ثم تأكيد يدوي لاتحاد الحدث؛ نسخة معيارية بأقل معرف كتاب/حديث، وحفظ كل المتغيرات. فشل الجودة يمنع الاختبار المتأثر.

لم يُثبت مصدر مبكر للخطب/الرسائل؛ استُبعد علنًا وأثره يضعف ضبط الحقبة. نص فاندايك ومصدر موروني الرسمي متاحان، لكن بايتات النسخة المستخدمة لم تثبت محليا، فتتوقف الفروع المعتمدة عليها. محلل CAMeL موحد مقترح، لكن قاعدة بياناته تحتاج بصمة ومراجعة دقة قبل المقارنة. إصدارات نماذج المحاكاة ومصادر المحاكاة التاريخية غير مثبتة؛ لا تُختلق ولا تُستبدل بعد النتائج.

لم تُنشأ preregistration_shared.json ولا بصمتها، لأنهما يجب أن يكونا الملف الحقيقي الذي يرسله الباحث. ملفات CSV ذات رؤوس فقط هي قوالب غير منفذة؛ الخانات الفارغة ليست أصفار نتائج. run_all.py أداة تحقق من حزمة المرحلة صفر فقط، وليس تنفيذًا متظاهرًا به للمحاور.

## المصادر

- https://corpus.quran.com/download/
- https://github.com/bnjasim/quranic-corpus/blob/74416e4881d79e09713c170c7234226cb1785555/quranic-corpus-morphology-0.4.txt
- https://ebible.org/bible/details.php?id=arb-vd
- https://www.churchofjesuschrist.org/study/scriptures/bofm/moro/10?lang=ara
- https://camel-tools.readthedocs.io/en/latest/api/morphology/analyzer.html

- https://github.com/risan/quran-json/commit/6523a9ad3b73bb7e8cb3a9cdf0ea774b8bab3123
- https://github.com/AhmedBaset/hadith-json/commit/70b83d6d21995bb32f8d7271cd75501be5a922a7
- https://github.com/OpenITI/0025AH/commit/05bfb1cad632ff98d62c925c6a28c0e3b4e67a64
- https://github.com/OpenITI/0425AH/commit/3a3c829e55a1e4fb614aa857e0d85f51d6a9f0ee
- https://github.com/OpenITI/0375AH/commit/16ef2958043f734f4296c596e254846e4a33c3e1
- https://github.com/OpenITI/0525AH/commit/6290621b58e063ed1aa47ffd0a6fc1630191e7cb
