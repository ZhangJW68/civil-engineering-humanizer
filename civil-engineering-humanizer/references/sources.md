# Sources and Research Notes

This file records what the skill was built from, how each source was used, and where the evidence stops. It is a methodology note, not a bibliography of civil engineering itself. Standards routing is in `standards.md`; paired examples are in `examples-zh.md` and `examples-en.md`.

Research check date: **2026-12-26**.

## 1. How the material was used

The skill combines two bodies of evidence:

1. **Domain register**: how civil engineers actually write in Chinese and English across investigation reports, monitoring notes, design calculations, method statements, inspection findings, journal abstracts, patent abstracts, software documentation, and project news.
2. **Style contrast**: empirically documented differences between generic generated text and human expert prose, especially Chinese "AI味" and English inflated corporate-technical prose.

Sources were used to derive **writing moves, terminology, evidence habits, and risk rules**. No source text was copied into the skill, and no standard clause numbers or proprietary project data were extracted. Web access was partial; Section 7 lists the gaps. Where sources disagreed (for example on mass-concrete temperature limits), the skill avoids hard numbers and requires the user to verify the current standard or project plan.

## 2. Research on generated text and human writing

- **Zhu, J., Wang, M., Yang, E., Nie, J., Wang, Y., Yue, Y., & Yang, L. (2023).** 人工智能生成语言与人类语言对比研究——以ChatGPT为例 (A Comparative Study of Language between Artificial Intelligence and Human: A Case Study of ChatGPT). *Proceedings of the 22nd Chinese National Conference on Computational Linguistics (CCL 2023)*, 523–534. https://aclanthology.org/2023.ccl-1.46/
  - Extracted 159 linguistic features from human and ChatGPT answers to open-domain Chinese questions and compared them across five dimensions: descriptive features, word commonness, lexical diversity, syntactic complexity, and discourse cohesion. Differences concentrated in descriptive features, word commonness, and lexical diversity.
  - Used for: the Chinese diagnostic focus on information density, lexical specificity, sentence-length variation, and connective/transition habits. The study is a classifier-oriented feature analysis, not a definition of "good writing"; it informs signals, not verdicts.

- **Russell, J., Karpinska, M., & Iyyer, M. (2025).** People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. *Proceedings of the 63rd Annual Meeting of the ACL (Volume 1: Long Papers)*, 5342–5373. https://aclanthology.org/2025.acl-long.267/
  - Annotators read 300 non-fiction English articles. Frequent LLM users, without special training, were highly accurate at telling human from AI text, relying on lexical clues plus formality, originality, and clarity; they outperformed most detectors tested. The authors release the dataset.
  - Used for: the skill targets what careful readers notice — empty framing, generic vocabulary, lack of specific stance and detail — rather than trying to fool automated detectors. This source is a caution against claiming that any rewrite "passes as human": frequent LLM users can spot generic text. The goal here is better engineering prose, not evasion.

- **Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023).** GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779 (also arXiv:2304.02819)
  - Found that several GPT detectors misclassified non-native English essays as AI-generated and that detector outputs are sensitive to prompting and paraphrasing.
  - Used for: the explicit limitation in the README and effect report that AI detectors are unreliable and can penalize non-native writers and idiomatic technical prose. The linter is not a detector.

- **Wikipedia: Signs of AI writing** (English Wikipedia project page). https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
  - A community-maintained catalogue of surface patterns (inflated significance, "not only... but also...", rule-of-three lists, em-dash habits, canned transitions, vague attributions).
  - Access note: during research the page could only be reached through search snippets and mirrors, not a clean full fetch. The patterns were cross-checked against the two papers above and against observed Chinese engineering drafts; the skill does not treat the page as authoritative style law.

## 3. Journal and publisher author guidance

- **ASCE Author Center** (American Society of Civil Engineers, journal author resources). https://ascelibrary.org/
  - Used to check how ASCE separates technical papers, case studies, and practical/engineering-oriented papers, and its emphasis on practical relevance, concise claims, and reproducible methods.
  - Access note: automated fetch of the author-center page returned HTTP 403 during research; only indexed snippets were available. Page limits and category definitions were therefore not copied verbatim into the skill.

- **土木工程学报 (China Civil Engineering Journal), author guidelines.**
  - Checked for Chinese and English abstract conventions: Chinese abstract roughly 300–400 characters, English abstract roughly 150–200 words, bilingual keywords, and the usual objective-method-result-conclusion content.
  - Used for: `genres-zh.md` Section 7 and `zh-08`; `genres-en.md` Section 7 and `en-04`. Authors should check the journal's current site before submission; these numbers are conventions, not hard requirements of all journals.

- **工程地质学报 (Journal of Engineering Geology), author guidelines.**
  - Checked for abstract structure (objective, method, result, conclusion), third-person phrasing, and guidance to avoid overusing "本文" in abstracts where the journal requires third person.
  - Used for: the third-person note in `genres-zh.md` and the abstract style in `zh-08`. Check current guidelines before submission.

## 4. Engineering practice, standards, and industry context

- **Ministry of Housing and Urban-Rural Development (MOHURD)** and the **National Public Service Platform for Standards Information** (国家标准全文公开系统): https://www.mohurd.gov.cn/ and https://openstd.samr.gov.cn/
  - Used to check designations, titles, and revision announcements for national and industry standards, including the 2024 editions of GB/T 50010-2010 and GB/T 50011-2010 (MOHURD announcement 2024 No. 62; effective 2024-08-01; titles changed from 规范 to 标准).
  - The standards table in `standards.md` is a routing aid compiled from official portals, announcements, and secondary summaries. Clause text was not copied, and clause numbers are deliberately absent.

