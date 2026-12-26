# Civil Engineering Humanizer

A general-purpose civil-engineering writing Skill for use with a wide range of large language models and AI agents. It can be loaded through a host platform’s native Skill mechanism or its custom-instruction and file-context features. It rewrites and drafts Chinese or English professional text in the working voice of a practising engineer or researcher, removing AI-style boilerplate while keeping facts, figures, standards, modality, and citations intact.

English | [Simplified Chinese](README.zh-CN.md)

Version 1.0.0 · Rule set 1.0.0 · Checked 2026-12-26

## Why this skill exists

Ask a general-purpose model for a geotechnical conclusion, a monitoring brief, or a paper abstract, and the result often sounds like this:

> In today's rapidly developing era, as urban underground-space development continues, excavation dewatering plays a vital role. ... Monitoring should be strengthened to ensure construction safety. In conclusion, a scientifically sound and rational dewatering scheme has important engineering value.

The grammar is fine. What is missing is engineering accountability: no mechanism, no controlling condition, no measured value, no consequence, and no action a site team could carry out. The same problem appears in English as era openers, "it is worth noting", "strictly comply with relevant codes and standards", and "paves the way for" endings.

This repository packages the practical writing conventions of experienced civil engineers and researchers into a general-purpose Skill that is not tied to a particular model, agent, or development platform:

- **A writing standard** built on judgement, condition, evidence, consequence, and action, with strict fact-integrity rules.
- **Reference material** for Chinese and English AI-isms, terminology, 11 genre playbooks with common-error guidance, standards routing, and 15 paired before/after cases.
- **A deterministic linter** that flags the surface patterns so the model and the user can check a draft consistently.
- **Validation, evaluation, and packaging tools** with a unit test suite and GitHub Actions CI.

The skill does not promise "100% human" text, is not an AI-detector evasion tool, and does not claim detector scores. It targets the specificity, reasoning, and register that senior engineers and journal reviewers judge. See [docs/EFFECT.md](docs/EFFECT.md) for the full evaluation discussion, including what the bundled numbers do and do not show.

## What you get

| Component | Location | Purpose |
| --- | --- | --- |
| Skill entry point | `civil-engineering-humanizer/SKILL.md` | Frontmatter, core standard, fact-integrity rules, workflow, modes, hard rules, output contract |
| Style references | `references/style-rules-zh.md`, `style-rules-en.md` | AI-ism diagnosis, bad-to-good patterns, do-not-overcorrect guidance |
| Terminology | `references/terminology-zh.md`, `terminology-en.md` | Standard terms, site shorthand, false friends, units, abbreviations |
| Genre playbooks | `references/genres-zh.md`, `genres-en.md` | 11 genres from technical Q&A and monitoring briefs to abstracts, patents, software docs, and news, plus common-error guidance |
| Paired examples | `references/examples-zh.md`, `examples-en.md` | 11 Chinese and 4 English before/after cases |
| Standards routing | `references/standards.md` | Designations and edition notes checked on 2026-12-26, with verification caveats |
| Research notes | `references/sources.md` | Papers, author guidance, standards portals, patent and news sources behind the rules |
| Rule set | `references/style_rules.json` | 48 Chinese and 42 English rule entries plus structural thresholds |
| Linter | `scripts/style_lint.py` | Standard-library-only Python 3.10+ heuristic checker with text, Markdown, and JSON output |
| Skill validator | `tools/validate_skill.py` | Checks frontmatter, naming, line limits, file routing, rule schema, and script compilation |
| Example evaluator | `tools/evaluate_examples.py` | Runs the linter on all paired examples and aggregates metrics |
| Packager | `tools/package_skill.py` | Builds a deterministic zip containing only the skill folder |
| Tests and CI | `tests/`, `.github/workflows/ci.yml` | 62 unit tests and a Python 3.10/3.12/3.13 workflow |

## Repository layout

