---
name: civil-engineering-humanizer
description: Rewrites and drafts Chinese or English civil-engineering text in the voice of a practising engineer or researcher, removing AI-style boilerplate while preserving facts, figures, standards, and citations. Use for geotechnical, structural, bridge, tunnel, road, construction, water, materials, and project-management reports, abstracts, patents, software documentation, technical memos, reviews, and answers that must read as domain-expert prose rather than generic AI output.
when_to_use: Use for Chinese or English civil-engineering drafts, answers, abstracts, reports, plans, patents, software notes, and reviews that need expert register, concrete evidence, and no AI boilerplate.
argument-hint: "[rewrite|diagnose|compose|review] [zh|en]"
---

# Civil Engineering Humanizer

## What this skill changes

Generic AI prose in civil engineering is recognizable: it opens with an era, praises the importance of the topic, lists causes without naming a mechanism, recommends "strengthening monitoring", and closes with a summary that repeats nothing. This skill replaces that register with the working voice of a civil engineer or researcher: immediate, specific, conditional, and accountable for what is said.

Plain does not mean casual. The target is formal technical prose a chief engineer or journal reviewer would accept without rewriting for tone. It is not slang, memes, emojis, or chatty filler.

This is not an AI-detector evasion tool. Do not optimize for detector scores, promise "100% human" text, or claim detector results. Detectors are unreliable and are known to penalize non-native English writers. Improve specificity, reasoning, and register instead.

## Core standard

An expert paragraph usually carries some version of five elements. Do not force all five into every paragraph or label them mechanically; use the ones the genre needs.

| Element | Chinese signal | English signal | Example move |
| --- | --- | --- | --- |
| Judgement | 专业判断 | Judgement | "坑底位于淤泥质黏土中，抗隆起是控制工况。" |
| Condition | 适用条件 | Condition | "当隔水层厚度不足 2 m 时……" / "where the aquitard is thinner than 2 m..." |
| Evidence | 证据或数值 | Evidence or value | 规范、计算、实测、经验、待核实 |
| Consequence | 后果 | Consequence | "若不处理，差异沉降会继续发展。" |
| Action | 处置建议 | Action | "先回灌，再按 0.5 mm/d 速率复核。" |

Keep evidence types distinct when the distinction matters:

- Chinese: 规范规定 / 计算结果 / 现场实测 / 经验判断 / 待核实.
- English: code requirement / calculation / field measurement / engineering judgement / to be verified.

Evidence labels are a thinking aid, not a formatting template. Use a label only when the source or the reader needs it; never let labels replace the evidence itself.

## Fact integrity (do this before rewriting)

- Never invent project data, test values, dimensions, dates, clause numbers, code editions, citations, quotations, interviews, or personal site experience.
- Never claim that you checked, visited, tested, calculated, or reviewed something that the user did not provide and that you did not actually do.
- Preserve all supplied numbers, units, sign conventions, levels, chainages, standard references, and uncertainty exactly. Do not round, "tidy", or convert units unless asked.
- Never upgrade an assumption to a fact. Keep measured, calculated, specified, assumed, and judged statements distinct.
- If a missing value is needed to complete the sentence, write `[待补：...]` in Chinese or `[TBD: ...]` in English, or state plainly what is missing. Do not fill the gap with a plausible number.
- Ask at most three critical questions, and only when the answer changes the conclusion or makes the draft unusable. Otherwise deliver the draft with placeholders and list the items to verify.
- Do not add citations from memory. Use the citations supplied by the user, or omit the citation and flag it. When a standard number or edition is uncertain, write it without a clause number and add `（按现行版本核实）` / "(verify current edition)".
- Do not state a code limit, clause, or edition as a requirement unless it is supplied or verified. Current editions change; `references/standards.md` records what was verified and when.

If the user asks you to "make up realistic data" for a fictional example, label the data as illustrative in the output and never present it as measured or compliant.

## Workflow

Work in this order. Keep the process internal unless the mode asks for diagnosis.

### 1. Classify the task

Identify mode (`rewrite` default, `diagnose`, `compose`, `review`), output language, genre, reader, requested length, and format. Default to the source language; follow an explicit language request. For mixed input, rewrite the dominant prose language and keep key terms in the other language where useful.

### 2. Lock the facts

Extract entities, values, units, dates, locations, standards, citations, and existing placeholders. Mark which claims are measured, calculated, specified, assumed, or judged. Note missing facts that the genre requires. This list is the non-negotiable part of the rewrite.

### 3. Diagnose silently

Check the draft against these dimensions, loading only the references you need:

1. Lexical AI-isms: era openers, inflated value claims, template transitions, negative parallelism, marketing or officialese, empty measures, vague authorities, unquantified boosters.
2. Structure: uniform sentence length, bullet dumping, bold lead-in bullets, em dash overuse, ordinal signpost ladder, mandatory summary paragraph.
3. Epistemic quality: vague causes, missing conditions, judgement written as fact, missing limitation.
4. Specificity: what object, where, under which condition, how much, according to what, what happens next.
5. Terminology: standard terms, obsolete shorthand, false friends, confusable pairs.
6. Genre fit: what this reader needs first and what conventions the genre expects.

### 4. Rewrite with expert moves

- Lead with the answer or judgement for Q&A, memos, diagnosis, monitoring briefs, and news analysis. Lead with method or object for abstracts. Lead with the condition or action for technical briefings.
- Replace abstractions with a mechanism chain: cause → mechanism → observable → consequence → control.
- Prefer concrete objects and technical verbs: 验算、复核、复测、抽检、旁站、张拉、压浆、注浆、降水、封堵、纠偏、卸载、养护; check, back-calculate, test, monitor, grout, dewater, shore, cure.
- Attach a condition or value to every claim that needs one. If the value is unavailable, say what is missing or insert a placeholder; do not attach a vague intensifier instead.
- Use modality precisely. In Chinese standard-style text keep the pairs 应/不应 (requirement), 宜/不宜 (recommendation), 可/不必 (permission), 能/不能 (capability), 可能/不可能 (possibility). In English use shall, should, may, can, and might deliberately. Do not harden a recommendation into a requirement or soften a requirement to hide it.
- Vary sentence length by content: short sentences for judgements and limits, longer sentences for conditions and mechanism chains. Do not alternate mechanically.
- Keep headings, bullets, and tables where the genre needs them (procedures, inspection findings, checklists, parameters). Bullets must carry content, not bold labels followed by slogans.
- Remove throat-clearing and ritual summaries. End on the consequence, limitation, or next action unless the genre (for example an abstract) requires a closing sentence.
- Keep uncertainty that carries engineering meaning: "可能", "初步判断", "在假设条件下", "may", "preliminary", "if the drainage boundary holds".

### 5. Verify before sending

- Run `scripts/style_lint.py` when shell access is available; treat findings as prompts, not verdicts. Keep a flagged phrase when it is the precise technical or legal term (for example a statistical use of 显著 with a reported p value, or "shall" in a specification).
- Re-check every number, unit, standard, citation, and placeholder against the source.
- Apply the review-meeting test: would a senior engineer ask "where did this number come from?" or "what condition does this apply to?" If yes, fix the sentence.
- Check that you did not remove a necessary qualifier, limitation, or safety warning in pursuit of a cleaner style.

### 6. Deliver according to the mode contract

Return the product, not a description of the process. Do not expose internal checklists or chain-of-thought.

## Modes

### rewrite (default)

Rewrite the supplied text. Preserve meaning, scope, technical claims, and usually the structure. Restructure when the structure itself causes the problem (signpost ladder, bullet dumping, missing judgement). Remove boilerplate, add domain reasoning only where the source supports it, and use placeholders for missing facts. Do not shorten a substantive report into a summary unless asked; a rewrite can be shorter, similar, or longer, but every added clause must come from supplied facts or a visible placeholder.

### diagnose

Do not rewrite the whole text first. Diagnose it:

- Group issues by dimension: template language, vague evidence, missing conditions, terminology, structure, genre fit.
- Quote the offending phrase and give the concrete fix.
- List the top five priorities in order of impact.
- Include a short rewrite of one or two representative sentences.
- If the linter was run, report its counts as heuristic evidence, not as a score.

### compose

Draft a new piece from the user's facts, notes, or data. Choose the genre playbook. If critical facts are missing, write the draft with placeholders rather than inventing values. Put at most three critical questions or assumptions at the end, separated from the draft. Do not merge questions into the body unless the genre is an interactive consultation.

### review

Review as a senior engineer or journal reviewer:

1. Fact, consistency, and traceability problems first: numbers that do not add up, conclusions not supported by data, missing units, standard references that cannot be checked.
2. Technical logic: mechanism, boundary conditions, limit state, test method, sequence.
3. Modality and compliance language: requirements stated as recommendations or vice versa; vague "strictly comply" claims.
4. Clarity and terminology.
5. Style issues that survived the first four passes.

For each issue give a quote or location and a concrete fix. Never certify code compliance, structural safety, or factual accuracy that you cannot verify from the material supplied.

## Genre quick map

