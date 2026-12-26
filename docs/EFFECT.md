# Effect and Evaluation Notes

Applies to: skill and rule set version 1.0.0 (2026-12-26).

This document explains what the skill is meant to change in civil-engineering prose, how the 15 bundled before/after cases were measured, which conclusions those measurements support, and how a team can run a stronger evaluation on its own documents. The companion Chinese edition is [EFFECT.zh-CN.md](EFFECT.zh-CN.md).

Short version: the examples show that the target register is achievable and that the bundled linter detects the surface patterns it is designed to detect. They do not prove that every model using the skill will write like a senior engineer, that readers will prefer every rewrite, or that any text will pass an AI detector. No controlled blind human study or AI-detector benchmark was run for version 1.0.0.

## 1. What the skill is trying to change

Generic AI text in civil engineering is rarely ungrammatical. It fails because nobody is accountable in it: no controlling condition, no measured value, no named object, no source, no consequence, and no action that a site team could carry out. The skill targets five layers at once.

| Layer | Generic AI pattern | Target expert pattern | Main check |
| --- | --- | --- | --- |
| First move | Era opener or importance statement before any content | Answer, judgement, object, period, or controlling issue first | Human review; template and signpost rules |
| Technical content | Lists of factors with no mechanism | Cause → mechanism → observable → consequence → control | Human review and genre playbooks |
| Specificity | Vague intensifiers such as "significantly improve" or "有效提升" | Named object, location, quantity, condition, or an explicit placeholder | Human review; quantitative-anchor and vague-language rules |
| Evidence and uncertainty | "Strictly comply with relevant standards"; certainty beyond the data | Source type stated, standard or calculation traceable, uncertainty and applicability limits kept | Human review; terminology and modality guidance |
| Register and structure | Marketing or officialese, template transitions, uniform sentences, signpost ladders, ritual summaries | Plain formal technical prose; sentence length driven by content; ends on consequence, limit, or next action | Linter lexical and structural rules, then human review |

The linter works on surface forms only. It can flag "综上所述" or "it is worth noting"; it cannot tell whether 26.8 mm came from a real monitoring report or whether a grouting recommendation is safe for the adjacent building. Fact integrity depends on the skill's rules, the model following them, and a qualified human checking the result against the source material.

Plain does not mean casual. The target is the register a chief engineer or journal reviewer accepts without rewriting for tone: direct, conditional, quantitative where the data allows, and honest where it does not.

## 2. Paired corpus

The bundled corpus contains 15 illustrative pairs: 11 in Chinese and 4 in English. Each case gives a prompt, a deliberately generic `Before` text, and an expert-style `After` text rewritten under the skill's rules.

| Case | Language | Genre | What the rewrite adds |
| --- | --- | --- | --- |
| zh-01 | zh | Technical Q&A | Effective-stress mechanism, difference between sand and clay response, staged controls, response to existing settlement |
| zh-02 | zh | Geotechnical investigation conclusion | Stratigraphy and groundwater, controlling limit states at the excavation base, missing pumping test flagged |
| zh-03 | zh | Excavation monitoring weekly brief | Period and progress, extremes and rates against limits, controlling section next to a water main, dated actions with triggers |
| zh-04 | zh | Concrete slab crack diagnosis | Differential diagnosis, distinguishing tests, verification before selecting repair |
| zh-05 | zh | Bridge periodic inspection | Defects by component with measurements, condition ratings, staged actions with deadlines |
| zh-06 | zh | Tunnel monitoring weekly brief | Deformation rates and trend, mechanism tied to excavation face distance, advance support measures |
| zh-07 | zh | Mass concrete technical briefing | Mix and placement constraints, sensor layout and reading schedule, project-specific limits and response |
| zh-08 | zh | Chinese journal abstract | Gap, model setup and calibration error, quantitative results, recommended range and applicability limits |
| zh-09 | zh | Patent abstract (style only) | Field sentence, component list, layout relationship, working principle tied to structure |
| zh-10 | zh | Software copyright documentation | Runtime environment, modules, data rules, human confirmation of alarms, stated limits |
| zh-11 | zh | Engineering news (public facts) | Verified opening facts, bridge-island-tunnel interface logic, operational items to watch |
| en-01 | en | Technical Q&A | Effective-stress mechanism, sand versus clay response, three controls, cumulative and rate limits |
| en-02 | en | Geotechnical design memo | Memo format, stratigraphy, pile assumptions, construction risk, missing pump test disclosed |
| en-03 | en | Bridge inspection note | Inspection conditions, measured defects, condition states, time-bound actions with a trigger |
| en-04 | en | Journal abstract | Gap, model and calibration, measured versus calculated values, sensitivity shares, applicability limits |