```text
.
├── civil-engineering-humanizer/          # self-contained general-purpose Skill folder for compatible model and agent platforms
│   ├── SKILL.md
│   ├── references/
│   │   ├── examples-en.md
│   │   ├── examples-zh.md
│   │   ├── genres-en.md
│   │   ├── genres-zh.md
│   │   ├── sources.md
│   │   ├── standards.md
│   │   ├── style-rules-en.md
│   │   ├── style-rules-zh.md
│   │   ├── style_rules.json
│   │   ├── terminology-en.md
│   │   └── terminology-zh.md
│   └── scripts/
│       └── style_lint.py
├── docs/
│   ├── EFFECT.md
│   └── EFFECT.zh-CN.md
├── evaluation/
│   └── report.json
├── tools/
│   ├── evaluate_examples.py
│   ├── package_skill.py
│   └── validate_skill.py
├── tests/
│   ├── support.py
│   ├── test_skill_package.py
│   ├── test_style_lint.py
│   └── test_tools.py
├── .github/workflows/ci.yml
├── .gitignore
├── LICENSE
├── README.md
└── README.zh-CN.md
```

Keep `README.md` and the other repository files outside `civil-engineering-humanizer/`. The skill folder must contain only `SKILL.md`, `references/`, and `scripts/`.

## Requirements

- A large-language-model or AI-agent platform that can load Skills or custom instruction packages. This Skill is not tied to a particular model or platform. On platforms without native Skill support, load `SKILL.md` and the required reference files through the platform’s supported file, context, or custom-instruction mechanism.
- Python 3.10 or newer for the bundled linter and tools. Everything uses the standard library; there are no third-party dependencies and no API keys.
- No network access is needed at runtime.

## Installation

If the host platform supports project-level and user-level Skills, choose the scope that suits your use. Import the entire `civil-engineering-humanizer` folder into the Skill directory specified by the host platform, keeping the folder name as `civil-engineering-humanizer`. Directory locations and import procedures vary by platform, so replace the directory variables in the examples below with the actual paths provided by your host. On platforms without a native Skill directory, load `SKILL.md` and its supporting references through custom instructions, a knowledge base, or the platform’s file-context feature.

### Project-level install

From the cloned repository root. Replace `<PROJECT_SKILL_DIR>` with the Skill directory specified by the host platform for the current project.

PowerShell:

```powershell
$SkillDir = "<PROJECT_SKILL_DIR>"
New-Item -ItemType Directory -Force $SkillDir | Out-Null
Copy-Item -Recurse -Force .\civil-engineering-humanizer $SkillDir
```

Git Bash, macOS, or Linux:

```bash
SKILL_DIR="<PROJECT_SKILL_DIR>"
mkdir -p "$SKILL_DIR"
cp -R civil-engineering-humanizer "$SKILL_DIR/"
```

### User-level install

Replace `<USER_SKILL_DIR>` with the Skill directory specified by the host platform for the current user.

PowerShell:

```powershell
$SkillDir = "<USER_SKILL_DIR>"
New-Item -ItemType Directory -Force $SkillDir | Out-Null
Copy-Item -Recurse -Force .\civil-engineering-humanizer $SkillDir
```

Git Bash, macOS, or Linux:

```bash
SKILL_DIR="<USER_SKILL_DIR>"
mkdir -p "$SKILL_DIR"
cp -R civil-engineering-humanizer "$SKILL_DIR/"
```

To upgrade, replace the existing folder in the host platform’s Skill directory with the new copy. Back up local edits before removing or renaming the old folder so stale reference files do not remain. Verify that `civil-engineering-humanizer/SKILL.md` exists directly under the designated Skill directory and that the folder has not been nested twice.

### Activate and verify

After importing the folder, refresh, enable, or reload the Skill using the procedure provided by the host platform. If the platform offers a Skill list, confirm that `civil-engineering-humanizer` appears there.

If it does not appear, check the required import path and folder structure, then follow the platform’s instructions to reload the Skill or restart the host application. You can also create a zip with `python tools/package_skill.py` and upload or extract `dist/civil-engineering-humanizer.zip` using the host platform’s supported import method. Make sure the imported folder directly contains `SKILL.md`, `references/`, and `scripts/`.

