"""Writes the single-coder classification table and the blind second-coder sheet.

Class A = apparent-motion verb inside a human frame (perception, command, human time, direction).
Class B = unmarked statement about the celestial body itself.
X = excluded by the pre-registered rules (body stands for a person; not the Prophet's words; ambiguous).
"""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ITEMS = [
    # corpus, reference, excerpt, class, marker
    ('quran', 'Q 6:76', 'فلما جن عليه الليل رأى كوكبا قال هذا ربي فلما أفل', 'A', 'perception'),
    ('quran', 'Q 6:77', 'فلما رأى القمر بازغا قال هذا ربي فلما أفل', 'A', 'perception'),
    ('quran', 'Q 6:78', 'فلما رأى الشمس بازغة قال هذا ربي هذا أكبر فلما أفلت', 'A', 'perception'),
    ('quran', 'Q 18:17', 'وترى الشمس إذا طلعت تزاور عن كهفهم ذات اليمين وإذا غربت تقرضهم', 'A', 'perception'),
    ('quran', 'Q 18:86', 'حتى إذا بلغ مغرب الشمس وجدها تغرب في عين حمئة', 'A', 'perception'),
    ('quran', 'Q 18:90', 'حتى إذا بلغ مطلع الشمس وجدها تطلع على قوم', 'A', 'perception'),
    ('quran', 'Q 20:130', 'وسبح بحمد ربك قبل طلوع الشمس وقبل غروبها', 'A', 'command / human time'),
    ('quran', 'Q 50:39', 'وسبح بحمد ربك قبل طلوع الشمس وقبل الغروب', 'A', 'command / human time'),
    ('quran', 'Q 17:78', 'أقم الصلاة لدلوك الشمس إلى غسق الليل', 'A', 'command / human time'),
    ('quran', 'Q 52:49', 'ومن الليل فسبحه وإدبار النجوم', 'A', 'command / human time'),
    ('quran', 'Q 53:1', 'والنجم إذا هوى', 'A', 'not apparent motion: hawa is not afala (settled separately); counted as consistent'),

    ('hadith', 'Bukhari 542 / Muslim 1329', 'فإن استطعتم أن لا تغلبوا على صلاة قبل طلوع الشمس وقبل غروبها فافعلوا', 'A', 'human time'),
    ('hadith', 'Bukhari 566 / Muslim 1270', 'من أدرك من الصبح ركعة قبل أن تطلع الشمس فقد أدرك الصبح', 'A', 'human time'),
    ('hadith', 'Bukhari 545', 'إنما بقاؤكم فيما سلف قبلكم من الأمم كما بين صلاة العصر إلى غروب الشمس', 'A', 'human time'),
    ('hadith', 'Muslim 1815', 'لا صلاة بعد صلاة العصر حتى تغرب الشمس ولا صلاة بعد صلاة الفجر حتى تطلع الشمس', 'A', 'command / human time'),
    ('hadith', 'Bukhari 571 / Muslim 1817', 'لا تحروا بصلاتكم طلوع الشمس ولا غروبها', 'A', 'command'),
    ('hadith', 'Bukhari 3138', 'إذا طلع حاجب الشمس فدعوا الصلاة حتى تبرز… فإنها تطلع بين قرني شيطان', 'A', 'command'),
    ('hadith', 'Muslim 1284', 'ووقت صلاة الصبح من طلوع الفجر ما لم تطلع الشمس فإذا طلعت الشمس فأمسك عن الصلاة', 'A', 'human time'),
    ('hadith', 'Muslim 1822', 'أقصر عن الصلاة حتى تطلع الشمس… فإنها تطلع حين تطلع بين قرني شيطان وحينئذ يسجد لها الكفار', 'A', 'command'),
    ('hadith', 'Bukhari 2598 / Muslim 2219', 'كل سلامى من الناس عليه صدقة كل يوم تطلع فيه الشمس', 'A', 'human time (sensitivity: B)'),
    ('hadith', 'Bukhari 1883', 'إذا أقبل الليل من هاهنا وأدبر النهار من هاهنا وغربت الشمس فقد أفطر الصائم', 'A', 'human time'),
    ('hadith', 'Muslim 1320', 'شغلونا عن الصلاة الوسطى حتى غربت الشمس', 'A', 'human time'),
    ('hadith', 'Muslim 1331', 'لن يلج النار أحد صلى قبل طلوع الشمس وقبل غروبها', 'A', 'human time'),
    ('hadith', 'Muslim 1819', 'ولا صلاة بعدها حتى يطلع الشاهد والشاهد النجم', 'A', 'human time'),
    ('hadith', 'Muslim 6694', 'من تاب قبل أن تطلع الشمس من مغربها تاب الله عليه', 'A', 'human time'),
    ('hadith', 'Muslim 6817', 'يبسط يده بالنهار ليتوب مسيء الليل حتى تطلع الشمس من مغربها', 'A', 'human time'),
    ('hadith', 'Bukhari 4430', 'لا تقوم الساعة حتى تطلع الشمس من مغربها فإذا طلعت ورآها الناس آمنوا أجمعون', 'A', 'perception'),
    ('hadith', 'Muslim 7106', 'إنها لن تقوم حتى ترون قبلها عشر آيات… وطلوع الشمس من مغربها', 'A', 'perception'),
    ('hadith', 'Muslim 2663', 'أيكم يذكر حين طلع القمر وهو مثل شق جفنة', 'A', 'perception'),
    ('hadith', 'Bukhari 6317 / Muslim 6963', 'كما تراءون الكوكب الغارب في الأفق الشرقي والغربي', 'A', 'perception'),
    ('hadith', 'Bukhari 6827', 'الفتنة هاهنا من حيث يطلع قرن الشيطان أو قال قرن الشمس', 'A', 'direction'),
    ('hadith', 'Muslim 96', 'والفخر والخيلاء في الفدادين أهل الوبر قبل مطلع الشمس', 'A', 'direction'),
    ('hadith', 'Muslim 7213', 'بادروا بالأعمال ستا طلوع الشمس من مغربها أو الدخان…', 'A', 'command'),
    ('hadith', 'Muslim 303', 'ثلاث إذا خرجن لا ينفع نفسا إيمانها… طلوع الشمس من مغربها', 'A', 'effect on humans'),
    ('hadith', 'Bukhari 3066, 4596, 7141; Muslim 304, 306', 'إن هذه تجري حتى تنتهي إلى مستقرها تحت العرش… فترجع فتصبح طالعة من مطلعها ثم تجري', 'B', 'unmarked (consistent across 6 narrations)'),
    ('hadith', 'Bukhari 2680 / Muslim 4742', 'خير مما تطلع عليه الشمس وتغرب', 'B', 'unmarked idiom (sensitivity: A)'),
    ('hadith', 'Muslim 1868', 'خير يوم طلعت عليه الشمس يوم الجمعة', 'B', 'unmarked idiom (sensitivity: A)'),
    ('hadith', 'Muslim 7199', 'إن أول الآيات خروجا طلوع الشمس من مغربها', 'B', 'unmarked'),
    ('hadith', 'Muslim 1677', 'وأمارتها أن تطلع الشمس في صبيحة يومها بيضاء لا شعاع لها', 'X', "Companion's words (Ubayy), not the Prophet's"),

    ('jahili', "'Alqama", 'فجالدتهم… وقد حان من شمس النهار غروب', 'A', 'human time'),
    ('jahili', "'Amr ibn Qami'a", 'فأدلج حتى تطلع الشمس قاصدا', 'A', 'human time'),
    ('jahili', "'Antara", 'كم ليلة سرت في البيداء منفردا والليل للغرب قد مالت كواكبه', 'A', 'direction / human time'),
    ('jahili', 'Hatim', 'سبقت طلوع الشمس منها بمرصد', 'A', 'human time'),
    ('jahili', 'Hatim', 'إذا النجم أضحى مغرب الشمس مائلا', 'A', 'direction'),
    ('jahili', 'al-Muhalhil', 'وأبكي والنجوم مطلعات', 'A', 'human time'),
    ('jahili', 'Qays ibn al-Khatim', 'فرأيت مثل الشمس عند طلوعها', 'A', 'perception'),
    ('jahili', 'Salama ibn Jandal', 'إنا إذا غربت شمس أو ارتفعت', 'A', 'human time'),
    ('jahili', 'Tufayl', 'لا يرى النجم طالعا من الليل', 'A', 'perception'),
    ('jahili', 'Tufayl', 'تخال الشمس فيها بعيد طلوعها', 'A', 'perception'),
    ('jahili', "Imru' al-Qays", 'الخير ما طلعت شمس وما غربت', 'B', 'unmarked'),
    ('jahili', 'al-Muhalhil', 'أظلمت شمس النهار فما تريد طلوعا', 'B', 'unmarked'),
    ('jahili', 'al-Nabigha', 'كالشمس يوم طلوعها بالأسعد', 'B', 'simile with the real sun (sensitivity: excluded)'),
    ('jahili', 'al-Nabigha', 'يوما كأيام تبدو كواكبه والشمس طالعة', 'B', 'unmarked (sensitivity: A)'),
    ('jahili', "'Antara", 'أشارت إليها الشمس عند غروبها تقول إذا اسود الدجى فاطلعي بعدي', 'X', 'body personified'),
    ('jahili', "'Antara", 'شمس إذا طلعت سجدت جلالة لجمالها', 'X', 'body stands for a person'),
    ('jahili', 'al-Nabigha', 'فإنك شمس والملوك كواكب إذا طلعت لم يبد منهن كوكب', 'X', 'body stands for a person'),

    ('post_islamic', 'al-Mutanabbi', 'أراقب فيه الشمس أيان تغرب', 'A', 'perception'),
    ('post_islamic', 'al-Sharif al-Radi', 'وأرعى طلوع النجم حتى مغيبه', 'A', 'perception'),
    ('post_islamic', 'al-Sharif al-Radi', 'رد الضوء من مطلع الشمس', 'A', 'direction'),
    ('post_islamic', 'al-Sharif al-Radi', 'يسير أمام النجم عند طلوعه', 'A', 'human time'),
    ('post_islamic', 'al-Mutanabbi', 'تكسب الشمس منك النور طالعة', 'B', 'unmarked'),
    ('post_islamic', 'Nahj al-Balagha', 'وتعقبه الشمس ذات النور في الأفول والكرور', 'B', 'unmarked'),
    ('post_islamic', 'Nahj al-Balagha', 'كمثل نجوم السماء إذا خوى نجم طلع نجم', 'B', 'unmarked'),
    ('post_islamic', 'Nahj al-Balagha', 'ما أنار فجر ساطع وخوى نجم طالع', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'أغنى طلوع الشمس عن أوصافها', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'إذا غربت شمس النهار', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'وقد غور القمر الغارب', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'ما طلع النجم وأورق الشجر', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'وقد ميل الغرب النجوم', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'لو طلع البدر به ما أضا', 'B', 'unmarked'),
    ('post_islamic', 'al-Sharif al-Radi', 'كأن الشمس مال بها غروب', 'B', 'simile with the real sun'),
    ('post_islamic', 'al-Sharif al-Radi', 'يسر خابطه أن يطلع القمر', 'X', 'ambiguous'),
    ('post_islamic', 'al-Sharif al-Radi', 'والبدر مطلع حتى استجاب لقائد الأفل', 'X', 'ambiguous'),
]

if __name__ == '__main__':
    out = ROOT / 'data/classifications/observer_frame.csv'
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['item_id', 'corpus', 'reference', 'arabic_excerpt', 'class', 'marker_or_note'])
        for i, row in enumerate(ITEMS, 1):
            w.writerow([f'OF{i:03d}', *row])

    # Blind sheet: shuffled, corpus and reference hidden, excluded items kept so the coder decides
    rng = random.Random(20261130)
    blind = [(f'OF{i:03d}', r[2]) for i, r in enumerate(ITEMS, 1)]
    rng.shuffle(blind)
    with open(ROOT / 'second_coder/blind_sheet.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['item_id', 'arabic_excerpt', 'your_class (A/B/X)', 'your_note'])
        for iid, text in blind:
            w.writerow([iid, text, '', ''])

    from collections import Counter
    c = Counter((r[0], r[3]) for r in ITEMS)
    for corpus in ('quran', 'hadith', 'jahili', 'post_islamic'):
        a, b = c[(corpus, 'A')], c[(corpus, 'B')]
        print(f'{corpus:13s} A={a:2d} B={b:2d} unmarked share={b / (a + b):.0%}  excluded={c[(corpus, "X")]}')