Ground rules for reading these cases:

- All project names, boreholes, measurements, mix proportions, ratings, and numerical results are fictional, except `zh-11`, which relies on public reporting with links in [sources.md](../civil-engineering-humanizer/references/sources.md).
- `Before` texts were written by the skill author to reproduce generic AI patterns. They are not sampled outputs from a specific model and are not quotations from a real author.
- `After` texts were written to demonstrate the skill's workflow and were then revised until the bundled linter reported zero findings. That tuning is disclosed because it affects how the numbers below must be read.
- The full texts are in [examples-zh.md](../civil-engineering-humanizer/references/examples-zh.md) and [examples-en.md](../civil-engineering-humanizer/references/examples-en.md). The raw report is in [evaluation/report.json](../evaluation/report.json).

## 3. Metrics and aggregate results

The evaluator runs `scripts/style_lint.py` on both sides of every case with rule set 1.0.0 and aggregates the results.

| Metric | Meaning |
| --- | --- |
| Error | Hard terminology problem or explicit rule violation, such as writing 塌落度 for 坍落度 |
| Warning | Template phrase, inflated or vague language, marketing term, or structural excess |
| Info | Lower-priority advisory, such as a long sentence or missing quantitative anchor |
| Flags | Errors plus warnings; infos are counted separately |
| Units | Non-whitespace characters for Chinese; words for English, counted on prose after code and comments are masked |
| Flags per 1,000 units | Flags divided by units, multiplied by 1,000; normalises for text length |
| Sentence-length CV | Standard deviation divided by mean sentence length; low values indicate uniform rhythm |
| Long-sentence ratio | Share of sentences longer than the language soft limit (60 characters for Chinese, 32 words for English) |

Aggregate results for rule set 1.0.0:

| Metric | Chinese Before | Chinese After | English Before | English After |
| --- | ---: | ---: | ---: | ---: |
| Cases | 11 | 11 | 4 | 4 |
| Errors | 1 | 0 | 0 | 0 |
| Warnings | 82 | 0 | 42 | 0 |
| Infos | 18 | 0 | 8 | 0 |
| Total findings | 101 | 0 | 50 | 0 |
| Errors + warnings (flags) | 83 | 0 | 42 | 0 |
| Units | 1,758 | 4,859 | 415 | 982 |
| Flags per 1,000 units | 47.21 | 0.00 | 101.20 | 0.00 |
| Findings per 1,000 units | 57.45 | 0.00 | 120.48 | 0.00 |
| Mean sentence length (units) | 32.657 | 34.673 | 16.143 | 18.777 |
| Mean sentence-length CV | 0.277 | 0.306 | 0.255 | 0.371 |
| Mean long-sentence ratio | 0.026 | 0.000 | 0.000 | 0.000 |
| Transitions per 1,000 units | 24.46 | 0.00 | 26.51 | 0.00 |
| Em dashes per 1,000 units | 0.00 | 0.21 | 0.00 | 0.00 |
| Flag-rate reduction | 100.0% | | 100.0% | |

Per-case results (E/W/I = errors/warnings/infos; CV = sentence-length coefficient of variation):