## Using the skill

To invoke the Skill explicitly, select or call `civil-engineering-humanizer` in the host platform and specify the mode and language. For example:

```text
Call civil-engineering-humanizer in rewrite mode, using zh as the output language.

[Paste the draft, notes, data, or review request here]
```

Both mode and language can be omitted. The default mode is `rewrite`; the default language follows the source text. Invocation syntax varies by platform. If the host supports slash commands or shortcuts, use the form specified by that platform. The Skill may also be triggered by a natural-language request that matches its description.

### Common calls

| Goal | Command | What to send | What comes back |
| --- | --- | --- | --- |
| Polish an existing Chinese text | Call `civil-engineering-humanizer` in `rewrite` mode with language `zh` | Paste the draft and any facts that must be kept | Final text only, with placeholders inline and at most three `To verify:` items if needed |
| Diagnose a weak English draft | Call `civil-engineering-humanizer` in `diagnose` mode with language `en` | Paste the draft | Issues grouped by dimension, quoted phrases, concrete fixes, top five priorities, and one or two rewritten sentences |
| Draft from notes | Call `civil-engineering-humanizer` in `compose` mode with language `zh` | Paste notes, data, or calculation results | A new draft in the requested genre, with placeholders for missing facts and at most three critical questions or assumptions after it |
| Review before submission | Call `civil-engineering-humanizer` in `review` mode with language `en` | Paste the draft and state the target venue or code | Issues ordered by severity, fact and code risks separated from style, with quotes and fixes; no compliance certification |
| Natural trigger | Plain request | "Revise this excavation monitoring brief in a tone suitable for direct issue by the chief engineer. Do not change the figures, monitoring-point IDs, or conclusions: ..." | Same rewrite contract when the skill is selected automatically |

### Modes

| Mode | Behaviour | Output contract |
| --- | --- | --- |
| `rewrite` (default) | Preserves meaning, scope, technical claims, and usually structure. Restructures when structure causes the problem. Adds reasoning only where the source supports it. | Final text only. No preamble such as "Here is the rewritten version." Placeholders stay inline. Optional `To verify:` list of at most three items. |
| `diagnose` | Explains what is wrong before rewriting. Groups issues as template language, vague evidence, missing conditions, terminology, structure, and genre fit. | Issue groups with quoted phrases and fixes, top five priorities, one or two rewritten sentences, and linter counts if the linter was run. No full rewrite unless asked. |
| `compose` | Drafts a new text from the supplied facts using the genre playbook. | Draft in the requested format, placeholders where facts are missing, and at most three critical questions or assumptions separated from the draft. |
| `review` | Reviews as a senior engineer or journal reviewer, checking facts and traceability first, then technical logic, modality, clarity, and style. | Severity-ordered issues, each with a quote or location and a fix; fact and code risks separated from style; never certifies compliance or safety. |

### Arguments in detail

- **Language `zh` / `en`**: forces the output language. Without it, the skill rewrites in the dominant source language and keeps key terms in the other language where useful. A mixed Chinese-English draft is rewritten in its dominant prose language.
- **Missing facts**: the skill uses the corresponding localized placeholder in Chinese or `[TBD: ...]` in English instead of inventing a value. It asks at most three critical questions, and only when the answer changes the conclusion or makes the draft unusable.
- **Standards and figures**: every supplied number, unit, level, chainage, standard number, and uncertainty is preserved. Clause numbers, editions, and numeric limits are not stated from memory; if an edition is uncertain, the text includes a localized note equivalent to "verify current edition".
- **Evidence types**: code requirements, calculation results, field measurements, engineering judgement, and items requiring verification remain distinct. Modal distinctions equivalent to shall/shall not, should/should not, may, can, and might are preserved without being strengthened or weakened.
- **Fact integrity**: the skill never invents project data, tests, clauses, citations, quotations, or personal site experience, and never claims to have visited, tested, or calculated something it did not.

