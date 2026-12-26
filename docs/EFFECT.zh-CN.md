# 使用效果与评测说明

适用版本：Skill 与规则集 1.0.0（2026-12-26）。

本文说明这套 Skill 要改变土木工程文本的哪些地方、15 组中英文改写对照如何测量、这些数字能说明什么、不能说明什么，以及团队怎样用自己的真实文档做更严格的评测。英文版见 [EFFECT.md](EFFECT.md)。

先给结论：内置对照说明目标语体可以达到，内置检查脚本也能识别它针对的那些表层问题。这些对照不能证明任何模型使用 Skill 后都能写出总工水平的文字，不能证明读者会偏好每一篇改写，也不能证明文本能通过 AI 检测器。1.0.0 版本没有做受控盲评，也没有做 AI 检测器基准测试。

## 1. Skill 要改变什么

土木工程领域的 AI 腔，问题通常不在语法，而在没有人对内容负责：没有控制条件，没有实测值，没有具体对象，没有来源，没有后果，也没有现场能执行的动作。这套 Skill 同时处理五个层面。

| 层面 | 通用 AI 写法 | 目标专业写法 | 主要检查方式 |
| --- | --- | --- | --- |
| 起笔 | 先讲时代背景或重要价值 | 先给答案、判断、对象、周期或控制性问题 | 人工审阅；模板语和序数路标规则 |
| 技术内容 | 罗列影响因素，不说明机理 | 原因 → 机理 → 可观测现象 → 后果 → 控制措施 | 人工审阅与文体手册 |
| 具体性 | “显著提升”“有效改善”这类空泛程度词 | 对象、位置、数值、条件，或明确的占位符 | 人工审阅；量化锚点与空泛表达规则 |
| 依据与不确定性 | “严格按相关规范执行”，结论强于数据 | 说明依据类型，规范或计算可追溯，保留适用条件和不确定性 | 人工审阅；术语与情态动词指引 |
| 语体与结构 | 宣传语、公文腔、模板连接词、句长整齐、首先其次最后、结尾套话 | 平实的正式技术语体，句长随内容变化，结尾落在后果、限制或下一步 | 检查脚本的词表与结构规则，再经人工审阅 |

检查脚本只处理表层形式。它能标出“综上所述”或“it is worth noting”，但无法判断 26.8 mm 是否来自真实监测报告，也无法判断回灌建议对邻近建筑是否安全。事实完整性取决于三件事：Skill 的规则、模型是否遵守规则、具备资质的工程人员是否对照原始资料复核。

“说人话”不等于“说口语”。目标语体是总工或期刊审稿人不必为了语气而重写的正式技术文字：直接，有条件，有数据时给数据，没有数据时说明缺什么。

## 2. 对照语料

内置语料共 15 组：中文 11 组、英文 4 组。每组包含一个提示词、一段刻意写成通用 AI 风格的 `Before` 文本，以及按 Skill 规则改写的 `After` 文本。

| 编号 | 语言 | 文体 | 改写增加了什么 |
| --- | --- | --- | --- |
| zh-01 | 中文 | 技术问答 | 有效应力机理，砂层与黏性土响应差异，分条件控制措施，已发生沉降时的处置 |
| zh-02 | zh | 岩土勘察结论 | 地层与地下水，坑底控制性极限状态，指出缺少抽水试验 |
| zh-03 | zh | 基坑监测周报 | 周期与工况，极值及速率与预警值对比，给水管旁的控制断面，带触发条件的下周动作 |
| zh-04 | zh | 现浇板裂缝诊断 | 鉴别诊断，区分成因的检测项目，修复前先复核 |
| zh-05 | zh | 桥梁定期检查 | 按部件列病害和量测值，技术状况评定，限期处置 |
| zh-06 | zh | 隧道监控量测周报 | 变形速率与趋势，与掌子面距离的关系，加强支护和监测措施 |
| zh-07 | zh | 大体积混凝土技术交底 | 配合比与入模控制，测温布置与频次，项目专项方案控制值和超限处置 |
| zh-08 | zh | 中文期刊摘要 | 研究空白、模型与标定误差、定量结果、建议取值范围和适用条件 |
| zh-09 | zh | 专利摘要（仅文体） | 技术领域句、部件组成、布设关系、与结构挂钩的工作过程 |
| zh-10 | zh | 软件著作权文档 | 运行环境、模块划分、数据规则、人工确认预警、系统边界 |
| zh-11 | zh | 工程新闻（公开事实） | 可核实的通车事实，桥岛隧接口逻辑，运营期观察重点 |
| en-01 | en | Technical Q&A | 有效应力机理，砂与黏土响应差异，三项控制措施，累计值与速率双控 |
| en-02 | en | Geotechnical design memo | 备忘录格式，地层，桩基假设，施工风险，未做抽水试验的说明 |
| en-03 | en | Bridge inspection note | 检查条件、实测病害、技术状况等级、带期限和触发条件的处置 |
| en-04 | en | Journal abstract | 研究空白、模型与标定、计算值与实测值、敏感性占比、适用范围 |

