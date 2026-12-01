import json, hashlib, sys
P="protocol"; X="executor_proposal"
SEED=20261201
def T(tid, **k):
    k["id"]=tid
    return k
common_missing = {
 "missing_data_rule":"وحدة بلا بيانات كافية تُسجَّل غير قابلة للتقييم ولا تُعوَّض بالتخمين (قاعدة ١٧)؛ لا حذف انتقائي بعد رؤية النتائج.",
 "ambiguous_case_rule":"الحالة الملتبسة تُسجَّل «غير محسوم» في CSV مع السبب، وتبقى في المقام، وتُعاد الحسابات مرة بإدخالها في كل اتجاه كفحص حساسية (لا يغيّر الحكم)."}
CORPORA={
 "quran":{"name":"القرآن (حفص)","source":"risan/quran-json","repo_commit":"6523a9ad3b73bb7e8cb3a9cdf0ea774b8bab3123","file":"data/tanzil/simple-clean.json","file_sha256_declared_by_repo":"c073e908f5ca16978328652d38648e65c15c69f4ea15c5392056c226339eacfa","bytes_declared":1174536,"status":"commit مُتحقَّق من وجوده ومن تطابقه مع المختصر 6523a9a عبر واجهة GitHub؛ لم أنزّل الملف ولم أحسب بصمته في المرحلة ٠ (يُحسب عند التنفيذ ويُطابَق مع البصمة المعلنة)"},
 "quran_morphology":{"name":"التحليل الصرفي للقرآن","source":"mustafa0x/quran-morphology (fork معدَّل من Quranic Arabic Corpus v0.4)","repo_commit":"8f38b39016824284f9ed16ae15069ff9102c4acf","file":"quran-morphology.txt","file_sha256_computed_by_code":"742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f","bytes":6322866,"status":"نُزّل فعلًا وحُسبت بصمته بكود. تنبيه: ليس ملف corpus.quran.com الأصلي حرفيًا (صفحة التنزيل الرسمية تطلب إدخال بريد إلكتروني، ولم أدخل بريدًا). النسخة معدَّلة (تصحيح جذور وألمّات وفصل «ئذ»)، وهذا قرار يحتاج موافقتك (انظر الخلل ٢)."},
 "hadith":{"name":"الحديث (9 كتب)","source":"AhmedBaset/hadith-json","repo_commit":"70b83d6d21995bb32f8d7271cd75501be5a922a7","paths":["db/by_book/the_9_books/bukhari.json","db/by_book/the_9_books/muslim.json","db/by_book/the_9_books/abudawud.json","db/by_book/the_9_books/tirmidhi.json","db/by_book/the_9_books/nasai.json","db/by_book/the_9_books/ibnmajah.json","db/by_book/the_9_books/malik.json","db/by_book/the_9_books/ahmed.json","db/by_book/the_9_books/darimi.json"],"status":"commit والملفات مُتحقَّق من وجودها في شجرة المستودع. الحقول: id, chapterId, bookId, arabic, english{narrator,text}. لا وسم «مرفوع» ولا فصل دعاء/خطبة (مُتحقَّق من README ومن بنية الحقول). لم أنزّل الملفات."},
 "jahili_poetry":{"name":"الشعر الجاهلي","source":"OpenITI/0025AH","repo_commit":"05bfb1cad632ff98d62c925c6a28c0e3b4e67a64","exclude_folders":["data/0001Quran","data/0001AbuTalibCabdManaf"],"one_witness_per_work":True,"use_only":"مجلدات *.Diwan (تُستبعد *.Mucallaqa لأنها مكررة داخل الدواوين)","status":"المستودع والـcommit ومجلد 0001Quran (ثلاث نسخ) مُتحقَّق من وجودهما. المستودع يضم أيضًا مخضرمين (0005Hadira, 0007MaymunIbnQaysAcsha, 0011CamirIbnTufayl, 0021CamrZubaydi, 0022ShammakhIbnDirar, 0024TumadirBinCamrKhansa) فتُعلَّم الحقبة في المانيفست ويُحدَّد قبل التنفيذ هل يُدخلون (انظر الخلل ١٠)."},
 "nahj_balagha":{"name":"نهج البلاغة","source":"OpenITI/0425AH","repo_commit":"3a3c829e55a1e4fb614aa857e0d85f51d6a9f0ee","folder":"data/0406SharifRadi/0406SharifRadi.NahjBalagha","witnesses":["Shia20200618-ara1.mARkdown","Zaydiyya0000009-ara2","Zaydiyya0000212-ara3"],"chosen_witness":"Shia20200618-ara1.mARkdown (الاختيار ملزِم ويُفحص بمقارنة شاهد ثانٍ بعد النتيجة كحساسية)","attribution_note":"جمعه الشريف الرضي (ت 406هـ)؛ نسبة النص إلى علي بن أبي طالب خلافية؛ درجة الثقة في النسبة: متوسطة-منخفضة","status":"مُتحقَّق من وجود المجلد والملفات والـcommit."},
 "radi_diwan":{"name":"ديوان الشريف الرضي","source":"OpenITI/0425AH","repo_commit":"3a3c829e55a1e4fb614aa857e0d85f51d6a9f0ee","folder":"data/0406SharifRadi/0406SharifRadi.Diwan","witnesses":["JK007608-ara1","Masaha003399Vols-ara1","ShamAY0037890-ara1"],"chosen_witness":"JK007608-ara1","status":"مُتحقَّق من وجوده."},
 "mutanabbi":{"name":"ديوان المتنبي","source":"OpenITI/0375AH","repo_commit":"16ef2958043f734f4296c596e254846e4a33c3e1","folder":"data/0354Mutanabbi/0354Mutanabbi.Diwan","witnesses":["JK007610-ara1.completed","ShamAY0037830-ara1"],"chosen_witness":"ShamAY0037830-ara1 (الأطول: 114039 بايت؛ JK007610 مُعلَّم completed ولا يُعرف إن كان الأكمل، يُفحص عند التنفيذ)","status":"الـcommit مُثبَّت الآن (HEAD وقت القراءة) والمجلد مُتحقَّق من وجوده."},
 "hariri_maqamat":{"name":"مقامات الحريري (سجع)","source":"OpenITI/0525AH","repo_commit":"6290621b58e063ed1aa47ffd0a6fc1630191e7cb","folder":"data/0516IbnCaliHariri/0516IbnCaliHariri.Maqamat","witnesses":["JK009202-ara1","ShamAY0033787-ara1","Shamela0026585-ara1"],"chosen_witness":"Shamela0026585-ara1 (الأطول: 527474 بايت)","status":"تصحيح لما قاله البروتوكول: مجلد الحريري والمقامات موجودان فعلًا (مُتحقَّق). (يوجد أيضًا DurratGhawwas وهو غير مطلوب.)"},
 "early_prose_proposal":{"name":"نثر القرنين 1–2هـ (مقترح للموافقة)","candidates":[{"source":"OpenITI/0150AH","repo_commit":"f9a52b5bbc3a65673fc73fb32331e7f33811c480","items":["0139IbnMuqaffac.AdabKabir","0139IbnMuqaffac.DurraYatima"],"caveat":"ابن المقفع (ت ~139هـ) مؤلف كتّاب مترسّل لا خطيب؛ كليلة ودمنة مُستبعد لأنه ترجمة"},{"source":"OpenITI/0125AH","repo_commit":"c8e0444fe90c9bfcc8bd9245b6a255d05d125210","items":["0122ZaydIbnCali.MajmucRasail"],"caveat":"نسبة الرسائل إلى زيد بن علي محل خلاف؛ تُسجَّل درجة الثقة منخفضة"}],"status":"اقتراح فقط، لم يُنزَّل ولم يُحلَّل. لم أجد مصدر خُطب موثّقًا. بدونه تُعلَن الضوابط الزمنية القريبة ناقصة التغطية."},
 "arabic_bible_proposal":{"name":"الترجمة العربية للكتاب المقدس (لاختبار ٧ والمحور ٢ والمحور ٣-ب)","candidate":"Smith-Van Dyck عبر eBible.org (صفحة التفاصيل id=arbvd ردّت 200؛ رابط التنزيل المباشر الذي جرّبته أعاد 404 فلم أجد ملف التنزيل بعد)","status":"مقترح غير مُثبَّت. لا نص ولا commit ولا بصمة. يحتاج موافقتك وتثبيت الصيغة الدقيقة."}
}
named_controls_A = ["نهج البلاغة (OpenITI/0425AH witness Shia20200618)","الشعر الجاهلي (OpenITI/0025AH، دواوين فقط)","المتنبي","الشريف الرضي"]
def stat_common(i):
    return {"seed":SEED,"seed_note":"بذرة الاختبار = 20261201 كما في البروتوكول، وتُشتق منها بذرة فرعية ثابتة لكل مهمة: random.Random(20261201*1000+test_index)","test_index":i}