## Before and after at a glance

The full showcases and per-case analysis are in [docs/EFFECT.md](docs/EFFECT.md) (Chinese-language version: [docs/EFFECT.zh-CN.md](docs/EFFECT.zh-CN.md)). These short excerpts come from cases `zh-01` and `en-01`.

**English translation of Chinese case `zh-01` (technical Q&A on dewatering and adjacent-building settlement)**

Before:

> In today's rapidly developing era, as urban underground-space development continues, excavation dewatering plays a vital role. Dewatering may cause settlement of adjacent buildings as a result of several interacting factors. First, dewatering lowers the groundwater table; second, it increases the effective stress in the soil; finally, the soil consolidates and settles. Effective measures should therefore be adopted, and monitoring should be strengthened to ensure construction safety and significantly reduce impacts on adjacent buildings. In conclusion, a scientifically sound and rational dewatering scheme has important engineering value.

After (first paragraph, then the closing paragraph):

> Dewatering-induced settlement of adjacent buildings is primarily caused by an increase in effective stress in the soil and subsequent compression as the groundwater level falls. The effects are most pronounced when dewatering wells are close to buildings, the cutoff wall is not closed, or drawdown is too rapid. Under the effective stress principle, each 1 m decrease in groundwater level increases the effective stress in soil below the original groundwater table by approximately 10 kPa. Sands are less compressible and respond quickly; cohesive soils are more compressible, and settlement lags behind groundwater-level changes and may continue after pumping stops.
>
> ...
>
> If settlement has already occurred, first suspend or reduce pumping. Establish the relationship between the depth and thickness of the compressible layer and the groundwater drawdown, then determine whether recharge or grouting is warranted. Do not draw conclusions based solely on crack width.

**English (`en-01`, technical Q&A on excavation dewatering)**

Before:

> In today's rapidly evolving landscape, deep excavations play a pivotal role in urban development. In recent years, groundwater control during deep excavation has attracted increasing attention. It is worth noting that settlement of adjacent buildings is caused by various factors, and effective measures should be taken to ensure structural safety. Specifically, dewatering lowers the groundwater table, which leads to consolidation of the soil. Moreover, the increase in effective stress causes settlement of the surrounding ground. Therefore, it is crucial to strictly comply with relevant codes and standards. In conclusion, a holistic approach is needed to mitigate the risks and ensure the safety of adjacent buildings.

After (second paragraph):

> For a building on spread footings near the excavation, three controls matter. A cutoff wall that penetrates a low-permeability stratum limits the drawdown radius. If a full cutoff is not feasible, recharge wells between the excavation and the building can hold the water level near its original elevation. Pumping in stages and limiting the rate of drawdown reduces the peak hydraulic gradient and gives monitoring time to respond.

Both pairs are illustrative: the project data are fictional, and the translated Chinese case cites GB 50497-2019 for the cumulative-and-rate monitoring requirement without inventing a clause number. What changes is not sentence length alone. The rewrite replaces importance claims with mechanism, named objects, conditions, quantities, and actions.

## How the skill works

The skill follows six steps internally and returns only the product required by the mode:

1. **Classify the task**: mode, language, genre, reader, length, and format.
2. **Lock the facts**: extract entities, values, units, dates, locations, standards, citations, and existing placeholders; mark what is measured, calculated, specified, assumed, or judged.
3. **Diagnose silently**: lexical AI-isms, structure, epistemic quality, specificity, terminology, and genre fit, loading only the references needed.
4. **Rewrite with expert moves**: lead with the answer or judgement for Q&A and briefs; build cause → mechanism → observable → consequence → control; attach conditions and values; use modality precisely; vary sentence length by content; keep bullets and tables only where the genre needs them.
5. **Verify before sending**: run `scripts/style_lint.py` when shell access is available, treat findings as prompts, re-check every number and reference, and apply the review-meeting test ("where did this number come from?", "what condition does this apply to?").
6. **Deliver according to the mode contract**: no internal checklists, no chain-of-thought, no style-linter dump in a rewrite response.