阅读这些对照时需要注意：

- 除 `zh-11` 引用公开报道外，所有项目名称、钻孔、量测值、配合比、评定等级和计算结果均为虚构，只用于展示写法。`zh-11` 的来源链接记录在 [sources.md](../civil-engineering-humanizer/references/sources.md)。
- `Before` 文本由 Skill 作者编写，用来重现通用 AI 文本的典型套路，不是从某个模型采样得到的输出，也不是对真实作者的引用。
- `After` 文本按 Skill 工作流写成后，又经过多轮修改，直到内置检查脚本报告零问题。这里主动披露这一点，因为它直接影响下文数字的解读。
- 完整文本见 [examples-zh.md](../civil-engineering-humanizer/references/examples-zh.md) 和 [examples-en.md](../civil-engineering-humanizer/references/examples-en.md)，原始测量结果见 [evaluation/report.json](../evaluation/report.json)。

## 3. 指标与汇总结果

评测脚本用规则集 1.0.0 对每组 `Before` 和 `After` 分别运行 `scripts/style_lint.py`，再汇总。

| 指标 | 含义 |
| --- | --- |
| Error（错误） | 明确的术语错误或硬性规则违例，例如把“坍落度”写成“塌落度” |
| Warning（警告） | 模板语、空泛强调、模糊表达、宣传词或结构失衡 |
| Info（提示） | 层级较低的建议，例如句子偏长或缺少量化信息 |
| Flags（标记） | Error 与 Warning 之和；Info 单独统计 |
| Units（计量单位） | 中文按非空白字符数计，英文按单词数计，只统计数据正文，跳过代码与注释 |
| Flags/1000 units | 每千计量单位的标记数，用于消除篇幅差异 |
| 句长 CV | 句长标准差除以平均句长；数值低说明句子长短过于整齐 |
| 长句占比 | 超过该语言软上限的句子比例（中文 60 字，英文 32 词） |

规则集 1.0.0 的汇总结果：

| 指标 | 中文 Before | 中文 After | 英文 Before | 英文 After |
| --- | ---: | ---: | ---: | ---: |
| 案例数 | 11 | 11 | 4 | 4 |
| Error | 1 | 0 | 0 | 0 |
| Warning | 82 | 0 | 42 | 0 |
| Info | 18 | 0 | 8 | 0 |
| 问题总数 | 101 | 0 | 50 | 0 |
| Error + Warning | 83 | 0 | 42 | 0 |
| Units | 1,758 | 4,859 | 415 | 982 |
| 每千单位标记数 | 47.21 | 0.00 | 101.20 | 0.00 |
| 每千单位问题总数 | 57.45 | 0.00 | 120.48 | 0.00 |
| 平均句长（单位） | 32.657 | 34.673 | 16.143 | 18.777 |
| 平均句长 CV | 0.277 | 0.306 | 0.255 | 0.371 |
| 平均长句占比 | 0.026 | 0.000 | 0.000 | 0.000 |
| 每千单位连接词数 | 24.46 | 0.00 | 26.51 | 0.00 |
| 每千单位破折号数 | 0.00 | 0.21 | 0.00 | 0.00 |
| 标记率降幅 | 100.0% | | 100.0% | |

逐例结果（E/W/I 为 Error/Warning/Info，CV 为句长变异系数）：

| 编号 | Before E/W/I | After E/W/I | 每千单位标记 Before → After | CV Before → After | 长句占比 Before → After |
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

中文组唯一一个 Error 出现在 `zh-07`：通用 `Before` 文本把“坍落度”写成了“塌落度”。英文 `Before` 文本没有 Error，因为英文规则集中没有 error 级别的条目。

## 4. 怎样如实解读这些数字

这些结果能说明：