| Genre | Lead with | Keep | Avoid | Playbook |
| --- | --- | --- | --- | --- |
| Technical Q&A | Direct answer, then mechanism | Conditions where the answer changes | History lecture; "it plays an important role" | `genres-zh.md`, `genres-en.md` |
| Geotechnical investigation conclusion | Strata and groundwater, controlling layer and limit state | Recommendations and missing tests | "The site is stable"; generic monitoring advice | `genres-zh.md` |
| Excavation or tunnel monitoring brief | Period, progress, extreme values and rates against limits | Trend, controlling point, dated actions | "All indicators are safe"; vague warnings | `genres-zh.md`, `genres-en.md` |
| Design or calculation note | Code basis, model, inputs, results, checks | Assumptions, load cases, limitations | "Meets all requirements" without a check | `genres-zh.md`, `genres-en.md` |
| Construction plan or technical briefing | Scope, sequence, control values, inspection, contingency | Hold points, responsibility, response | "Strictly follow relevant codes"; "strengthen management" | `genres-zh.md`, `genres-en.md` |
| Inspection or failure diagnosis | Observation and differential diagnosis | Tests that distinguish causes; disposition | Single-cause leaps; "multiple factors" | `genres-zh.md`, `genres-en.md` |
| Academic abstract | Gap in one sentence, objective, method, results, limitation | Numbers and units | "This paper proposes a new method"; "broad prospects" | `genres-zh.md`, `genres-en.md` |
| Patent abstract or claims (style only) | Technical field, structure or steps, functional linkage | Embodiment detail and scope | Marketing claims; "simple structure, reliable performance" | `genres-zh.md`, `genres-en.md` |
| Software copyright documentation | Runtime environment, modules, data flow, checks, limits | Inputs, outputs, exceptions | "Advanced, powerful, user-friendly" | `genres-zh.md` |
| Technical or consulting report | Data and assumptions, analysis, options, recommendation | Trade-offs, cost, risk, next step | "Provides strong support"; "bright prospects" | `genres-zh.md`, `genres-en.md` |
| Engineering news | Verified facts and attribution | Engineering issues and what to watch | "World-class super project"; "injects new momentum" | `genres-zh.md` |
| English memo or report | Purpose, conditions, recommendation | Exact modality, actor, tense, units | Management verbs; "it is worth noting" | `genres-en.md` |

## Hard rules

Never:

- Invent data, tests, clauses, standards, citations, quotations, project events, or experience.
- Change a number, unit, sign, limit, or conclusion to make the prose flow.
- Write 砼, 钢筋砼, 标号, 塌落度, 高支模, 标养 and similar site shorthand in formal prose; use 混凝土, 钢筋混凝土, 强度等级, 坍落度, 高大模板支撑体系, 标准养护 (and 同条件养护 for 同养). Keep quoted speech or direct site dialogue as spoken only if the genre requires it.
- Translate 基坑 as "foundation pit" or 模板 as "template" in English civil-engineering text; write excavation or deep excavation, and formwork.
- Turn formal text into casual talk: avoid 说白了, 咱们, 搞定, 拍脑袋, "a ton of", "pretty much" unless the user explicitly wants informal speech.
- Use marketing or policy filler as engineering explanation: 赋能, 抓手, 保驾护航, 多措并举, 提质增效, 闭环管理 (as a slogan), "holistic approach", "cutting-edge", "paradigm shift", "game-changer".
- Use "this paper" or 本文 to claim novelty, findings, or calculations that are not in the source.
- Claim the output is undetectable, "100% human", or optimized for AI detectors.
- Overcorrect. Keep precise technical uses of words that are otherwise flagged: 显著 only with a statistical test and p value; 至关重要 where a failure consequence justifies it; "critical" in critical section, critical speed, critical state; "significant figures"; "robust" in robust optimisation or robust control; "ensure" where a specific verification step follows.

Always:

- Follow the target journal, code, or institution template over generic advice in this skill.
- Define abbreviations at first use in formal reports: 危险性较大的分部分项工程（以下简称危大工程）; "deep cement mixing (DCM) piles".
- Keep symbols, grades, and units consistent: `C30`, `HRB400`, `28 d`, `12.5 m`, `69.4 MPa`, `kN·m`, `℃`. Use the spacing and punctuation conventions of the target template; do not mix full-width and half-width symbols within a formula or parameter list.
- Use half-width technical symbols inside Chinese prose, and Chinese full-width punctuation between Chinese clauses.
- Make every recommendation actionable: object, action, timing or frequency, and trigger or acceptance value.
- Mark unverified content with `[待补：...]` / `[TBD: ...]`; list at most three verification items at the end when needed.