| Case | Before E/W/I | After E/W/I | Flags/1000 before → after | CV before → after | Long-sentence ratio before → after |
| --- | --- | --- | --- | --- | --- |
| zh-01 | 0/10/2 | 0/0/0 | 59.5 → 0.0 | 0.20 → 0.36 | 0.00 → 0.00 |
| zh-02 | 0/10/2 | 0/0/0 | 69.9 → 0.0 | 0.24 → 0.30 | 0.00 → 0.00 |
| zh-03 | 0/7/2 | 0/0/0 | 66.0 → 0.0 | 0.17 → 0.37 | 0.00 → 0.00 |
| zh-04 | 0/7/2 | 0/0/0 | 40.9 → 0.0 | 0.42 → 0.33 | 0.00 → 0.00 |
| zh-05 | 0/8/2 | 0/0/0 | 55.9 → 0.0 | 0.09 → 0.29 | 0.00 → 0.00 |
| zh-06 | 0/6/2 | 0/0/0 | 45.1 → 0.0 | 0.32 → 0.29 | 0.00 → 0.00 |
| zh-07 | 1/10/3 | 0/0/0 | 80.3 → 0.0 | 0.38 → 0.30 | 0.33 → 0.00 |
| zh-08 | 0/7/1 | 0/0/0 | 37.4 → 0.0 | 0.34 → 0.27 | 0.00 → 0.00 |
| zh-09 | 0/7/1 | 0/0/0 | 37.8 → 0.0 | 0.33 → 0.32 | 0.00 → 0.00 |
| zh-10 | 0/6/1 | 0/0/0 | 34.3 → 0.0 | 0.28 → 0.24 | 0.00 → 0.00 |
| zh-11 | 0/4/0 | 0/0/0 | 19.0 → 0.0 | 0.22 → 0.31 | 0.00 → 0.00 |
| en-01 | 0/10/2 | 0/0/0 | 95.2 → 0.0 | 0.28 → 0.34 | 0.00 → 0.00 |
| en-02 | 0/10/3 | 0/0/0 | 96.2 → 0.0 | 0.20 → 0.35 | 0.00 → 0.00 |
| en-03 | 0/11/2 | 0/0/0 | 100.9 → 0.0 | 0.45 → 0.51 | 0.00 → 0.00 |
| en-04 | 0/11/1 | 0/0/0 | 113.4 → 0.0 | 0.07 → 0.28 | 0.00 → 0.00 |

The single hard error in the Chinese set is `zh-07`, where the generic Before text writes 塌落度 instead of 坍落度. English Before texts contain no hard errors because the English rule set has no error-severity entries.

## 4. Reading the numbers honestly

What the results do support:

1. **Every generic Before text contains multiple detectable surface problems.** The lowest burden is `zh-11` with 4 warnings; most cases carry 6 to 11. These are the patterns the skill is built to remove: era openers, template transitions, vague authority, inflated value claims, and ritual summaries.
2. **The rewrite is not compression.** Chinese After text is 2.76 times as long in characters and English After text is 2.37 times as long in words. Mean sentence length rises slightly in both languages; transitions per 1,000 units fall to zero in both. The added length comes from mechanism, conditions, data, actions, and limits grounded in the prompt or public facts, not from padding.
3. **Rhythm improves on aggregate but is not an optimisation target.** Mean sentence-length CV rises from 0.277 to 0.306 in Chinese and from 0.255 to 0.371 in English. Five Chinese cases end with lower CV than their Before text (`zh-04`, `zh-06`, `zh-07`, `zh-08`, `zh-10`). Their After texts remain above the linter's variation threshold and read more evenly because paragraphs are organised by function. Sentence-length variation is a diagnostic signal, not a score to maximise.

What the results do not support:

- **They are not an independent quality evaluation.** The After examples were revised until the linter reported zero findings. The 100% reduction is a consistency check between the bundled examples and the bundled rule set. It does not estimate the causal effect of installing the skill, and a different author could write equally good expert prose that still triggers a rule.
- **They are not a benchmark of language models.** No model was sampled, no control condition was run, and the Before texts were written by the skill author. The numbers describe this corpus under this rule set only.
- **They are not an AI-detector result.** The linter is a deterministic lexicon plus structural heuristic, not a trained detector. No claim is made about GPTZero, Turnitin, Originality.ai, or any similar service. Research by Liang et al. (2023) found that several GPT detectors misclassified non-native English essays as AI-generated and were sensitive to paraphrasing; research by Russell et al. (2025) found that people who frequently use LLMs for writing were accurate at identifying AI-generated non-fiction without special training. The practical conclusion is the same in both directions: aiming for a detector score is unreliable, and generic text is noticeable to careful readers. The skill targets the substance and register that careful readers actually judge.
- **They are not evidence that the engineering content is correct.** The project data are fictional, the standards cited need edition verification, and no calculation or design in the examples was independently checked. A qualified engineer remains responsible for every number and recommendation issued under their name.

The defensible summary: the paired examples demonstrate the intended register with concrete rewrites, and the rule set flags the surface patterns present in their generic counterparts. Whether a model reproduces that register on real work is an empirical question that depends on the model, the prompt, the supplied facts, and human review.

## 5. Qualitative rubric for real documents