1. **每篇通用 `Before` 文本都有多处可识别的表层问题。** 最少的是 `zh-11`，4 条警告；多数案例有 6 到 11 条。它们正是 Skill 要清掉的内容：时代背景式开头、模板连接词、模糊权威、空泛价值判断和结尾套话。
2. **改写不是压缩。** 中文 `After` 的字符数是 `Before` 的 2.76 倍，英文单词数是 2.37 倍。两种语言的平均句长都略有上升，每千单位连接词数都降为零。增加的篇幅来自机理、条件、数据、处置和适用限制，这些内容都出自提示词或公开事实，不是注水。
3. **节奏在总体上更自然，但句长变异不是优化目标。** 中文平均句长 CV 从 0.277 升到 0.306，英文从 0.255 升到 0.371。中文有 5 个案例的 `After` CV 反而低于 `Before`（`zh-04`、`zh-06`、`zh-07`、`zh-08`、`zh-10`），但仍高于检查脚本的变异阈值，读起来更平稳是因为段落按功能组织。句长变化是诊断信号，不是越高越好。

这些结果不能说明：

- **这不是独立的质量评价。** `After` 文本经过修改，直到检查脚本报告零问题。100% 的降幅只说明内置示例与内置规则彼此一致，不能估计安装 Skill 带来的因果效果。换一位作者，同样可能写出很好的专业文字，却仍触发某条规则。
- **这不是大模型基准测试。** 没有对任何模型采样，没有设置对照组，`Before` 文本由 Skill 作者编写。这些数字只描述当前规则集下的这 15 组示例。
- **这不是 AI 检测器测试结果。** 检查脚本是确定性的词表加结构启发式规则，不是训练出来的分类器。本文不对 GPTZero、Turnitin、Originality.ai 或类似服务作任何判断。Liang 等（2023）发现，多款 GPT 检测器会把非英语母语者的英文作文误判为 AI 生成，而且结果对提示词和改写敏感；Russell 等（2025）发现，经常用大模型写作的人在未经专门训练的情况下，也能较准确地识别 AI 生成的英文非虚构文章。两边合起来看，结论很明确：追逐检测器分数不可靠，而通用文本在认真阅读的读者眼里就是扎眼的。这套 Skill 改善的是读者真正在意的内容与语体。
- **这不能证明工程内容正确。** 项目数据是虚构的，引用标准需要核实版本，示例中的计算和设计也没有经过独立复核。以某位工程师名义发出的每个数字和每条建议，责任仍在具备相应资质的工程师。

更准确的说法是：内置对照用具体改写展示了目标语体，规则集能标出对应通用文本里的表层套路。模型在真实工作中能否稳定写出这种文字，取决于模型、提示词、提供的资料和人工审阅，需要另行验证。

## 5. 真实文档的定性评分表

检查脚本数不出一个段落是否回答了问题、条件是否写对、处置建议是否安全。要评估真实文档，应直接评分。下表采用 5 分制，只给出 1、3、5 分的锚点，2 分和 4 分介于相邻锚点之间。

| 维度 | 要回答的问题 | 1 分 | 3 分 | 5 分 |
| --- | --- | --- | --- | --- |
| 起笔 | 开头是否给了读者可用的信息？ | 先讲时代背景、重要意义或空泛背景 | 点到了主题，有一定内容，但判断或答案出现较晚 | 前两句内给出答案、判断、控制性问题或具体对象 |
| 具体性 | 论断是否落在具体对象和数值上？ | 全是泛称和程度词，没有量测值或位置 | 有部分具体信息，但关键论断仍抽象 | 每个关键论断都有对象，并给出数值、条件、位置或明确的占位符 |
| 机理 | 是否解释技术原因，而不是罗列因素？ | 只列因素，没有因果联系 | 有部分因果联系 | 形成原因 → 机理 → 可观测现象 → 后果 → 控制的链条，并说明改变结论的条件 |
| 依据与不确定性 | 读者能否看出每条结论从哪来？ | 只写“相关规范”，或结论强于数据 | 给出了部分来源或数字，但情态和适用范围含糊 | 依据类型清楚，规范、计算、实测和判断可区分，不确定性和适用限制保留 |
| 可执行性 | 现场能否照建议执行？ | “加强监测”“采取有效措施” | 说了动作，但没有时间、频次、触发条件或验收标准 | 对象 + 动作 + 时间或频次 + 触发值或验收值 |
| 术语、单位与情态 | 用词是否准确、符合专业习惯？ | 使用现场简写或英文假朋友（如把“基坑”译成 foundation pit）；单位混乱 | 基本使用标准术语，单位或情态有轻微不一致 | 术语标准，单位和符号统一，缩略语首次出现时给出全称，应/宜/可或 shall/should/may 使用准确 |
| 结构与文体 | 是否符合该文体的实际用途？ | 首先其次最后、堆砌要点或结尾套话；结构与文体不匹配 | 能读，但章节顺序套路化，标题帮助不大 | 符合文体惯例，每段只承担一个功能，标题、要点或表格只在文体需要时使用 |
| 事实完整性 | 每个事实能否追溯到来源？ | 编造或改动数值、日期、试验、条款或文献 | 保留了给定事实，但没有标出缺失项 | 给定事实原样保留，缺失项明确标注，不编造细节，不暗示不存在的经历 |

