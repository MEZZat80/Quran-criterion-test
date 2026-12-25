# MD16 — S2 analyzer artifacts (unblocks ChatGPT) and naming the second coder (2026-12-25)

Decided from the shared registration (decision S2), R4 and MD15 item 7 only. No executor result was read.

## Part 1 — The registered analyzer, verified and hashed

ChatGPT stopped at the dependency preflight (checkpoint 2026-12-01) because `camel_tools` was not
installed. That is an environment gap, not a registration problem. The registered tool and database
were fetched by the maintainer from their official sources and verified:

| Artifact | Official source | SHA-256 |
|---|---|---|
| `camel_tools-1.6.0-py3-none-any.whl` | PyPI, `camel-tools==1.6.0` | `17e51cf959dd2efcce034db610d796fb5e5068061b5bf0bde3c4493d9d426efe` |
| `morphology_db_calima-msa-r13-0.4.0.zip` | github.com/CAMeL-Lab/camel-tools-data, release 2022.03.21 | `fe6531250c5529307627cc63ed56447cbb9968020d6ea3ab867e6ad9af94c738` |
| `morphology.db` (inside the zip) | same | `195bc25a333237a2126470da888d7936b59ed3729f9210e0a4194ba43497dd70` |

The `morphology.db` hash is byte-identical to the one published in the official CAMeL catalogue
(`catalogue-1.6.json`, package `morphology-db-msa-r13`, version 0.4.0, licence GPL v2).
Smoke test (maintainer, Python 3.13): the analyzer loads the database and returns roots
(e.g. مستقر → ق.ر.ر, والشمس → ش.م.س, يعلمون → ع.ل.م). Weak roots are written by the database with `#`
(تجري → ج.ر.#); how roots are matched to QAC stays the executor's registered S2 procedure.

Install (any executor, macOS or Linux):
```
python3 -m venv ct && . ct/bin/activate
pip install camel-tools==1.6.0
curl -L -o r13.zip https://github.com/CAMeL-Lab/camel-tools-data/releases/download/2022.03.21/morphology_db_calima-msa-r13-0.4.0.zip
shasum -a 256 r13.zip          # must equal fe6531...c738
mkdir -p db && cd db && unzip ../r13.zip && shasum -a 256 morphology.db   # must equal 195bc2...dd70
```
Then load it directly: `MorphologyDB('<path>/morphology.db', 'a')`. Record the installed package and
database hashes as S2 requires. **Nothing in S2 changes:** same tool, same database, same 200-token
blind gate, same F1 < 0.85 rule. This MD only names verified bytes.

## Part 2 — The second coder (closes MD15 item 7)

R4 requires a model family different from every executor. Executors are GPT (ChatGPT), Claude
(instinct, claude-2), Gemini and Grok. **Second coder: DeepSeek** (chat model, fresh session, no
memory, no access to this repository). **Fallback if unavailable: Qwen.**
The second coder receives only the blind packs already committed by hash (S9 packs and supplements,
flagged batches per MD9, B2 audit units per MD12–MD14), with the codebook. It never sees keys,
first-coder codes, executor identity or this repository. Unblinding uses the code frozen under MD10.
The researcher may replace the named family with any other non-executor family before the first pack
is sent; that choice is recorded in a later MD.
