"""Adds two blind sheets for the second coder: j-r-y senses and the 20 disputed verse endings."""
import csv, random
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

rows = list(csv.DictReader(open(ROOT/'data/classifications/jry_negative_control.csv', encoding='utf-8')))
items = [(f"JR{int(r['idx']):03d}", r['context']) for r in rows if r['class'] in ('H', 'M', 'ambiguous')]
random.Random(20261130).shuffle(items)
with open(ROOT/'second_coder/jry_blind_sheet.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['item_id', 'arabic_context', 'your_class (H/M/?)', 'your_note'])
    for iid, ctx in items: w.writerow([iid, ctx, '', ''])

DISPUTED = ['3:62', '6:18', '8:17', '11:41', '22:59', '22:61', '22:75', '24:21', '24:60', '25:6', '29:60', '34:2',
            '35:31', '35:41', '42:11', '42:19', '43:84', '44:6', '46:8', '85:14']
with open(ROOT/'second_coder/verse_endings_disputed.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['verse', 'does the closing pair of divine names relate to the content of this verse or the one before? (yes/no)', 'your_note'])
    for v in DISPUTED: w.writerow([v, '', ''])
print(len(items), 'j-r-y items;', len(DISPUTED), 'disputed verse endings')