### 建议的盲评流程

1. 按最关心的语言和文体组合，各选至少 30 份真实文档，例如 30 份中文基坑监测周报和 30 份英文岩土备忘录。原始版本与基于同一资料的 Skill 改写版本配成对。
2. 找两位未参与写作的资深工程师或审稿人。隐藏版本信息（原文或改写），随机打乱顺序，去掉能暴露来源的元数据。
3. 看文本之前先登记评分表、样本量和判定规则。先让两人共同试评少量文本，对齐各档锚点，再独立评分。
4. 报告各维度的中位数和分布，不要只报均值；报告评分者一致性，例如 Krippendorff's alpha 或组内相关系数，并附上分歧案例。
5. 如果文档最终要进入真实审稿流程，同时记录可操作指标：从提交到通过的时间、审稿人关于表达清晰度的意见条数、审后稿与终稿之间的编辑距离。这些指标往往比风格评分更有说服力。
6. 不要把 AI 检测器分数当作主要指标。如果确实要用，只能作为不可靠的次要观察，并记录检测工具名称和日期。

企业内部质量团队做一次 50 至 100 份文档的单盲对比是可行的，结论会比本文任何数字都更接近实际使用价值。

## 6. 改写示例

以下 4 组均为虚构示例：`zh-01`、`zh-03` 展示中文，`en-01`、`en-04` 展示英文。其余对照见示例文件。

### 6.1 中文技术问答：`zh-01`

**提示词：** 基坑降水为什么会引起周边建筑沉降？现场怎么控制？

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

改了什么：`Before` 先讲主题重要，再把三个因素写成“首先、其次、最后”，然后开“加强监测”的方子，最后落到工程价值。`After` 第一句就给出有效应力机理，并说明哪些条件会让沉降更明显；用一条近似估算把应力变化量化；区分砂层和黏性土的响应差异；控制措施按条件选择，能截断就优先截水帷幕，截不住再设回灌井，坑内降水分区分层分阶段。最后一段处理已经发生沉降的情况，并挡住“只看裂缝宽度”这个常见捷径。示例中的沉降预警要求挂在 GB 50497-2019 名下，没有编造条款号。

### 6.2 中文监测周报：`zh-03`

**提示词：** 根据本周监测数据写一份基坑监测周报的结论与下周建议（数据为示例）。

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

改了什么：`Before` 说“各项指标均处于安全范围内”，然后建议“加强监测”。`After` 先交代监测周期和施工进展，再给出最大测斜值以及控制断面与预警值的对比，说明墙后 6.0 m 处有一根给水管，因为这根管决定了该断面的分量；把原有稳定裂缝和新增裂缝分开写；结尾给出下周动作、加密布点位置和触发值。结论没有超出数据：围护墙累计位移达到预警值的 67%，文本如实写出，没有据此宣布基坑安全。

### 6.3 英文技术问答：`en-01`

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

改了什么：`Before` 用六个套话把“降水引起沉降”这一个有效信息包起来。`After` 先讲有效应力机理，再区分砂层即时响应和黏土滞后固结，列出决定沉降量级的因素；给出三项控制措施，并说明各自适用条件；要求累计值和速率双控；解释“小而持续”的沉降与“较大但已稳定”的沉降不是一回事。原来空泛的“strictly comply with relevant codes”换成了具体监测要求，最后一段区分先做和后做的处置。

### 6.4 英文期刊摘要：`en-04`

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

改了什么：`Before` 声称受到关注、采用整体方法、显著提高精度、具有变革潜力，却没有给出一个可核验的结果。`After` 用一句话点出研究空白，交代模型、标定试验和几何条件，报告标定误差以及计算值与实测值，解释差值来源，给出各因素的敏感性占比和开挖分块分层后的效果，最后说明适用范围和仍需验证的内容。它也没有把提出的应力释放比包装成已经验证的指标。

## 7. 局限与失效情形