tests=[]
tests.append(T("A1_JRY_lexical_discipline",part="A",stable_id=1,research_question="هل الجذر «جري» منضبط معجميًا في القرآن (معنى حسي) مقارنة بالضوابط؟",
 H0="نسبة المعنى المجرد (م) في القرآن لا تقل عنها في الضابط",H1="نسبة (م) في الضابط أعلى منها في القرآن",
 unit_of_analysis="موضع الجذر (للتصنيف) والوحدة المجمَّعة للتحليل المجمَّع: السورة/القصيدة/الخطبة",
 variables={"outcome":"حسي (ح) / مجرد (م)","exclusions":"«جارية» بمعنى فتاة والأسماء (تُحدَّد قائمتها في annotation_codebook.md قبل التصنيف)"},
 inclusion_exclusion={"root":"ج ر ي","corpora":["القرآن","نهج البلاغة","الشعر الجاهلي"],"exclusion":"المعنى «فتاة» والأسماء"},
 extraction_algorithm="الاستخراج بالجذر من التحليل الصرفي للقرآن، وللضوابط بأداة موحدة (انظر خلل ٢)، ثم مراجعة يدوية لعينة لكل ضابط؛ كل المواضع تُصنَّف.",
 primary_metric="نسبة (م) في كل مدونة",secondary_metrics=["حجم التأثير (فرق نسب، OR)","فترة الثقة 95%","تحليل مجمَّع يراعي التجمع بالسورة/المؤلف"],
 expected_direction="م(ضابط) > م(قرآن)",min_effect={"value":"فرق مطلق ≥ 8 نقاط مئوية بين (م) في الضابط و(م) في القرآن","provenance":X},
 statistical_test="Fisher exact (إعادة الإنتاج) + اختبار تبديل للوحدات المجمَّعة (تحليل التجمع)",
 success_criterion={"text":"(م) في الضابط > 10% (حرفيًا من البروتوكول). تفسيري: المطلوب تحققه في كلا الضابطين؛ يحتاج موافقتك.","provenance":P,"interpretation":X},
 failure_criterion={"text":"(م) ≤ 2% في الضابطين","provenance":P},
 inconclusive_criterion={"text":"(م) بين 2% و10% في أي ضابط","provenance":P},
 weight_rule="🟡 إذا نجح؛ لا 🟢 دون حصر كامل وتغطية موثقة",
 resampling_unit="السورة/القصيدة/الخطبة كاملة",multiple_testing={"family":"F_A","method":"Holm-Bonferroni","alpha":0.05},
 **common_missing,**stat_common(1)))