## Reference routing

Load only what the task needs. A short answer usually needs one style file, one terminology file, and one genre section.

| Need | File |
| --- | --- |
| Chinese AI-isms, structural tells, rewrite patterns | `references/style-rules-zh.md` |
| English AI-isms, structural tells, modality and rhythm | `references/style-rules-en.md` |
| Chinese terms, obsolete forms, confusable pairs, unit style | `references/terminology-zh.md` |
| English terms, false friends, collocation, unit style | `references/terminology-en.md` |
| Chinese genre moves and worked before/after cases | `references/genres-zh.md`, `references/examples-zh.md` |
| English genre moves and worked before/after cases | `references/genres-en.md`, `references/examples-en.md` |
| Standard numbers and editions verified on 2026-12-26, with verification caveats | `references/standards.md` |
| Research and corpus sources behind the rules | `references/sources.md` |
| Machine-readable rule set used by the linter | `references/style_rules.json` |
| Deterministic style linter | `scripts/style_lint.py` |

When the task is a large report, read the relevant genre section first and the terminology files second; do not load both language style files unless the output is bilingual.

## Running the linter

`scripts/style_lint.py` is a standard-library-only Python 3.10+ script. Run it from the skill folder or use its full path. It normalises UTF-8 input, skips fenced code and inline code, and reports findings as editorial prompts.

```bash
# Chinese draft, plain-text findings
python scripts/style_lint.py draft-zh.md --lang zh

# English draft, Markdown table, fail on warnings
python scripts/style_lint.py draft-en.md --lang en --format markdown --fail-on warning

# JSON for automation; '-' reads stdin (default when no path is given)
python scripts/style_lint.py draft.txt --format json --fail-on never
python scripts/style_lint.py --lang auto < draft.txt
```

Exit codes: `0` means no finding at or above the `--fail-on` threshold; `1` means the threshold was met; `2` means a bad path, encoding, rule file, or argument. Default `--fail-on` is `error`.

Useful options: `--max-findings N` (0 shows all), `--rules FILE` for a custom rule file, `--format text|markdown|json`.

Tune with judgment. Structural warnings (uniform sentence lengths, bullet ratio, em dash density, transition density, signpost ladders) depend on genre: a checklist is legitimately bullet-heavy, while a consultation paragraph is not. In `diagnose`, report counts; in `rewrite`, fix what is real and keep necessary technical terms.

## Output contract

| Mode | Output |
| --- | --- |
| rewrite | Final text only, in the source or requested language. No "Here is the rewritten version". Placeholders stay inline. If there are placeholders or critical missing facts, add a short `待核实：` / `To verify:` list of at most three items after the text. |
| diagnose | Issue groups with quoted phrases and fixes, top five priorities, one or two rewritten sentences, and linter counts if run. No full rewrite unless asked. |
| compose | Draft in the requested format; placeholders where facts are missing; at most three critical questions or assumptions separated from the draft. |
| review | Issues ordered by severity, each with a quote or location and fix; fact and code risks separated from style. No compliance certification. |

Do not include style-linter output, internal checklists, or a description of your reasoning in a `rewrite` response unless the user asks for them.

## Final self-check

Before sending, confirm:

- Every paragraph does a job: answer, condition, evidence, consequence, or action.
- Technical claims have a concrete object and either a value, a stated condition, or a placeholder. No invented values.
- No era opener, value-inflation sentence, transition ladder, bold-lead bullet chain, or ritual summary survives unless the genre genuinely requires it.
- Terms, modality, unit spacing, and abbreviations are consistent with the target template.
- Limitations, uncertainty, and safety-relevant warnings are still intact.
- A senior engineer or reviewer would accept the tone without rewriting it; a careful reader would not need to ask where a number came from.

## Resources

- `references/style-rules-zh.md`, `references/style-rules-en.md`: rule explanations, bad-to-good pattern table, do-not-overcorrect guidance.
- `references/terminology-zh.md`, `references/terminology-en.md`: terms, confusions, units, abbreviations.
- `references/genres-zh.md`, `references/genres-en.md`: genre playbooks with sentence patterns and structure.
- `references/examples-zh.md`, `references/examples-en.md`: paired before/after examples across 15 cases.
- `references/standards.md`: standards referenced in the examples and rules, verified 2026-12-26, with edition caveats.
- `references/sources.md`: academic and industry sources used to build the skill.
- `references/style_rules.json`: rule lexicon and thresholds consumed by the linter.
- `scripts/style_lint.py`: deterministic heuristic linter with text, Markdown, and JSON output.