- **检查脚本看不懂意思。** 它检查词表、句长、段长、要点比例、破折号密度、连接词密度和序数路标。一段事实错误的文字可能零问题，一段精确的技术文字也可能误报。因此 Skill 明确要求：如果被标记的词恰好是准确的技术或法律用语，应保留，例如带 p 值的“显著”、critical section、robust optimisation、规范条文中的 shall。
- **结构阈值因文体而异。** 检查表和巡检记录本来就适合用要点，摘要里出现较长句子也可能合理。脚本输出的是提示，结构类警告要结合文体手册判断，不能机械照改。
- **逐例数字绑定规则集 1.0.0 和这 15 组示例。** 修改 `style_rules.json`、示例或阈值，结果都会变；用 `--rules` 传入自定义规则后又是一个结果。这些数字不应被当作跨版本不变的常数引用。
- **`After` 文本是对着检查脚本调过的。** 这带来循环论证的风险：示例只能说明规则和文本可以调成一致，不能证明规则覆盖了专业写作的全部要素。真实文档可能写得很好却触发规则，也可能零问题却内容空洞。
- **这是指令包加参考资料，不是微调后的模型。** 效果取决于宿主模型、系统提示、上下文长度、用户提示，以及模型是否读取了相关参考文件。模型可能不读参考，可能把规则用过头，也可能在事实完整性条款面前仍然编出看似合理的数值。输出必须由具备资质的工程人员对照原始资料复核。
- **标准会更新。** [standards.md](../civil-engineering-humanizer/references/standards.md) 记录的是 2026-12-26 核实的标准名称和版本，凡二手资料互相矛盾的地方，刻意不写条款号，也不写数值限值。引用标准前应确认现行版本、地方修订和项目专用技术条件。Skill 不能替代规范原文，也不能替代设计验算。
- **土木子领域覆盖不均。** 示例集中在岩土、结构、桥梁、隧道、监测、混凝土材料和施工技术交底，另有摘要、专利、软件文档和工程新闻。水利、铁路、海上工程和水工结构主要依靠通用规则、术语表和标准索引，没有专门的改写案例。英文只有 4 组示例，中文有 11 组。
- **不构成法律、专利或合规意见。** 专利摘要和软件著作权示例只示范文体，不界定权利要求保护范围，也不判断发明人资格、可版权性或监管合规。
- **学术与职业诚信。** 用这套 Skill 改善表达是正当用途；用来伪造数据、隐瞒实际贡献或违反署名规则，可能触犯期刊、学校和合同要求。使用时应遵守目标期刊、单位和项目的披露规定。

## 8. 复现结果

在仓库根目录用 Python 3.10 及以上版本运行：

```bash
# 打印第 3 节的逐例 Markdown 报告
python tools/evaluate_examples.py --format markdown

# 重新生成机器可读报告
python tools/evaluate_examples.py --format json --out evaluation/report.json

# 检查 Skill 结构、frontmatter、规则格式和文件引用
python tools/validate_skill.py civil-engineering-humanizer

# 运行单元测试
python -m unittest discover -s tests -v

# 在 dist/ 生成确定性的 Skill 压缩包
python tools/package_skill.py
```

`evaluate_examples.py` 在任一 `After` 文本存在 error 或 warning 时返回状态码 1，在 Skill 目录或示例文件无法读取时返回 2。校验、评测、测试和打包命令也会在 GitHub Actions 的 Python 3.10、3.12、3.13 环境中运行，配置见 [.github/workflows/ci.yml](../.github/workflows/ci.yml)。

## 9. 资料来源

示例设计和上述结论边界参考了 [sources.md](../civil-engineering-humanizer/references/sources.md) 记录的研究与行业资料。主要文献：

- Zhu, J., Wang, M., Yang, E., Nie, J., Wang, Y., Yue, Y., & Yang, L. (2023). 人工智能生成语言与人类语言对比研究——以ChatGPT为例. *Proceedings of CCL 2023*, 523–534. https://aclanthology.org/2023.ccl-1.46/
- Russell, J., Karpinska, M., & Iyyer, M. (2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. *Proceedings of ACL 2025 (Volume 1: Long Papers)*, 5342–5373. https://aclanthology.org/2025.acl-long.267/
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
- Wikipedia contributors. Signs of AI writing. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing（研究期间仅通过搜索摘要访问）
- ASCE Author Center, https://ascelibrary.org/；住房和城乡建设部, https://www.mohurd.gov.cn/；国家标准全文公开系统, https://openstd.samr.gov.cn/
- 中国工程院（2019）.《中国建造2035战略研究》
- `zh-11` 使用的深中通道公开报道，链接列于 `sources.md`