Reference files are loaded selectively: a short answer usually needs one style file, one terminology file, and one genre section. For a large report, read the genre section first and terminology second; load both language style files only for bilingual output. The routing table lives in `SKILL.md`.

### Bundled references

| File | Load when |
| --- | --- |
| `references/style-rules-zh.md` / `style-rules-en.md` | Diagnosing AI-isms, structural tells, bad-to-good patterns, and overcorrection risks |
| `references/terminology-zh.md` / `terminology-en.md` | Choosing standard terms, fixing site shorthand or false friends, formatting units and abbreviations |
| `references/genres-zh.md` / `genres-en.md` | Drafting or rewriting a specific genre: Q&A, geotechnical conclusion, monitoring brief, design note, method statement, inspection, abstract, patent abstract, software docs, technical report, news |
| `references/examples-zh.md` / `examples-en.md` | Calibrating register against full before/after cases |
| `references/standards.md` | Choosing which standard family and designation applies, and what must be verified before citation |
| `references/sources.md` | Checking where a rule comes from, access limitations, and edition caveats |
| `references/style_rules.json` | Running or customising the linter |

Standards routing was checked on **2026-12-26**. The file deliberately omits clause numbers and numeric limits where secondary sources disagreed or could not be confirmed, and it flags editions that need re-verification, including JTG F40-2004 and international codes. Verify the current edition, local amendments, and project specification before issuing any document.

## Linter, validator, evaluator, and packager

All tools use only the Python standard library and write UTF-8.

### Running the linter

From the repository root:

```bash
# Chinese draft, plain-text findings
python civil-engineering-humanizer/scripts/style_lint.py draft-zh.md --lang zh

# English draft, Markdown report, exit 1 on warnings
python civil-engineering-humanizer/scripts/style_lint.py draft-en.md --lang en --format markdown --fail-on warning

# Read stdin, emit JSON, never fail on findings
python civil-engineering-humanizer/scripts/style_lint.py --lang auto --format json --fail-on never < draft.txt

# Custom rule file and all findings
python civil-engineering-humanizer/scripts/style_lint.py draft.txt --rules my-rules.json --max-findings 0
```

You can also run it from inside the skill folder as `python scripts/style_lint.py ...`.

| Option | Values | Default | Notes |
| --- | --- | --- | --- |
| `PATH ...` | files or `-` | stdin | Multiple paths are allowed |
| `--lang` | `auto`, `zh`, `en` | `auto` | `auto` treats text as Chinese when it has at least 10 CJK characters and `CJK count × 4 ≥ English word count` |
| `--format` | `text`, `markdown`, `json` | `text` | JSON includes path, language, truncation flag, findings, summary, and metrics |
| `--fail-on` | `error`, `warning`, `info`, `never` | `error` | Controls exit status 1; findings are still printed |
| `--rules` | file path | bundled `references/style_rules.json` | Custom rule set |
| `--max-findings` | integer; `0` shows all | `200` | Truncation is marked in JSON |

Exit codes: `0` means no finding at or above the `--fail-on` threshold; `1` means the threshold was met; `2` means a bad path, encoding, rule file, or argument.

The linter masks fenced code blocks, inline code, and HTML comments for lexical checks so that code snippets are not treated as prose. It reports rule ID, category, severity, line, column, message, suggestion, and excerpt. Categories cover template, inflated, vague, marketing, terminology, hedging, syntax, structure, punctuation, and content rules depending on the language.

The linter is an editorial aid. It does not detect AI generation, judge factual accuracy, or replace engineering review. Keep a flagged phrase when it is the precise technical or legal term, for example, "significant" when accompanied by a reported p value, "critical section", "robust optimisation", or "shall" in a specification.

### Validating, testing, evaluating, and packaging

From the repository root:

```bash
# Run the test suite (62 tests in v1.0.0)
python -m unittest discover -s tests -v

# Validate the skill folder (frontmatter, naming, line limits, references, rule schema, scripts)
python tools/validate_skill.py

# Print the paired-example evaluation as Markdown
python tools/evaluate_examples.py --format markdown

# Regenerate the machine-readable evaluation report
python tools/evaluate_examples.py --format json --out evaluation/report.json

# Build dist/civil-engineering-humanizer.zip
python tools/package_skill.py
```

- `validate_skill.py` exits 0 when the skill passes and 1 when errors are found. Warnings flag non-fatal issues such as cache directories inside the skill folder. It also checks that no forbidden documentation (`README.md`, `CHANGELOG.md`, `INSTALLATION_GUIDE.md`) or unresolved markers sit inside the skill.
- `evaluate_examples.py` exits 1 if any After example has an error or warning and 2 if the skill directory or examples cannot be read. Options: `--skill-dir`, `--format text|markdown|json`, `--out FILE`, `--quiet`.
- `package_skill.py` writes only the `civil-engineering-humanizer/` tree, sorted, with fixed timestamps and file modes, deflated, excluding caches, OS files, and editor artifacts. Two builds from the same inputs produce identical bytes. Output defaults to `dist/civil-engineering-humanizer.zip`, which `.gitignore` excludes; options are `--skill-dir`, `--out`, `--quiet`.
- GitHub Actions runs the tests, validator, evaluator, and packager on Python 3.10, 3.12, and 3.13 for pushes to `main` and pull requests, and uploads the zip as a workflow artifact.

## Effect summary

The 15 paired cases were run through the linter with rule set 1.0.0. Aggregate counts:

| Metric | Chinese Before → After (11 cases) | English Before → After (4 cases) |
| --- | --- | --- |
| Errors + warnings | 83 → 0 | 42 → 0 |
| Flags per 1,000 units | 47.21 → 0.00 | 101.20 → 0.00 |
| Units (characters / words) | 1,758 → 4,859 | 415 → 982 |
| Transitions per 1,000 units | 24.46 → 0.00 | 26.51 → 0.00 |
| Mean sentence-length CV | 0.277 → 0.306 | 0.255 → 0.371 |
| Long-sentence ratio | 0.026 → 0.000 | 0.000 → 0.000 |

Read these numbers with care:

- The `After` texts were tuned until the linter reported zero findings. The 100% reduction is a consistency check between the examples and the rule set, not an independent quality score, a model benchmark, or evidence about AI detectors.
- The rewrite adds content: mechanisms, conditions, quantities, actions, and applicability limits. Chinese text grew 2.76× and English 2.37× in length, so the improvement is not achieved by shortening sentences.
- The 15 cases are illustrative. All project data are fictional except `zh-11`, which is based on public reporting about the Shenzhen–Zhongshan Link.
- No controlled blind human study was run for v1.0.0. [docs/EFFECT.md](docs/EFFECT.md) provides a five-point rubric, a blind evaluation protocol for real documents, per-case metrics, and a detailed limitations section. The Chinese edition is [docs/EFFECT.zh-CN.md](docs/EFFECT.zh-CN.md).

## Customisation

- **House terminology and patterns**: edit `civil-engineering-humanizer/references/terminology-*.md`, `style-rules-*.md`, or `genres-*.md` for your discipline. Keep code, script messages, and comments in English.
- **Custom linter rules**: copy `references/style_rules.json` and edit the copy, or edit the bundled file. Literal rules use `"phrases"`; regex rules use `"regex"` and may set `"flags": "i"`. Each rule needs a unique ID prefixed `zh.` or `en.`, a valid category and severity, and non-empty `message` and `suggestion`. Pass a separate copy with `--rules my-rules.json`.
- **Thresholds**: the top-level `thresholds` object in `style_rules.json` controls sentence soft and hard limits, paragraph limits, sentence-length CV minimum, bullet ratios, em dash and transition rates, signpost count, and quantitative-anchor checks. Use `min_chars_for_anchor_check` for Chinese and `min_words_for_anchor_check` for English.
- **Standards**: update `references/standards.md` with the date and source of your verification. Do not add clause numbers or numeric limits from memory; say "verify current edition" instead.
- **After changing rules, examples, or references**: run the validator and tests, regenerate `evaluation/report.json`, update the numbers in `docs/EFFECT*.md` if the rule set or examples changed, and rebuild the zip.