- **Sector authorities**: Ministry of Transport (https://www.mot.gov.cn/), Ministry of Water Resources (http://www.mwr.gov.cn/), National Railway Administration (https://www.nra.gov.cn/), and professional press for highway (JTG), water (SL), and railway (TB) series.
  - Used to separate sector standard families and to flag editions that need verification, such as JTG F40-2004, the JTG/T H21-2011 bridge condition standard, and UK/US/European edition differences.

- **Chinese Academy of Engineering (2019).** 《中国建造2035战略研究》 (Research on China's Construction 2035 Strategy).
  - Used as background on the shift from volume-driven construction to quality, durability, and lifecycle performance. Not cited as a source of numerical criteria.

- **Standards edition caveats found during research**:
  - GB 50496-2018 (mass concrete): secondary summaries gave inconsistent numerical temperature and cooling-rate limits (for example 1.5 versus 2.0 °C/d). The skill therefore does not state a numeric limit from that standard; `zh-07` uses project-special-plan values and cites GB 50496-2018 only for the control framework.
  - GB/T 7714-2025 (bibliographic references): public announcement information indicates publication on 2025-12-02 and effectiveness on 2026-07-01, replacing GB/T 7714-2015. Venues may retain the 2015 rules during transition; writers should follow the target template.
  - JTG F40-2004: widely cited but the edition status was not confirmed from an official current list at the check date; flagged in `standards.md`.
  - International standards (ACI 318, AISC 360, AASHTO LRFD, Eurocodes): edition suffix, generation, and National Annexes vary by project and year; the skill requires verification instead of naming an edition from memory.

## 5. Patents, software copyright, and project news

- **Patent CN216379680U**, 一种深基坑支护安全智能监测系统 (utility model). https://patents.google.com/patent/CN216379680U/zh
  - Used to observe Chinese patent abstract conventions for monitoring systems: field sentence, component list, connection or working relationship, and effect tied to structure.
  - The fictional patent example `zh-09` is not based on this patent's claims and does not reproduce its technical solution.

- **Chinese software copyright registration records** in public listings (for example registration numbers in the form 2021SR0500149, 2023SR1528874, 2026SR1280622, 2019SR0891990).
  - Used only to observe the naming style of software modules and feature descriptions in Chinese software documentation and registration materials.
  - These records were seen in third-party listing pages, not queried in the official registration system. Ownership, current status, and bibliographic details were not independently verified, and nothing from them is cited as fact in the skill.

- **Shenzhen–Zhongshan Link (深中通道) public reporting**, used for `zh-11` (the only example based on public facts):
  - Opening: 30 June 2024 (trial operation from 15:00). Xinhua, "新华鲜报｜震撼！超级工程深中通道正式通车", http://www.news.cn/politics/20240630/84f342dd02cd48b7848ee3b4177578ce/c.html
  - Length and travel-time comparison: about 24 km; Shenzhen–Zhongshan journey reduced from about 2 hours to about 30 minutes; described as combining bridges, islands, tunnel, and underwater interchange. Xinhua (above) and Guangzhou Municipal Government, https://www.gz.gov.cn/zwfw/zxfw/jtfw/content/post_9729684.html
  - Project timeline: SASAC report says the project received feasibility approval in 2015, preliminary design approval and construction start in 2017, and completion acceptance on 16 June 2024: http://www.sasac.gov.cn/n2588025/n2588129/c31099590/content.html. The Greater Bay Area portal records first work on the west artificial island on 28 December 2016: https://www.cnbayarea.org.cn/homepage/ttdt/content/post_1249300.html. Because "start" depends on which milestone is counted, `zh-11` says only "建设历时约 7 年" ("construction took about seven years"), which matches public reports, and does not assert a single start date.
  - The engineering observations in `zh-11` (multi-structure interfaces, operational monitoring through typhoon season and Spring Festival travel) are commentary, not claims attributed to those sources.

## 6. Terminology and style cross-checks

- Chinese standard terminology was checked against standard titles and commonly used official designations, plus secondary terminology summaries. Examples: 截水帷幕 in JGJ 120-2012; 坍落度 not 塌落度; 混凝土强度等级 instead of 标号; 水胶比 when supplementary cementitious materials are used; 公路—I 级; 标准贯入试验 (SPT), 静力触探试验 (CPT), 低应变法, 声波透射法, 声测管.
- English false friends (foundation pit, concrete template, concrete pouring, water-cement ratio, pile bearing capacity, settlement amount) were checked against common usage in English geotechnical and structural writing, ASCE-style guidance, and FHWA reference manuals (FHWA-NHI-06-088/-06-089, FHWA-SA-02-054 / GEC No. 6).
- The rule sets in `style_rules.json` are editorial heuristics built from these observations. Thresholds (for example sentence length 60/32 soft limits) are project choices chosen to catch drafts that compress several claims into one sentence; they are not measured constants of human writing.

## 7. Access and evidence limitations

- Direct fetch of some publisher, standards-body, and journal pages was blocked, paywalled, or rate-limited. Where only snippets or secondary summaries were available, the skill uses the source for orientation, not for quoted clauses or numbers.
- The paired examples in `examples-zh.md` and `examples-en.md` are **fictional illustrative texts**, except `zh-11`, which uses public facts with attribution. Their measurements, borehole IDs, mix proportions, and results were invented to show writing moves and must not be used as engineering data.
- The "After" versions in the paired examples were revised until the bundled linter reported zero findings. That demonstrates consistency between the examples and the rule set. It is not an independent quality score, a human preference study, or evidence about AI detectors. See `docs/EFFECT.md`.
- Research for this version was not a systematic review. It sampled the sources above to build a practical writing skill. Users should add project-specific standards, terminology, and house style on top.