tests.append(T("A2_celestial_description_frame",part="A",stable_id=2,research_question="هل يُوصف الأجرام في القرآن بإطار إنساني (أ) أكثر من خبر مطلق (ب)؟",
 H0="نسبة (ب) في القرآن لا تقل دالًا عن الضابط",H1="نسبة (ب) في الضابط > 20% وفي القرآن أقل دالًا",
 unit_of_analysis="موضع: فعل ظاهرة ضمن ±6 كلمات من اسم جرم",
 variables={"lexicon_verbs":["طلع","غرب","أفل","بزغ","دلك","وكل صيغها"],"lexicon_bodies":["شمس","قمر","بدر","هلال","نجم","كوكب","ثريا"],
 "binary":"(أ) إطار إنساني معلَّم / (ب) خبر مطلق","extra_variables":["وجود إطار إنساني صريح","وجود قضية خبرية عن الظاهرة","طبيعة الوصف: ظاهري/فيزيائي/مجازي/غير محسوم"],"extra_variables_role":"فحص صلاحية فقط؛ التصنيف الثنائي هو معيار الحكم"},
 inclusion_exclusion={"exclude":"الاستعارة التي يكون فيها الجرم شخصًا","hadith":"الصحيحان (البخاري ومسلم): الكلام النبوي المرفوع فقط، والمتن الواحد مرة واحدة (قاعدة الاستخراج في خلل ٣)"},
 extraction_algorithm="بحث بالجذر/الصيغ على كل المدونات بنافذة ±6 كلمات بعد التطبيع الموحد؛ قائمة الصيغ المنتجة تُحفظ في CSV.",
 primary_metric="نسبة (ب)",secondary_metrics=["الأبعاد الثلاثة","OR وفترة الثقة"],expected_direction="ب(ضابط) > ب(قرآن)",
 min_effect={"value":"فرق مطلق ≥ 10 نقاط مئوية","provenance":X},
 statistical_test="Fisher exact لكل ضابط + تحليل مجمَّع بالسورة/المؤلف",
 success_criterion={"text":"(ب) في الضابط > 20%، ولا يقل القرآن دالًا","provenance":P,"gap_fill":"النجاح: (ب)>20% في كل ضابط مسمى وFisher مصحح p<0.05 لكل منها (اقتراحي؛ انظر خلل ٥)","gap_fill_provenance":X},
 failure_criterion={"text":"Fisher p ≥ 0.05 مع أي ضابط محدد مسبقًا، أو نسبة (ب) في القرآن تساوي أو تفوق نسبته في الضابط","provenance":P},
 inconclusive_criterion={"text":"بين النجاح والفشل","provenance":P},weight_rule="يُحدَّد بعد ضبط الأبعاد الثلاثة؛ لا 🟢 دون حصر",
 named_controls=named_controls_A+["الكلام النبوي (الصحيحان)"],resampling_unit="السورة/القصيدة/الخطبة",multiple_testing={"family":"F_A","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(2)))
tests.append(T("A3_hawa_afala_and_rotation",part="A",stable_id=3,research_question="هل يُستعمل «هوى/أهوى» لجرم بمعنى الغروب؟ وهل يوصف جرم/فلك بـ«دار/يدور/دائر/دوّار»؟",
 H0="لا فرق في الاستعمال بين القرآن والضوابط",H1="القرآن لا يستعمل الجذرين لهذين الغرضين (تنبؤ وصفي)",unit_of_analysis="موضع",variables={"roots":["هوي","دور"],"words":["هوى","أهوى","دار","يدور","دائر","دوّار"]},
 inclusion_exclusion={"corpora":"كل المدونات المسماة"},extraction_algorithm="حصر كل مواضع الجذرين ثم تصنيف يدوي: جرم/فلك أم لا.",primary_metric="عدد المواضع التي تطابق الاستعمال المسؤول عنه",secondary_metrics=["قائمة المواضع كاملة"],
 expected_direction="تنبؤ: صفر في القرآن (وصفي بلا اختبار استدلالي)",min_effect={"value":"لا ينطبق (حصر وصفي)","provenance":X},statistical_test="وصفي + فاصل ثقة Clopper-Pearson عند كل صفر",
 success_criterion={"text":"لا توجد مواضع مخالفة في القرآن بعد مراجعة عينة يدوية لأي صفر","provenance":X,"gap":"البروتوكول لا يضع معيار نجاح/فشل لهذا الاختبار؛ المعيار اقتراحي"},failure_criterion={"text":"وجود موضع واحد على الأقل يطابق الاستعمال المنفي","provenance":X},
 inconclusive_criterion={"text":"مواضع غير محسومة دلاليًا بعد المراجعة","provenance":X},weight_rule="لا يتجاوز 🟡 (حصر وصفي بلا ضابط إحصائي)",resampling_unit="لا يوجد",multiple_testing={"family":"descriptive","note":"خارج Holm"},**common_missing,**stat_common(3)))
tests.append(T("A4_divine_name_endings",part="A",stable_id=4,research_question="هل يرتبط الخاتم بأسماء الله بمضمون الآية أو التي قبلها أكثر من الصدفة؟",
 H0="الارتباط في الآيات الحقيقية = الارتباط بعد التبديل",H1="الارتباط الحقيقي أعلى من التبديل",unit_of_analysis="آية تنتهي باسمين من أسماء الله (A4)؛ واحد أو اثنان في المحور ٣-أ",
 variables={"permutation":"تبديل الخواتيم مع تثبيت الفاصلة (القافية)، والحفاظ على عدد الأسماء وتكرار كل اسم وطول الآية ونوع الخطاب والبنية النحوية","B":10000,"p_formula":"p=(b+1)/(B+1)","manual_codes":["رابط واضح","صيغة تعريف","رابط محتاج استنتاج","لا رابط"]},
 inclusion_exclusion={"only":"الآيات التي تنتهي باسمين من أسماء الله"},extraction_algorithm="استخراج الآيات بخاتمة من قائمة أسماء الله ثابتة تُحفظ في الملف؛ بدائل التبديل غير السليمة نحويًا تُرفض بقاعدة فحص معلنة.",
 primary_metric="مقياس ارتباط يُثبَّت قبل التنفيذ (اقتراحي): تقاطع جذور الخاتم مع جذور الآية والآية السابقة",
 secondary_metrics=["نسبة «لا رابط» (يدوي، عميان)","عدد التبديلات الصالحة فعليًا"],expected_direction="الارتباط الحقيقي > متوسط التبديل",min_effect={"value":"d ≥ 0.2 على توزيع التبديل","provenance":X},
 statistical_test="اختبار تبديل B=10000 مع p=(b+1)/(B+1)",success_criterion={"text":"p<0.05 بعد Holm مع «لا رابط» < 5%","provenance":X,"gap":"البروتوكول يعرّف الفشل فقط (لا رابط ≥ 5%)"},
 failure_criterion={"text":"«لا رابط» ≥ 5%","provenance":P},inconclusive_criterion={"text":"p<0.05 لكن عدد التبديلات الصالحة قليل، أو الاتفاق مع المصنف الثاني < 0.67","provenance":X},
 weight_rule="🟡 على الأكثر إذا تحقق",resampling_unit="الآية (مع بقاء السورة مجمّعة في فحص الحساسية)",multiple_testing={"family":"F_A","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(4)))
tests.append(T("A5_style_after_genre",part="A",stable_id=5,research_question="هل القرآن أبعد أسلوبًا عن الكلام النبوي من بُعد الكلام النبوي عن نهج البلاغة؟",
 H0="d(Q,N) ≤ d(N,B)",H1="d(Q,N) > d(N,B)",unit_of_analysis="مقطع 1000 كلمة غير متداخل (وحدة إعادة السحب: السورة/الخطبة كاملة)",
 variables={"corpora":{"Q":"القرآن","N":"الكلام النبوي الرسمي: الأدعية والخطب المرفوعة من الصحيحين بعد حذف الاقتباسات القرآنية","B":"نهج البلاغة"},"features":"40 كلمة وظيفية من الملحق + معدلات السوابق و/ف/ب/ل/ك","delta":"Burrows' Delta"},
 inclusion_exclusion={"excluded_words":["الضمائر","النداء (اللهم، رب، ربنا)","لفظ الجلالة"],"last_segment":"المقطع الأخير الناقص (<1000 كلمة) يُستبعد ويُسجَّل في exclusions.csv"},
 extraction_algorithm="تقسيم الكلمات بفاصل مسافات بعد التطبيع الموحد؛ السوابق المتصلة بقاعدة معلنة (إزالة و/ف/ب/ل/ك من أول الكلمة فقط عندما يبقى الجذع ≥ 2 حرف) مع الحساب بدون سوابق للحساسية؛ التكرارات النسبية لكل 1000 كلمة؛ Z-score بمتوسط وانحراف معياري محسوبين على المدونات الثلاث معًا فقط؛ أي متغير عديم التباين يُحذف؛ bootstrap على السور/الخطب بإعادة السحب B=10000.",
 primary_metric="D = d(Q,N) − d(N,B) على مقاطع 1000",secondary_metrics=["إعادة بمقاطع 500","بدون السوابق","الأدعية فقط"],expected_direction="D > 0",min_effect={"value":"D ≥ 0.1 وحدة Delta","provenance":X},
 statistical_test="bootstrap طبقي بالوحدة الكاملة، فاصل ثقة 95%",success_criterion={"text":"D>0 وفاصل ثقة bootstrap 95% لا يحوي الصفر","provenance":P},failure_criterion={"text":"فاصل الثقة يحوي الصفر أو D≤0","provenance":X,"gap":"البروتوكول يحدد الفرضية فقط"},
 inconclusive_criterion={"text":"عدد مقاطع N أقل من 10 أو اختلاف الإشارة بين 1000 و500","provenance":X},weight_rule="لا 🟢؛ الأسلوب وحده لا يقرر",resampling_unit="السورة/الخطبة/القصيدة كاملة",multiple_testing={"family":"F_A","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(5)))
tests.append(T("A6_inner_fields",part="A",stable_id=6,research_question="حقول: «وُسعها»/«طاقة» (المتكلم والسياق)، «سنة الله» (ارتباطها بالماضي)، «للعالمين» (هل وُصفت بها التوراة؟)",
 H0="لا فرق بين الاستعمال القرآني والتنبؤ",H1="تنبؤ مسجل لكل حقل (انظر predictions)",unit_of_analysis="موضع",
 predictions={"وسعها/طاقة":{"prediction":"وُسع في تكليف تشريعي، طاقة في عجز أو مشقة","failure":"تداخل الاستعمالين في موضع واحد على الأقل بلا سبب سياقي","provenance":X},
 "سنة الله":{"prediction":"ترتبط بإجراء ماضٍ أو معتاد","failure":"موضع يُشير إلى مستقبل غير مرتبط بسابق","provenance":X},
 "للعالمين":{"prediction":"لم توصف التوراة بها في القرآن","failure":"وصف التوراة بها","provenance":X}},
 variables={"words":["وسعها","وسع","طاقة","سنة الله","للعالمين"]},inclusion_exclusion={"all":"كل المواضع"},extraction_algorithm="حصر نصي بالجذر والصيغة ثم قراءة السياق",
 primary_metric="عدد المخالفات للتنبؤ المسجل",secondary_metrics=["قائمة المواضع كاملة"],expected_direction="لا مخالفات",min_effect={"value":"لا ينطبق","provenance":X},statistical_test="وصفي",
 success_criterion={"text":"لا مخالفة لأي تنبؤ مسجل","provenance":X},failure_criterion={"text":"مخالفة واحدة مؤكدة لأي تنبؤ","provenance":X},inconclusive_criterion={"text":"مواضع غير محسومة","provenance":X},
 weight_rule="لا يتجاوز 🟡 (حصر وصفي)",resampling_unit="لا يوجد",multiple_testing={"family":"descriptive"},**common_missing,**stat_common(6)))
tests.append(T("A7_deut18_criterion",part="A",stable_id=7,research_question="هل نصوص معيار الاختبار الذاتي تستوفي أربعة شروط مقابل ما ادّعاه القرآن؟",
 H0="لا تمييز",H1="القرآن يستوفي الشروط الأربعة أكثر من النصوص المقارنة",unit_of_analysis="نص",
 variables={"texts":["التثنية 18:21–22","إشعياء 41:21–23","موروني 10:4","1 يوحنا 4:1","1 تسالونيكي 5:21"],"conditions":["على الكتاب كله؟","موضوعي؟","بلا إيمان مسبق؟","مفتوح دائمًا؟"],"rule":"لا تُضاف نصوص من الذاكرة؛ أي اقتراح يُقدَّم بمصدر موثق للموافقة"},
 inclusion_exclusion={"source":"الترجمة العربية المعتمدة (غير مُثبَّتة؛ انظر arabic_bible_proposal؛ نص موروني العربي لم أجد له مصدرًا بعد)"},extraction_algorithm="قراءة يدوية مُرمَّزة مع تسجيل سبب كل حكم ونسخة عمياء",
 primary_metric="عدد الشروط المستوفاة من 4 لكل نص",secondary_metrics=["سبب كل حكم"],expected_direction="لا حكم مسبق",min_effect={"value":"لا ينطبق","provenance":X},statistical_test="وصفي",
 success_criterion={"text":"غير محدد في البروتوكول؛ يُسجَّل الجدول فقط","provenance":X},failure_criterion={"text":"غير محدد في البروتوكول","provenance":X},inconclusive_criterion={"text":"تعذر تثبيت الترجمة أو نص موروني العربي → غير قابل للتقييم","provenance":X},
 weight_rule="لا وزن إيجابيًا؛ وصفي",resampling_unit="لا يوجد",multiple_testing={"family":"descriptive"},**common_missing,**stat_common(7)))
tests.append(T("B1_lexical_semantic_consistency",part="B",axis=1,research_question="هل تشتت دلالات الجذور في القرآن أقل منه في الضوابط؟ هل الاختلاف بتعريف النساء 82 أقل؟ هل الاختيار المعجمي منضبط؟",
 H0="التشتت الدلالي (Shannon) في القرآن ≥ الضابط",H1="أقل في أغلب الجذور المشتركة",unit_of_analysis="جذر (لتقدير التشتت) وموضع (للتصنيف)",
 variables={"entropy":"Shannon خام + مصحَّح لحجم العينة بسحوب متكررة (B=1000) عند أحجام متساوية","difference_indicators":["تباين معجمي/دلالي","عدم اتساق داخلي","تناقض منطقي بين قضيتين"],"lexical_choice_pairs":["أفل/هوى","وُسع/طاقة","نجم/شهاب"],"codebook":"annotation_codebook.md قبل أي تصنيف","coverage_plan":"كل الجذور (1651 جذرًا، عدد مستخرج قراءة فنية في المرحلة ٠ من الملف الصرفي المثبَّت) على دفعات قابلة للاستئناف تُحفظ بعد كل دفعة"},
 inclusion_exclusion={"inferential_roots":"الجذور المشتركة التي يسمح عدد مواضعها بتقدير التشتت (حد أدنى مقترح: ≥ 5 مواضع في كل من القرآن والضابط)","descriptive_only":"أحادية الورود وما دون الحد"},
 extraction_algorithm="الجذور من الملف الصرفي المثبَّت للقرآن ومن أداة صرفية موحدة للضوابط (غير مسماة؛ انظر خلل ٢)؛ تصنيف المعاني من سياقات كل مدونة وحدها ثم توحيد أسماء الفئات.",
 primary_metric="فرق الإنتروبيا المصححة (قرآن − ضابط) لكل جذر مشترك",secondary_metrics=["معدل الاختلاف لكل مدونة","انضباط أزواج الألفاظ","Alpha/Kappa على عينة 10%"],expected_direction="H(قرآن) < H(ضابط)",min_effect={"value":"فرق وسيط ≥ 0.1 بت","provenance":X},
 statistical_test="Sign test على الجذور المشتركة + Wilcoxon signed-rank ثانويًا + permutation مجمَّع بالسورة",
 success_criterion={"text":"تشتت القرآن أقل في أغلب الجذور، و«الاختلاف» أقل، والأزواج منضبطة (مع p<0.05 بعد Holm)","provenance":P},
 failure_criterion={"text":"Sign test لا يُظهر قرآنًا أقل تشتتًا (p≥0.05 بعد التصحيح)، أو معدل الاختلاف في القرآن ≥ أي ضابط مسمى","provenance":P},inconclusive_criterion={"text":"اتفاق 0.67–0.80 → مؤقت؛ <0.67 → غير صالح منهجيًا","provenance":P},
 reliability_thresholds={"valid":">= 0.80","provisional":"0.67 to <0.80","unreliable":"< 0.67","provenance":P},
 named_controls=["نهج البلاغة","الشعر الجاهلي"],weight_rule="🟡 على الأكثر عند اكتمال الحصر والاتفاق ≥ 0.80",resampling_unit="السورة/القصيدة/الخطبة (لا الموضع)",multiple_testing={"family":"F_B","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(8)))
tests.append(T("B2_repeated_stories",part="B",axis=2,research_question="هل القصص المتكررة في القرآن خالية من التناقض بالتعريف الصارم؟",H0="نسبة التناقض في القرآن ≥ الضابط",H1="صفر تناقض ونسبة (٣) > 50% من الفروق",
 unit_of_analysis="فرق وقائعي بين روايتين",variables={"categories":["تناقض","تنوع متوافق","تنوع مرتبط بسياق السورة"],"fact_fields":["من","ماذا","العدد","الترتيب","المكان","القائل"],"contradiction_definition":"الموضوع والزمان والظروف والاعتبار نفسها وامتناع الصدق معًا، ولا يرتفع إلا بقضية لا ينص عليها أي نص من النصوص المقارنة نفسها"},
 inclusion_exclusion={"stories":"كل قصة وردت في سورتين أو أكثر؛ القائمة تُستخرج آليًا قبل القراءة","controls":["الأناجيل الأربعة (روايات متوازية)","مزدوجات سفر التكوين"],"control_caveat":"نقلية غير عربية متعددة المحررين والمترجمين؛ لا حكم بها وحدها"},
 extraction_algorithm="كشف آلي للقصص المتكررة بأسماء الأعلام ثم تدقيق يدوي؛ استخراج القضايا ثم تصنيف الفروق",primary_metric="عدد التناقضات الصارمة ونسبتها",secondary_metrics=["نسبة (٣)","اتفاق مع مصنف ثانٍ"],expected_direction="0 تناقض",
 min_effect={"value":"لا ينطبق","provenance":X},statistical_test="Fisher exact على نسبة التناقض + Clopper-Pearson عند الصفر",success_criterion={"text":"صفر تناقض ونسبة (٣) > 50%","provenance":P},
 failure_criterion={"text":"تناقض واحد لا يرتفع إلا بافتراض خارجي، أو نسبة التناقض في القرآن ليست أقل من الضابط","provenance":P},inconclusive_criterion={"text":"ضابط غير كافٍ أو اتفاق < 0.67","provenance":X},
 weight_rule="🟡/🟠 مع الضابط المترجَم؛ ليس 🟢",resampling_unit="القصة",multiple_testing={"family":"F_B","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(9)))
tests.append(T("B3_context_and_endings",part="B",axis=3,research_question="(أ) ارتباط خواتيم الأسماء الإلهية بمضمون الآية؛ (ب) ارتباط أول 5 آيات بآخر 5 في كل سورة",
 H0="لا ارتباط فوق الصدفة",H1="ارتباط أعلى من التبديل",unit_of_analysis="(أ) آية؛ (ب) سورة (114)",variables={"A":"نفس A4 بكل ضوابطه على كل الخواتيم","B":{"rating":"0..2 رابط معنوي بلا معرفة اسم السورة قدر الإمكان","permutation":"أزواج بداية/نهاية من سور مختلفة، B=10000"}},
 inclusion_exclusion={"short_surahs":"السور القصيرة جدًا تُقارن كاملة","controls":["خطب نهج البلاغة الطويلة","اللوازم والخواتيم في المزامير (نص نقلي مترجم، موسوم)"]},
 extraction_algorithm="كما في A4 للجزء (أ)؛ للجزء (ب) استخراج النصوص آليًا وتصنيف يدوي مخلوط بلا أسماء",primary_metric="متوسط درجة الرابط (ب) وارتباط (أ)",secondary_metrics=["الضابط البشري"],expected_direction="الحقيقي > التبديل",min_effect={"value":"d ≥ 0.2","provenance":X},
 statistical_test="Permutation B=10000، p=(b+1)/(B+1)",success_criterion={"text":"p<0.05 بعد Holm في (أ) و(ب)، ولا يحقق الضابط البشري نفس القوة","provenance":X},failure_criterion={"text":"p≥0.05 في (أ) أو (ب)، أو الضابط البشري يحقق نفس قوة الارتباط","provenance":P},inconclusive_criterion={"text":"إن تعذر إخفاء القرآن عن المصنِّف (نموذج لغوي) يُسجَّل الجزء (ب) غير صالح منهجيًا","provenance":X},
 weight_rule="🟠 على الأكثر للجزء (ب) بسبب العمى",resampling_unit="السورة / الآية",multiple_testing={"family":"F_B","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(10)))
tests.append(T("B4_description_frame_beyond_bodies",part="B",axis=4,research_question="هل الوصف الطبيعي القرآني بلغة المظهر مُعلَّم بإطار إنساني (أ) أم خبر مطلق (ب)؟",H0="(ب) في القرآن ≥ 5% أو لا يختلف دالًا عن ضابط",H1="(ب) ≤ 5% وأقل من كل ضابط",
 unit_of_analysis="موضع",variables={"phenomena_lexicon":{"الأرض":["مدّ","بسط","سطح","فرش","مهد","دحا"],"السماء":["سقف","بناء","رفع"],"الجبال":["رواسي","أوتاد"],"أخرى":["المطر","السحاب","الليل","النهار","البحر"]},"extra_variables":["وجود إطار إنساني صريح","وجود قضية خبرية عن الظاهرة","طبيعة الوصف"],"extra_role":"فحص صلاحية فقط"},
 inclusion_exclusion={"controls_named":["الشعر الجاهلي","نهج البلاغة","الكلام النبوي"]},extraction_algorithm="قائمة الألفاظ تُحفظ في الملف وتُستخرج آليًا ثم تُصنَّف يدويًا بنفس الدليل",primary_metric="نسبة (ب)",secondary_metrics=["الأبعاد الثلاثة"],expected_direction="(ب) ≤ 5% وأقل من الضوابط",
 min_effect={"value":"فرق مطلق ≥ 10 نقاط","provenance":X},statistical_test="Fisher exact + تحليل مجمَّع",success_criterion={"text":"(ب) في القرآن ≤ 5% وأقل من كل ضابط (Fisher p<0.05)","provenance":P},failure_criterion={"text":"(ب) > 5% أو لا يختلف دالًا عن ضابط واحد على الأقل","provenance":P},
 inconclusive_criterion={"text":"موضع غير محسوم > 15% من المواضع أو ضابط بعدد مواضع قليل","provenance":X},weight_rule="🟡 على الأكثر",resampling_unit="السورة/النص كاملًا",multiple_testing={"family":"F_B","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(11)))
tests.append(T("B5_style_full_text",part="B",axis=5,research_question="هل أقرب مدونة بشرية للقرآن أبعد عنه من متوسط المسافة بين أي مدونتين بشريتين؟",H0="أقرب مدونة داخل التشتت الداخلي للقرآن",H1="أقرب مدونة أبعد من متوسط المسافة بين المدونتين",
 unit_of_analysis="مقطع 1000 كلمة غير متداخل",variables={"metrics":["Delta على الكلمات الوظيفية","n-grams حرفية 3–5 بنفس المسافة"],"genre_control":"تحليل إضافي يضبط النوع (شعر/نثر/سجع) والموضوع وطول المقطع","corpora":["القرآن","الشعر الجاهلي","الكلام النبوي المرفوع","نثر القرنين 1–2هـ (إن اعتُمد)","نهج البلاغة","مقامات الحريري","المتنبي"]},
 inclusion_exclusion={"note":"كل ضوابط A5 تنطبق"},extraction_algorithm="كما في A5 + n-grams حرفية على النص المطبَّع",primary_metric="المسافة النسبية: أقرب مدونة بشرية للقرآن / متوسط مسافات المدونات البشرية المختلفة المؤلف",secondary_metrics=["Ward للتصوير فقط"],expected_direction="النسبة > 1",
 min_effect={"value":"نسبة ≥ 1.2","provenance":X},statistical_test="bootstrap بالوحدة الكاملة B=10000 + permutation على تسميات المدونات",success_criterion={"text":"أقرب مدونة بشرية أبعد من متوسط المسافة بين مدونتين بشريتين (فاصل ثقة 95% لا يحوي 1)","provenance":P},
 failure_criterion={"text":"مدونة بشرية واحدة على الأقل مسافتها ≤ متوسط المسافة بين مقاطع القرآن","provenance":P},inconclusive_criterion={"text":"المقاييس تختلف في الإشارة، أو مدونة بأقل من 10 مقاطع","provenance":X},weight_rule="لا 🟢؛ الأسلوب وحده ليس دليل استحالة",resampling_unit="السورة/القصيدة/الخطبة",multiple_testing={"family":"F_B","method":"Holm-Bonferroni","alpha":0.05},**common_missing,**stat_common(12)))
tests.append(T("B6_simulability",part="B",axis=6,status_proposed="exploratory_unless_separation_guaranteed",research_question="هل تحاكي نصوص مقلَّدة بصمة المؤشرات الأربعة؟",H0="توجد محاكاة تستوفي الأربعة",H1="لا محاكاة تستوفيها بينما يستوفيها القرآن بنسبة محددة",
 unit_of_analysis="سورة أو مقطع قصير",variables={"datasets":{"development":"30% من سور القرآن بالتجزئة الطبقية بالبذرة الثابتة","calibration":"30%","held_out":"40%","assignment":"قائمة السور في كل مجموعة تُثبَّت في الملف التنفيذي المشترك"},"fingerprint":"4 مؤشرات بعتبات رقمية تُثبَّت على المعايرة فقط","simulations":{"historical":["مسيلمة (المصدر غير محدد)","نصوص المعارضة","الفرقان الحق 1999 (المصدر غير مثبت)"],"llm_generated":{"texts":20,"models":3,"tool_note":"لا أستطيع تشغيل نموذجين آخرين من هنا؛ يلزم أن يوفّر الباحث النصوص. لم أتحقق من توفر ذلك."},"retries":"لا استبدال للمحاولات الفاشلة؛ تُسجَّل كلها","exclusion":"حذف نص فيه 5 كلمات متتالية مطابقة للقرآن"}},
 inclusion_exclusion={"short_text_measurability":"أي مؤشر لا يُقاس على نص قصير يُسجَّل غير قابل للتقييم ولا يُحتسب نجاحًا"},extraction_algorithm="كما في المحاور ١ و٣ و٤ و٥ على مجموعة المعايرة فقط",
 primary_metric="معدل قبول المقاطع القرآنية المحجوزة (TPR) ومعدل قبول المحاكاة (FPR)",secondary_metrics=["قبول خاطئ","رفض خاطئ"],expected_direction="TPR ≥ حد مسجل (مقترح 0.7) وFPR = 0",min_effect={"value":"TPR ≥ 0.70 (اقتراحي)","provenance":X},
 statistical_test="وصفي بفاصل Wilson",success_criterion={"text":"لا محاكاة تستوفي الأربعة معًا على المحجوزة والقرآن ≥ النسبة المسجلة","provenance":P},failure_criterion={"text":"محاكاة واحدة تستوفي الأربعة معًا","provenance":P},
 inconclusive_criterion={"text":"البصمة ترفض المقاطع القرآنية المحجوزة بمعدل مرتفع → غير صالح","provenance":P},weight_rule="استكشافي ما لم يُضمن الفصل التقني",resampling_unit="السورة",multiple_testing={"family":"exploratory","method":"Benjamini-Hochberg","alpha":0.10},
 leakage_statement="الفصل التقني غير مضمون: المحاور ١-٥ تغطي القرآن كاملًا قبل المحور ٦ ونفس النموذج ينفّذ الكل. حسب نص البروتوكول نفسه: إذا تعذر ضمان الفصل يُصنَّف الاختبار استكشافيًا. أسجّله مبدئيًا استكشافيًا، والقرار لك.",**common_missing,**stat_common(13)))
prereg={
 "protocol_version":"3.1","protocol_title":"مشروع اللغات","preregistration_id":"preregistration_v1","executor":"Claude (Anthropic)","stage":0,
 "seed":SEED,"encoding":"UTF-8 بلا BOM، LF، مفاتيح مرتّبة","hash_algorithm":"SHA-256",
 "normalization_unified":{"steps":["إزالة التشكيل","توحيد الهمزات (أ إ آ ٱ → ا)","التاء المربوطة → ه","الألف المقصورة → ي"],"same_code_for_all_corpora":True,"note":"تطبيع أسلوبي منفصل عن التحليل الصرفي والدلالي؛ الحساب الأساسي على المعالَج ثم حساسية على الأصلي (قاعدة ١٥)","provenance":P},
 "quote_filter":{"rule":"حذف الجمل التي فيها 5 كلمات متتالية أو أكثر مطابقة للقرآن من المدونات البشرية (التطابق وحده لا يثبت الاقتباس؛ يُسجَّل في exclusions.csv ويُحسب أثره)","provenance":P},
 "families":{"F_A":["A1","A2","A4","A5"],"F_B":["B1","B2","B3","B4","B5"],"exploratory":["B6"],"descriptive_outside_correction":["A3","A6","A7"],"note":"التقسيم اقتراحي ويحتاج موافقتك","provenance":X},
 "corpora":CORPORA,
 "quran_reference_counts":{"distinct_roots":{"value":1651,"label":"مستخرج قراءة فنية في المرحلة ٠","method":"عدّ قيم ROOT المختلفة في ملف quran-morphology.txt في commit 8f38b39016824284f9ed16ae15069ff9102c4acf (بصمة الملف 742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f)","caveat":"عدّ آلي بلا مراجعة يدوية؛ يتأثر بقرارات الفورك (تصحيح الجذور)"},"morphology_segments":{"value":130030,"label":"مستخرج قراءة فنية في المرحلة ٠"},"distinct_word_positions":{"value":77429,"label":"مستخرج قراءة فنية في المرحلة ٠","caveat":"قد يختلف عن 77430 المتداول للقرآن؛ سبب الاختلاف غير مفحوص"},"verses_hafs":{"value":6236,"label":"مرجعي غير متحقق منه (من README المستودع، لم أعدّه)"}},
 "reliability":{"alpha_kappa_valid":0.80,"provisional":0.67,"sample_fraction":0.10,"provenance":P},
 "labels_five_state":["نجاح وفق المعيار المسجّل","فشل وفق المعيار المسجّل","غير حاسم إحصائيًا","غير قابل للتقييم بسبب نقص البيانات","غير صالح منهجيًا بسبب ضعف القياس أو التصنيف"],
 "multiple_testing_default":{"confirmatory":"Holm-Bonferroni","exploratory":"Benjamini-Hochberg","report":["p خام","p مصحح","حجم التأثير","فترة ثقة 95%"],"provenance":P},
 "tests":tests,
 "limits_of_stage0":["لم أصنف ولم أقس أي نص تحليليًا","لم أنزّل نص القرآن ولا الحديث ولا مدونات OpenITI (تحققت من وجودها عبر واجهة GitHub فقط)","نزّلت ملف الصرف فقط لتثبيته وعدّ الجذور"],
 "open_for_user_decision":["اعتماد fork الصرف أو الحصول على v0.4 الأصلي","أداة صرفية موحدة","تثبيت B6 استكشافيًا","مصدر القرنين 1-2 والترجمة العربية للكتاب المقدس","أسماء الملفات الجديدة (preregistration_shared.json، execution_state.json)"]
}
s=json.dumps(prereg,ensure_ascii=False,sort_keys=True,indent=2)+"\n"
open("preregistration_v1.json","w",encoding="utf-8",newline="\n").write(s)
h=hashlib.sha256(open("preregistration_v1.json","rb").read()).hexdigest()
open("preregistration.sha256","w",encoding="utf-8",newline="\n").write(h+"  preregistration_v1.json\n")
print(h, len(s))