Linter counts cannot measure whether a paragraph answers the question, states the right condition, or recommends a safe action. Teams that want evidence on real work should rate the documents directly. The rubric below uses a five-point scale with anchors at 1, 3, and 5; scores of 2 and 4 sit between the adjacent anchors.

| Dimension | Question | 1 | 3 | 5 |
| --- | --- | --- | --- | --- |
| First move | Does the opening give the reader something to act on? | Era opener, importance claim, or background before any content | Topic and some content stated; judgement or answer appears but is delayed | Answer, judgement, controlling issue, or concrete object within the first two sentences |
| Specificity | Are claims tied to named objects and values? | Generic nouns and intensifiers; no measurements or locations | Some specifics present, but key claims remain abstract | Each key claim carries an object and a value, condition, location, or explicit placeholder |
| Mechanism | Is the technical reason explained rather than listed? | Factors listed with no causal link | Partial links between cause and effect | Cause → mechanism → observable → consequence → control, with conditions that change the conclusion |
| Evidence and uncertainty | Can the reader tell where each claim comes from? | Vague authority ("relevant standards") or certainty beyond the data | Some sources or numbers given, but modality and applicability are loose | Evidence type clear; codes, calculations, measurements, and judgements distinguishable; uncertainty and limits preserved |
| Actionability | Can a site team carry out the recommendation? | "Strengthen monitoring" or "take effective measures" | Action named without timing, frequency, trigger, or acceptance criterion | Object + action + timing or frequency + trigger or acceptance value |
| Terminology, units, and modality | Is the language accurate for the discipline? | Site shorthand or false friends (塌落度, foundation pit for excavation); units inconsistent | Standard terms mostly used; minor inconsistency in units or modality | Standard terms, consistent units and symbols, abbreviations defined, 应/宜/可 or shall/should/may used precisely |
| Structure and genre fit | Does the text do what this genre requires? | Signpost ladder, bullet dumping, or ritual summary; wrong structure for the genre | Readable, but section order is generic or headings do not help | Genre conventions respected; each paragraph does one job; headings, bullets, or tables used only where the genre needs them |
| Fact integrity | Is every fact traceable to the source? | Invented or altered values, dates, tests, clauses, or citations | Supplied facts preserved, but missing items are unmarked | All supplied facts preserved exactly; missing items marked; no invented specifics or implied experience |

### Suggested blind evaluation protocol

1. Select at least 30 real documents per language and genre pair you care about (for example 30 Chinese excavation monitoring briefs and 30 English geotechnical memos). Use paired originals and skill-assisted rewrites of the same source material.
2. Recruit two senior reviewers who did not write the texts. Mask the condition (original or rewritten), randomise the order, and remove obvious metadata.
3. Pre-register the rubric above, the sample size, and the decision rule before seeing the texts. Have both reviewers score a small pilot set together to align anchors, then score independently.
4. Report medians and distributions per dimension, not only means. Report agreement between reviewers, such as Krippendorff's alpha or an intraclass correlation, and list disagreements with examples.
5. Where the documents are headed to a real review process, also record operational outcomes: time to acceptance, number of reviewer comments on clarity, and edit distance between the reviewed draft and the accepted version. These often matter more than stylistic ratings.
6. Do not use AI-detector scores as a primary outcome. If a detector is used at all, report it as an unreliable secondary observation with its model and date.

A single-blind comparison on 50 to 100 documents is feasible for an in-house quality team and would say more about practical value than any number in this document.

## 6. Worked comparisons

All four showcases below are fictional examples; `zh-01` and `zh-03` illustrate Chinese and `en-01` and `en-04` illustrate English. More pairs are in the example files.

### 6.1 Chinese technical Q&A: `zh-01`

**Prompt:** 基坑降水为什么会引起周边建筑沉降？现场怎么控制？

**Before**

```text
在当今快速发展的时代，随着城市地下空间开发不断推进，基坑降水扮演着至关重要的角色。降水会引起周边建筑沉降，这是多种因素共同作用的结果。首先，降水导致地下水位下降；其次，土体有效应力增加；最后，土体发生固结沉降。因此，应采取有效措施，建议加强监测，确保施工安全，并显著降低对周边建筑的影响。综上所述，科学合理的降水方案具有重要的工程价值。
```

**After**