## Limitations and responsible use

- **Not an AI-detector evasion tool.** No detector scores are claimed or targeted. Detectors are unreliable and can penalise non-native English writers; frequent LLM users can also recognise generic text. The goal is better engineering prose, not disguise.
- **Human review is mandatory.** The skill is an instruction package, not a fine-tuned model. Its output depends on the host model, prompt, context, and supplied facts. Verify every number, unit, standard edition, citation, and conclusion against the source material before issuing a document.
- **Fictional examples.** All measurements, boreholes, mix proportions, ratings, and results in the paired examples are invented for illustration, except public facts in `zh-11`. Never reuse them as project data.
- **Standards change.** `references/standards.md` records what was checked on 2026-12-26 and omits unverified clause numbers and limits. Confirm current editions, local amendments, and project specifications; nothing here substitutes for the code text or a design check.
- **Coverage is uneven.** Examples centre on geotechnical, structural, bridge, tunnel, monitoring, concrete, and construction writing, with additional cases for abstracts, patents, software documentation, and news. Water, railway, offshore, and hydraulic structures rely mainly on general rules, terminology, and standards routing. English has four cases against eleven in Chinese.
- **No legal, patent, or compliance advice.** Patent and software copyright examples demonstrate style only. The `review` mode never certifies code compliance, structural safety, or factual accuracy it cannot verify.
- **Academic and professional integrity.** Follow the disclosure rules of your journal, institution, and employer. Do not use the skill to fabricate data, hide contributions, or misrepresent authorship.

## Research basis and sources

The rules and examples draw on research into generated versus human text, journal author guidance, standards portals, patent and software-copyright listings, and public project reporting. Full citations, access notes, and edition caveats are in [civil-engineering-humanizer/references/sources.md](civil-engineering-humanizer/references/sources.md). Key sources:

- Zhu, J., Wang, M., Yang, E., Nie, J., Wang, Y., Yue, Y., & Yang, L. (2023). A comparative study of AI-generated language and human language: The case of ChatGPT (title translated from Chinese). *Proceedings of CCL 2023*, 523–534. https://aclanthology.org/2023.ccl-1.46/
- Russell, J., Karpinska, M., & Iyyer, M. (2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. *Proceedings of ACL 2025 (Volume 1: Long Papers)*, 5342–5373. https://aclanthology.org/2025.acl-long.267/
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
- [ASCE Author Center](https://ascelibrary.org/), [MOHURD](https://www.mohurd.gov.cn/), and the [National Public Service Platform for Standards Information](https://openstd.samr.gov.cn/)
- Public reporting on the Shenzhen–Zhongshan Link used in `zh-11`, with URLs in `sources.md`

## Troubleshooting

- **The Skill is not listed**: confirm that `civil-engineering-humanizer/SKILL.md` exists in the Skill import directory specified by the host platform and is not nested twice. Then follow the platform’s instructions to refresh or reload Skills, or restart the host application.
- **The linter exits with status 2**: check the file path, that input is UTF-8, and that a custom `--rules` file is valid JSON matching the schema. Use `--fail-on never` when you want a report without a failing exit code.
- **Chinese text looks garbled in a Windows terminal**: set `PYTHONIOENCODING=utf-8` or run `chcp 65001` in the terminal. Output files are always written as UTF-8.
- **The validator reports extraneous documentation**: move repository docs such as README or design notes out of `civil-engineering-humanizer/`.
- **The validator warns about a cache folder**: remove `__pycache__` and `.pyc` files from the skill folder, or rebuild the zip with `tools/package_skill.py`, which excludes them.

## License

MIT License. See [LICENSE](LICENSE). Issues and pull requests are welcome; run the tests, validator, and evaluator before submitting changes.
