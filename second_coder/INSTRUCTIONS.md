# Instructions for the independent second coder

Thank you for helping. Your independent judgment is what makes this study checkable.

**Before you start:** do not open the `data/` folder or read the paper's results. Work only from `blind_sheet.csv`.

## The task

Each row is a short Arabic excerpt containing a verb of apparent celestial motion (rising, setting, waning, emerging) near a celestial body. For each row, fill `your_class` with one letter:

- **A, marked frame.** The rising or setting is tied to a human: someone perceives it (رأى، ترى، وجد، نظر، تراءى، يذكر), a command or prohibition is given to people, it marks a time for a human act (prayer, fasting, travel, fighting, repentance), or it gives a direction from the earth (قبل مطلع الشمس).
- **B, unmarked statement.** The rising or setting is stated as a plain fact about the body itself, with no such human marker. A simile whose comparison is the real sun or moon counts as B unless a human marker is present.
- **X, exclude.** The "sun", "moon" or "star" stands for a person (a beloved, a king, someone mourned), or the excerpt is too ambiguous to judge.

Add a short note when a row is hard. Judge each row on its own; do not try to guess where it comes from.

## Returning your work

Open an issue in this repository titled "Second coder results" and attach your completed `blind_sheet.csv`, or send it to the author. Your agreement with the first coder will be reported as Cohen's kappa, whatever it shows, and you will be credited unless you prefer otherwise.

## Two further sheets

**`jry_blind_sheet.csv`** — each row is a short Arabic context containing a word from the root ج ر ي. Mark:
- **H** if the thing that "runs" is a physical body really moving (water, tears, blood, horses, ships, wind, the sun);
- **M** if the sense is abstract (destiny, time, a ruling, speech, "جرى مجرى", events "running" upon someone);
- **?** if you cannot tell.

**`verse_endings_disputed.csv`** — twenty Quranic verses that end with a pair of divine names (for example عزيز حكيم). Read each verse and the verse before it in any standard mushaf, then answer **yes** if the closing names relate to the content, **no** if you see no link. These are the cases the first coder judged hardest; a skeptical reading of them is welcome.