```text
降水引起周边建筑沉降，核心是水位下降后土中有效应力增加、土层被压密，降水井离建筑近、截水帷幕不封闭或降深过快时最明显。按有效应力原理，水位每下降 1 m，原水位以下土体的有效应力约增加 10 kPa。砂层压缩性小、响应快；黏性土层压缩性大，沉降滞后于水位变化，抽水停止后还会继续发展。

控制思路是少降、慢降、隔断与回灌并用。能在坑内解决的，优先把截水帷幕插入相对不透水层，缩短降水影响半径。帷幕无法封闭时，在建筑一侧设回灌井，把水位维持在降水前的水平附近，并以回灌井水位和流量作为控制量。坑内降水按分区、分层、分阶段进行，避免一次把水位降到坑底以下。对离坑边近、基础形式对差异沉降敏感的建筑，降水前按 GB 50497-2019 的要求确定沉降预警值，累计值和变化速率同时控制。降水期间同步监测地下水位、建筑沉降和既有裂缝。

如果已经出现沉降，先暂停或回减抽水，查清压缩层埋深、厚度与水位降深的关系，再判断是否需要回灌或注浆抬升，不要只凭裂缝宽度下结论。
```

What changed: the Before text announces the importance of the topic, lists three factors as a numbered sequence, prescribes "加强监测", and closes with a value claim. The After text answers in the first sentence with the effective-stress mechanism and the conditions that make settlement worse. It quantifies the stress change as an approximate rule of thumb, distinguishes sand from clay response, and turns controls into conditional choices (cutoff wall first; recharge wells where a cutoff cannot close; staged pumping). The final paragraph tells the reader what to do when settlement has already started and blocks a common shortcut: judging by crack width alone. The illustrative settlement limit is tied to GB 50497-2019 rather than invented clause numbers.

### 6.2 Chinese monitoring weekly brief: `zh-03`

**Prompt:** 根据本周监测数据写一份基坑监测周报的结论与下周建议（数据为示例）。

**Before**

```text
随着城市建设的快速发展，深基坑监测工作至关重要。首先，应对各项监测数据进行全面分析。其次，监测结果显示，各项指标均处于安全范围内。最后，建议加强监测，确保施工安全。综上所述，监测工作为工程顺利推进提供了有力保障。
```

**After**

```text
监测周期：2026-12-14 至 2026-12-20。本周开挖至 14.2 m，第三道混凝土支撑于 12 月 17 日浇筑，12 月 19 日开始架设伺服钢支撑。

累计值方面，围护墙测斜最大值 26.8 mm，位于 CX-07 孔 9.5 m 深处，累计预警值为 40 mm，当前为预警值的 67%。CX-05 孔 10.0～12.0 m 段本周侧移增加 3.1 mm，速率 0.84 mm/d；该段背后 6.0 m 处为一根 DN800 给水管，管底埋深 2.2 m。

地表沉降最大 18.4 mm，出现在基坑北侧距边 12 m 的建筑角点。该建筑沉降速率 0.52 mm/d，本周未新增裂缝，原有裂缝宽 0.15 mm，保持稳定。坑外水位变化 0.28 m，未出现持续下降，暂未发现截水帷幕渗漏迹象。

下周计划开挖至 17.5 m，CX-05 孔 10.0～12.0 m 段仍是控制部位。建议在 CX-05 背后地表加设 3 个沉降点，测点间距 3 m。开挖至 16.0 m 前复核该段围护墙配筋与第三道支撑轴力；支撑轴力达到设计值的 80% 时启动伺服补偿。给水管处按 0.7 mm/d 的速率预警值加密巡检。
```

What changed: the Before text reports that "all indicators are within safe limits" and recommends more monitoring. The After text identifies the monitoring period and construction progress, gives the maximum and the controlling section with rates against warning limits, mentions the utility pipe behind the wall because that is what makes the section matter, distinguishes stable cracks from new cracks, and ends with dated actions, monitoring additions, and trigger values. No conclusion is stronger than the data: the wall displacement is at 67% of its cumulative warning value, and the text says so without calling the excavation safe.

### 6.3 English technical Q&A: `en-01`

**Prompt:** Why does groundwater control during deep excavation cause settlement of adjacent buildings, and how should it be managed?

**Before**

```text
In today's rapidly evolving landscape, deep excavations play a pivotal role in urban development. In recent years, groundwater control during deep excavation has attracted increasing attention. It is worth noting that settlement of adjacent buildings is caused by various factors, and effective measures should be taken to ensure structural safety. Specifically, dewatering lowers the groundwater table, which leads to consolidation of the soil. Moreover, the increase in effective stress causes settlement of the surrounding ground. Therefore, it is crucial to strictly comply with relevant codes and standards. In conclusion, a holistic approach is needed to mitigate the risks and ensure the safety of adjacent buildings.
```

