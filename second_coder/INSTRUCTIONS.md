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