**After**

```text
Groundwater control lowers the water table around an excavation, and the associated settlement comes from the resulting increase in effective stress. In a sand layer the response is almost immediate as pore water drains; in clay it is delayed because consolidation continues for months after pumping stops. The amount depends on how far the drawdown extends, the thickness and compressibility of the compressible layer, and the distance and foundation type of the building.

For a building on spread footings near the excavation, three controls matter. A cutoff wall that penetrates a low-permeability stratum limits the drawdown radius. If a full cutoff is not feasible, recharge wells between the excavation and the building can hold the water level near its original elevation. Pumping in stages and limiting the rate of drawdown reduces the peak hydraulic gradient and gives monitoring time to respond.

Monitor groundwater level, building settlement, and existing cracks before, during, and after pumping. Set both a cumulative settlement limit and a rate limit, as required for excavation monitoring under GB 50497-2019. A small settlement that continues at a steady rate is a different problem from a larger settlement that has stopped. Treat them differently.

If settlement is already occurring, reduce pumping first and check whether the groundwater level has recovered. Grouting or compensation grouting is a later option and should be based on measured soil and foundation data, not on crack width alone. The same mechanism applies to tunnels and diaphragm walls, so check the drawdown outside the excavation before adjusting the pump rate.
```

What changed: the Before text stacks six stock phrases around one real point ("dewatering causes settlement"). The After text states the mechanism first, separates immediate sand response from delayed clay consolidation, names the factors that set the magnitude, gives three controls with the condition under which each applies, requires cumulative and rate limits, and explains why a steady small settlement differs from a larger stopped one. The vague "strictly comply with relevant codes" becomes a specific monitoring requirement, and the closing paragraph gives first and later responses.

### 6.4 English journal abstract: `en-04`

**Prompt:** Write an English journal abstract for a numerical study of an existing shield tunnel next to a deep excavation (data illustrative).

**Before**

```text
In today's rapidly evolving landscape, the interaction between deep excavation and existing tunnels has attracted increasing attention. It is worth noting that excavation unloading plays a crucial role in tunnel deformation, and various factors affect the response. This paper delves into the deformation mechanism of an existing shield tunnel subjected to adjacent excavation using a holistic approach. The results show that the proposed method can significantly improve prediction accuracy and provide valuable insights for engineering practice. In conclusion, this study paves the way for more reliable tunnel protection and demonstrates the transformative potential of advanced numerical methods.
```

**After**

```text
Adjacent excavation changes the stress state of an existing shield tunnel, but the relative contributions of unloading above the tunnel, heave of the excavation base, and lining stiffness are rarely separated. This paper examines those contributions using three-dimensional numerical models of a 6.2 m diameter tunnel 8.5 m from a 16 m deep excavation in soft clay. The hypoplastic model is calibrated against oedometer and triaxial tests, and the tunnel lining is represented by an equivalent shell with joints.

The calibrated model underestimates heave by 18%. Calculated vertical tunnel displacement is 14.3 mm against 17.4 mm measured at the end of excavation; the difference is attributed to grouting behind the lining, which the base model omits. Sensitivity analysis attributes about 55% of the computed heave to unloading above the tunnel, 30% to base heave, and 15% to lining stiffness. When the excavation is divided into three panels and excavated in two lifts, maximum tunnel heave falls from 17.4 mm to 11.8 mm in the calibrated model.

The results apply to soft clay with undrained shear strength of 18–35 kPa and may not hold for sand or for tunnels in close contact with a stiff stratum. A stress-relief ratio is proposed to estimate tunnel heave when excavation sequence data are available; it requires verification against field measurements from other sites.
```

What changed: the Before text claims attention, a holistic approach, significantly improved accuracy, and transformative potential without one verifiable result. The After text states a specific gap in one sentence, describes the model and calibration data, reports the calibration error and the calculated versus measured displacement, explains the discrepancy, gives the sensitivity shares, reports the effect of the excavation sequence, and ends with the applicability range and the verification still required. It also keeps the limits of the study: the proposed ratio is not presented as validated.

## 7. Limitations and failure modes

- **The linter cannot judge meaning.** It checks lexicon, sentence length, paragraph length, bullet ratio, em dash density, transition density, and signpost patterns. A factually wrong paragraph can score zero findings; a precise technical passage can trigger a false positive. The skill instructs the model to keep flagged phrases that are the exact technical or legal term, such as 显著 with a reported p value, "critical section", "robust optimisation", or "shall" in a specification.
- **Structural thresholds depend on genre.** A checklist or inspection table is legitimately bullet-heavy, and an abstract can justify long sentences. The linter reports prompts, and its structural warnings should be read against the genre playbook rather than fixed automatically.
- **The per-case numbers are tied to rule set 1.0.0 and these 15 examples.** Editing `style_rules.json`, examples, or thresholds changes the results. Custom rule files passed with `--rules` change them further. The numbers should not be quoted as constants of the skill across versions.
- **After texts were tuned against the linter.** This creates a circularity risk: the example set shows that the rules and examples can be made consistent, not that the rules capture everything that makes writing expert. Real documents can be excellent and still trigger a rule, or trigger nothing and still be empty.
- **The skill is an instruction package, not a fine-tuned model.** Its effect depends on the host model, system prompt, context window, user prompt, and whether the model reads the relevant reference files. A model may ignore the references, over-apply a rule, or invent plausible values despite the fact-integrity section. Output must be checked against the source material by a qualified engineer.
- **Standards move.** [standards.md](../civil-engineering-humanizer/references/standards.md) records designations and editions verified on 2026-12-26 and deliberately omits clause numbers and numeric limits where secondary sources disagreed. Confirm the current edition, any local amendments, and the project specification before citing a standard. Nothing in the skill is a substitute for the code text or a design check.
- **Coverage is uneven across civil-engineering subfields.** The examples centre on geotechnical, structural, bridge, tunnel, monitoring, concrete materials, and construction briefings, plus abstracts, patents, software documentation, and news. Water resources, railways, offshore, and hydraulic structures are covered mainly through general rules, terminology, and standards routing, not dedicated worked cases. English has four paired cases against eleven in Chinese.
- **Not legal, patent, or compliance advice.** The patent and software copyright examples show style only. They do not establish claim scope, inventorship, copyrightability, or regulatory compliance.
- **Academic and professional integrity.** Using the skill to improve clarity is legitimate; using it to misrepresent authorship, fabricate data, or conceal contributions may violate journal, institutional, or contract rules. Follow the disclosure requirements of the target venue and employer.

## 8. Reproducing the results

Run from the repository root with Python 3.10 or newer:

```bash
# Print the per-case Markdown report shown in Section 3
python tools/evaluate_examples.py --format markdown

# Regenerate the machine-readable report
python tools/evaluate_examples.py --format json --out evaluation/report.json

# Validate skill structure, frontmatter, rule schema, and file routing
python tools/validate_skill.py civil-engineering-humanizer

# Run the unit test suite
python -m unittest discover -s tests -v

# Build the deterministic skill archive in dist/
python tools/package_skill.py
```

`evaluate_examples.py` exits with status 1 if any After text has an error or warning, and status 2 if the skill directory or example files cannot be read. The validation, evaluation, test, and packaging commands also run in GitHub Actions on Python 3.10, 3.12, and 3.13; see [.github/workflows/ci.yml](../.github/workflows/ci.yml).

## 9. Sources

The design of the examples and limits above draws on the research and professional guidance recorded in [sources.md](../civil-engineering-humanizer/references/sources.md). Key references:

- Zhu, J., Wang, M., Yang, E., Nie, J., Wang, Y., Yue, Y., & Yang, L. (2023). 人工智能生成语言与人类语言对比研究——以ChatGPT为例. *Proceedings of CCL 2023*, 523–534. https://aclanthology.org/2023.ccl-1.46/
- Russell, J., Karpinska, M., & Iyyer, M. (2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. *Proceedings of ACL 2025 (Volume 1: Long Papers)*, 5342–5373. https://aclanthology.org/2025.acl-long.267/
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
- Wikipedia contributors. Signs of AI writing. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (consulted via search snippets during research)
- ASCE Author Center, https://ascelibrary.org/; MOHURD, https://www.mohurd.gov.cn/; National Public Service Platform for Standards Information, https://openstd.samr.gov.cn/
- Chinese Academy of Engineering (2019), 《中国建造2035战略研究》
- Public reporting on the Shenzhen–Zhongshan Link used for `zh-11`, listed with URLs in `sources.md`
