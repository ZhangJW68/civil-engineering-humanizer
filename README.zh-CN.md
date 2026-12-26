# 土木工程专业写作 Skill（Civil Engineering Humanizer）

一套面向各类大语言模型与智能体的通用土木工程写作 Skill，可通过宿主平台的 Skill 机制或自定义指令、文件加载等方式使用。它以执业工程师或研究人员的口吻改写和起草中英文专业文本：去掉模板腔与套话，同时保留事实、数值、标准、情态和文献引用。

[English](README.md) | 简体中文

版本 1.0.0 · 规则集 1.0.0 · 核对日期 2026-12-26

## 为什么需要这个 Skill

让通用大模型写一段岩土勘察结论、监测周报或论文摘要，经常会得到这样的文字：

> 在当今快速发展的时代，随着城市地下空间开发不断推进，基坑降水扮演着至关重要的角色。……建议加强监测，确保施工安全。综上所述，科学合理的降水方案具有重要的工程价值。

语法没有问题，缺的是工程上的可问责性：没有机理，没有控制条件，没有实测值，没有后果，也没有现场能执行的动作。英文里同样的问题表现为时代背景开头、"it is worth noting"、"strictly comply with relevant codes and standards"，以及 "paves the way for" 式结尾。

本仓库把资深土木工程师和研究人员的实际写法整理成一套通用 Skill，不绑定特定大模型、智能体或开发平台：

- **写作标准**：以判断、条件、证据、后果、动作为核心，配套严格的事实完整性规则。
- **参考资料**：中英文 AI 腔诊断、专业术语、11 类文体手册与常见错误、标准索引，以及 15 组改写对照。
- **确定性检查脚本**：标出表层套路，便于模型和用户用同一套口径复核草稿。
- **校验、评测与打包工具**：附单元测试和 GitHub Actions 持续集成。

这套 Skill 不承诺“100% 像人写的”，不是绕过 AI 检测器的工具，也不声称任何检测器分数。它改善的是资深工程师和期刊审稿人真正在意的具体性、论证和语体。完整评测讨论见 [docs/EFFECT.zh-CN.md](docs/EFFECT.zh-CN.md)，其中说明了内置数字能说明什么、不能说明什么。

## 包含内容

| 组成 | 位置 | 用途 |
| --- | --- | --- |
| Skill 入口 | `civil-engineering-humanizer/SKILL.md` | Frontmatter、核心标准、事实完整性规则、工作流、模式、硬性规则、输出约定 |
| 风格参考 | `references/style-rules-zh.md`、`style-rules-en.md` | AI 腔诊断、坏句到好句的改法、避免过度改写的提示 |
| 术语表 | `references/terminology-zh.md`、`terminology-en.md` | 标准术语、现场简写、英文假朋友、单位与缩略语 |
| 文体手册 | `references/genres-zh.md`、`genres-en.md` | 11 类文体，从技术问答、监测周报到摘要、专利、软件文档和工程新闻，另附常见错误 |
| 改写对照 | `references/examples-zh.md`、`examples-en.md` | 11 组中文、4 组英文 Before/After 案例 |
| 标准索引 | `references/standards.md` | 2026-12-26 核对的标准名称与版本说明，附核实提示 |
| 研究笔记 | `references/sources.md` | 规则背后的论文、期刊作者指南、标准平台、专利与新闻来源 |
| 规则集 | `references/style_rules.json` | 48 条中文规则、42 条英文规则及结构阈值 |
| 检查脚本 | `scripts/style_lint.py` | 仅用 Python 3.10+ 标准库的启发式检查器，支持 text、Markdown、JSON 输出 |
| Skill 校验器 | `tools/validate_skill.py` | 检查 frontmatter、命名、行数限制、文件引用、规则格式和脚本编译 |
| 对照评测脚本 | `tools/evaluate_examples.py` | 对全部对照案例运行检查脚本并汇总指标 |
| 打包工具 | `tools/package_skill.py` | 生成只含 Skill 目录的确定性 zip 压缩包 |
| 测试与 CI | `tests/`、`.github/workflows/ci.yml` | 62 个单元测试，以及 Python 3.10、3.12、3.13 工作流 |

## 仓库结构

```text
.
├── civil-engineering-humanizer/          # 自包含的通用 Skill 目录，可导入支持 Skill 的大模型或智能体平台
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

`README.md` 等仓库文档必须放在 `civil-engineering-humanizer/` 外面。Skill 目录只保留 `SKILL.md`、`references/` 和 `scripts/`。

## 环境要求

- 支持加载 Skill 或自定义指令包的大语言模型/智能体平台；本 Skill 不绑定特定模型或平台。对于未提供原生 Skill 机制的平台，可按其支持的文件、上下文或自定义指令加载方式导入 `SKILL.md` 及所需参考文件。
- Python 3.10 或更高版本，仅检查脚本和工具需要。全部使用标准库，没有第三方依赖，不需要 API Key。
- 运行时不需要联网。

## 安装

如果宿主平台同时支持项目级和用户级 Skill，可按需要选择安装范围。将整个 `civil-engineering-humanizer` 目录导入宿主平台指定的 Skill 目录；目录名建议保持为 `civil-engineering-humanizer`。不同平台的目录位置和导入方式不同，以下命令中的目录变量需要替换为宿主平台实际提供的路径。对于不支持原生 Skill 目录的平台，可通过其自定义指令、知识库或文件上下文功能加载该目录中的 `SKILL.md` 和相关参考文件。

### 项目级安装

在克隆下来的仓库根目录执行。将示例中的 `<项目级 Skill 目录>` 替换为宿主平台在当前项目中指定的 Skill 目录。

PowerShell：

```powershell
$SkillDir = "<项目级 Skill 目录>"
New-Item -ItemType Directory -Force $SkillDir | Out-Null
Copy-Item -Recurse -Force .\civil-engineering-humanizer $SkillDir
```

Git Bash、macOS 或 Linux：

```bash
SKILL_DIR="<项目级 Skill 目录>"
mkdir -p "$SKILL_DIR"
cp -R civil-engineering-humanizer "$SKILL_DIR/"
```

### 用户级安装

将示例中的 `<用户级 Skill 目录>` 替换为宿主平台在当前用户范围内指定的 Skill 目录。

PowerShell：

```powershell
$SkillDir = "<用户级 Skill 目录>"
New-Item -ItemType Directory -Force $SkillDir | Out-Null
Copy-Item -Recurse -Force .\civil-engineering-humanizer $SkillDir
```

Git Bash、macOS 或 Linux：

```bash
SKILL_DIR="<用户级 Skill 目录>"
mkdir -p "$SKILL_DIR"
cp -R civil-engineering-humanizer "$SKILL_DIR/"
```

升级时用新副本替换宿主平台 Skill 目录中的已有目录。删除或重命名旧目录之前先备份本地改动，避免残留旧版参考文件。装完后确认宿主平台指定的 Skill 目录下存在 `civil-engineering-humanizer/SKILL.md`，没有套成 `civil-engineering-humanizer/civil-engineering-humanizer/SKILL.md` 这样的双层目录。

### 启用与检查

导入后，按照宿主平台提供的方式刷新、启用或重新加载 Skill。若平台提供 Skill 列表，可在列表中确认 `civil-engineering-humanizer` 已正确加载。

列表里没有出现时，检查平台要求的导入路径和目录层级，并按平台说明重新加载或重启宿主应用。也可以用 `python tools/package_skill.py` 生成 zip，再通过宿主平台支持的导入方式上传或解压 `dist/civil-engineering-humanizer.zip`；确保导入后的目录中直接包含 `SKILL.md`、`references/` 和 `scripts/`。

## 使用方法

显式调用时，在宿主平台中选择或调用 `civil-engineering-humanizer`，并说明模式和语言。例如：

```text
调用 civil-engineering-humanizer，模式为 rewrite，语言为 zh。

[在此粘贴草稿、笔记、数据或审阅要求]
```

模式和语言参数都可以省略。默认模式为 `rewrite`，默认语言跟随原文。不同平台的 Skill 调用语法可能不同；若宿主平台支持斜杠命令或快捷调用，也可按其要求使用对应形式。与描述匹配的自然语言请求也可能自动触发这套 Skill。

### 常见调用

| 目标 | 命令 | 需要提供 | 返回内容 |
| --- | --- | --- | --- |
| 润色已有中文文本 | 调用 `civil-engineering-humanizer`，模式 `rewrite`，语言 `zh` | 粘贴草稿，以及必须保留的事实 | 只返回最终文本；缺失事实用占位符留在正文中，必要时在末尾附最多 3 条 `待核实：` |
| 诊断英文草稿 | 调用 `civil-engineering-humanizer`，模式 `diagnose`，语言 `en` | 粘贴草稿 | 按维度分组的问题、原句引用、具体改法、最优先的 5 项，以及 1 至 2 句改写示例 |
| 根据资料起草 | 调用 `civil-engineering-humanizer`，模式 `compose`，语言 `zh` | 粘贴笔记、数据或计算结果 | 按目标文体写成的新稿；缺失事实用占位符，稿后附最多 3 个关键问题或假设 |
| 提交前审阅 | 调用 `civil-engineering-humanizer`，模式 `review`，语言 `en` | 粘贴草稿，说明目标期刊、规范或用途 | 按严重程度排序的问题，事实与规范风险同文风问题分开列出，附原句和改法；不签发合规结论 |
| 自然语言触发 | 直接描述需求 | “用总工能直接发出去的语气改一下这段基坑监测周报，数字、测点编号和结论不要动：……” | 自动选中该 Skill 时，按 rewrite 的输出约定返回 |

### 四种模式

| 模式 | 行为 | 输出约定 |
| --- | --- | --- |
| `rewrite`（默认） | 保留原意、范围、技术结论，通常保留结构；结构本身导致问题时才重组。只在原文有依据的地方补充专业论证。 | 只给最终文本，不加“以下是改写版本”之类的开场白。占位符留在正文中。必要时在末尾附最多 3 条 `待核实：` 或 `To verify:`。 |
| `diagnose` | 先说明问题在哪，再示范改法。按模板语、模糊证据、缺失条件、术语、结构、文体适配分组。 | 问题分组、原句引用与具体改法、最优先的 5 项、1 至 2 句改写示例；运行过检查脚本时附上计数。未要求时不改写全文。 |
| `compose` | 根据提供的资料，按文体手册起草新文本。 | 按要求格式给出草稿；缺失事实用占位符；稿后分开列出最多 3 个关键问题或假设。 |
| `review` | 以资深工程师或期刊审稿人的角度审阅：先查事实、一致性和可追溯性，再查技术逻辑、情态、清晰度与文风。 | 按严重程度列出问题，每条附引用或位置和改法；事实与规范风险同文风问题分开；不认证合规或结构安全。 |

### 参数与规则细节

- **语言 `zh` / `en`**：强制输出语言。未指定时按原文的主要语言改写，必要时保留另一种语言的关键术语。中英混合草稿按主要叙述语言处理。
- **缺失事实**：中文写 `[待补：...]`，英文写 `[TBD: ...]`，不拿看似合理的数值填补。只有答案会改变结论或导致草稿无法使用时才提问，且最多 3 个关键问题。
- **标准与数值**：原文给出的每个数字、单位、标高、里程、标准号及不确定性原样保留。不凭记忆写条款号、版本号或限值；版本不确定时写 `（按现行版本核实）` 或 "(verify current edition)"。
- **证据类型**：规范规定、计算结果、现场实测、经验判断、待核实，以及 code requirement、calculation、field measurement、engineering judgement、to be verified 保持区分。应/不应、宜/不宜、可、能、可能与 shall/should/may/can/might 等情态不随意加重或弱化。
- **事实完整性**：不编造项目数据、试验、条款、文献、引语或个人现场经历，也不声称做过未实际进行的检查、试验或计算。

## 改写前后速览

完整示例与逐例分析见 [docs/EFFECT.zh-CN.md](docs/EFFECT.zh-CN.md)（英文版：[docs/EFFECT.md](docs/EFFECT.md)）。下面两段节选自 `zh-01` 和 `en-01`。

**中文（`zh-01`，基坑降水与周边建筑沉降技术问答）**

Before：

> 在当今快速发展的时代，随着城市地下空间开发不断推进，基坑降水扮演着至关重要的角色。降水会引起周边建筑沉降，这是多种因素共同作用的结果。首先，降水导致地下水位下降；其次，土体有效应力增加；最后，土体发生固结沉降。因此，应采取有效措施，建议加强监测，确保施工安全，并显著降低对周边建筑的影响。综上所述，科学合理的降水方案具有重要的工程价值。

After（第一段与末段）：

> 降水引起周边建筑沉降，核心是水位下降后土中有效应力增加、土层被压密，降水井离建筑近、截水帷幕不封闭或降深过快时最明显。按有效应力原理，水位每下降 1 m，原水位以下土体的有效应力约增加 10 kPa。砂层压缩性小、响应快；黏性土层压缩性大，沉降滞后于水位变化，抽水停止后还会继续发展。
>
> ……
>
> 如果已经出现沉降，先暂停或回减抽水，查清压缩层埋深、厚度与水位降深的关系，再判断是否需要回灌或注浆抬升，不要只凭裂缝宽度下结论。

**英文（`en-01`，基坑降水技术问答）**

Before：

> In today's rapidly evolving landscape, deep excavations play a pivotal role in urban development. In recent years, groundwater control during deep excavation has attracted increasing attention. It is worth noting that settlement of adjacent buildings is caused by various factors, and effective measures should be taken to ensure structural safety. Specifically, dewatering lowers the groundwater table, which leads to consolidation of the soil. Moreover, the increase in effective stress causes settlement of the surrounding ground. Therefore, it is crucial to strictly comply with relevant codes and standards. In conclusion, a holistic approach is needed to mitigate the risks and ensure the safety of adjacent buildings.

After（第二段）：

> For a building on spread footings near the excavation, three controls matter. A cutoff wall that penetrates a low-permeability stratum limits the drawdown radius. If a full cutoff is not feasible, recharge wells between the excavation and the building can hold the water level near its original elevation. Pumping in stages and limiting the rate of drawdown reduces the peak hydraulic gradient and gives monitoring time to respond.

两组都是示例：项目数据为虚构，中文案例只引用 GB 50497-2019 关于累计值和速率双控的监测要求，没有编造条款号。改掉的不只是句子长短，而是把价值判断换成机理、具体对象、条件、数值和动作。

## 工作方式

Skill 内部按六步处理，只输出当前模式要求的内容：

1. **判断任务**：模式、语言、文体、读者、篇幅和格式。
2. **锁定事实**：提取实体、数值、单位、日期、位置、标准、引用和已有占位符；标清哪些是实测、计算、规定、假设和判断。
3. **默默诊断**：检查词汇层面的 AI 腔、结构、论证质量、具体性、术语和文体适配，只加载需要的参考文件。
4. **按专业写法改写**：问答和简报先给答案或判断；建立“原因 → 机理 → 可观测现象 → 后果 → 控制”的链条；给论断补条件或数值；情态用准；句长随内容变化；要点和表格只在文体需要时保留。
5. **发送前核验**：有 shell 权限时运行 `scripts/style_lint.py`，把结果当作提示而非判决；逐项核对数字、单位和引用；用评审会标准反问自己：“这个数从哪来？”“适用于什么条件？”
6. **按输出约定交付**：不暴露内部检查表、思维过程，也不在 rewrite 结果里附检查脚本输出。

参考文件按需加载：短回答通常只需要一个风格文件、一个术语文件和一个文体小节。长报告先读对应文体章节，再读术语；只有双语输出时才同时加载中英文两个风格文件。完整路由表见 `SKILL.md`。

### 内置参考资料

| 文件 | 何时加载 |
| --- | --- |
| `references/style-rules-zh.md` / `style-rules-en.md` | 诊断 AI 腔、结构套路、坏句改法和过度改写风险 |
| `references/terminology-zh.md` / `terminology-en.md` | 选择标准术语，纠正现场简写或英文假朋友，规范单位和缩略语 |
| `references/genres-zh.md` / `genres-en.md` | 起草或改写具体文体：技术问答、岩土结论、监测简报、设计说明、施工方案、检测鉴定、摘要、专利摘要、软件文档、技术报告、工程新闻 |
| `references/examples-zh.md` / `examples-en.md` | 对照完整 Before/After 案例校准语感 |
| `references/standards.md` | 判断适用的标准类别和编号，了解引用前需要核实什么 |
| `references/sources.md` | 查规则的出处、资料获取限制和版本说明 |
| `references/style_rules.json` | 运行或自定义检查脚本 |

标准索引的核对日期为 **2026-12-26**。凡二手资料互相矛盾或无法确认的地方，文件刻意不写条款号和数值限值，并标出了需要重新核实的版本，例如 JTG F40-2004 和部分国际标准。正式出文前，应确认现行版本、地方修订和项目专用技术条件。

## 检查脚本、校验、评测与打包

所有工具只用 Python 标准库，统一以 UTF-8 读写。

### 运行检查脚本

在仓库根目录执行：

```bash
# 中文草稿，纯文本问题列表
python civil-engineering-humanizer/scripts/style_lint.py draft-zh.md --lang zh

# 英文草稿，Markdown 报告，出现警告即返回 1
python civil-engineering-humanizer/scripts/style_lint.py draft-en.md --lang en --format markdown --fail-on warning

# 从标准输入读取，输出 JSON，任何问题都不导致失败
python civil-engineering-humanizer/scripts/style_lint.py --lang auto --format json --fail-on never < draft.txt

# 使用自定义规则文件并显示全部问题
python civil-engineering-humanizer/scripts/style_lint.py draft.txt --rules my-rules.json --max-findings 0
```

也可以进入 Skill 目录后运行 `python scripts/style_lint.py ...`。

| 选项 | 取值 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `PATH ...` | 文件路径或 `-` | 标准输入 | 可以一次传多个文件 |
| `--lang` | `auto`、`zh`、`en` | `auto` | 中文字符不少于 10 个，且中文字符数 × 4 不小于英文单词数时判为中文 |
| `--format` | `text`、`markdown`、`json` | `text` | JSON 包含路径、语言、截断标记、问题列表、汇总和指标 |
| `--fail-on` | `error`、`warning`、`info`、`never` | `error` | 控制是否返回状态码 1；问题仍会输出 |
| `--rules` | 文件路径 | 内置 `references/style_rules.json` | 自定义规则集 |
| `--max-findings` | 整数，`0` 表示全部显示 | `200` | 发生截断时会在 JSON 中标记 |

退出码：`0` 表示没有达到 `--fail-on` 阈值的问题；`1` 表示达到阈值；`2` 表示路径、编码、规则文件或参数有误。

检查脚本在词汇检查时会跳过围栏代码块、行内代码和 HTML 注释，避免把代码当正文。每条问题给出规则 ID、类别、严重程度、行号、列号、说明、修改建议和摘录。具体类别随语言而异，包括模板语、空泛强调、模糊表达、宣传词、术语、模糊限制、句法、结构、标点和内容规则。

检查脚本只是编辑辅助。它不判断文本是否由 AI 生成，不判断事实是否正确，也不能代替工程审阅。被标记的词如果恰好是准确的技术或法律用语，应当保留，例如带 p 值的“显著”、critical section、robust optimisation，或规范条文中的 shall。

### 校验、测试、评测与打包

在仓库根目录执行：

```bash
# 运行测试（v1.0.0 共 62 个）
python -m unittest discover -s tests -v

# 校验 Skill 目录（frontmatter、命名、行数、引用、规则格式、脚本编译）
python tools/validate_skill.py

# 以 Markdown 输出对照评测
python tools/evaluate_examples.py --format markdown

# 重新生成机器可读的评测报告
python tools/evaluate_examples.py --format json --out evaluation/report.json

# 生成 dist/civil-engineering-humanizer.zip
python tools/package_skill.py
```

- `validate_skill.py` 通过时返回 0，有错误时返回 1。警告用于提示非致命问题，例如 Skill 目录里出现了缓存目录。它还会检查 Skill 内是否混入禁止的文档（`README.md`、`CHANGELOG.md`、`INSTALLATION_GUIDE.md`）或未处理的标记。
- `evaluate_examples.py` 在任一 After 示例存在 error 或 warning 时返回 1，在 Skill 目录或示例文件无法读取时返回 2。选项有 `--skill-dir`、`--format text|markdown|json`、`--out FILE`、`--quiet`。
- `package_skill.py` 只打包 `civil-engineering-humanizer/` 目录，条目排序，时间戳和文件权限固定，使用 deflate 压缩，排除缓存、操作系统文件和编辑器临时文件。相同输入两次构建的字节完全一致。默认输出 `dist/civil-engineering-humanizer.zip`，该目录已被 `.gitignore` 忽略；选项有 `--skill-dir`、`--out`、`--quiet`。
- GitHub Actions 会在推送到 `main` 和提交拉取请求时，用 Python 3.10、3.12、3.13 运行测试、校验、评测和打包，并把 zip 作为工作流产物上传。

## 效果摘要

用规则集 1.0.0 对 15 组对照运行检查脚本，汇总结果如下：

| 指标 | 中文 Before → After（11 组） | 英文 Before → After（4 组） |
| --- | --- | --- |
| Error + Warning | 83 → 0 | 42 → 0 |
| 每千单位标记数 | 47.21 → 0.00 | 101.20 → 0.00 |
| 计量单位（字符 / 单词） | 1,758 → 4,859 | 415 → 982 |
| 每千单位连接词数 | 24.46 → 0.00 | 26.51 → 0.00 |
| 平均句长 CV | 0.277 → 0.306 | 0.255 → 0.371 |
| 长句占比 | 0.026 → 0.000 | 0.000 → 0.000 |

这些数字要这样看：

- `After` 文本经过修改，直到检查脚本报告零问题。100% 的降幅只说明示例与规则集彼此一致，不是独立的质量评分、模型基准测试，也不能说明 AI 检测器的表现。
- 改写增加了实质内容：机理、条件、数值、动作和适用限制。中文字符数变为原来的 2.76 倍，英文单词数变为 2.37 倍，并不是靠把句子改短取得的效果。
- 15 组都是示例。除 `zh-11` 依据深中通道公开报道外，所有项目数据均为虚构。
- v1.0.0 没有做受控盲评。[docs/EFFECT.zh-CN.md](docs/EFFECT.zh-CN.md) 给出了 5 分制评分表、面向真实文档的盲评流程、逐例指标和详细局限；英文版见 [docs/EFFECT.md](docs/EFFECT.md)。

## 自定义

- **院内术语与写法**：按专业需要修改 `civil-engineering-humanizer/references/terminology-*.md`、`style-rules-*.md` 或 `genres-*.md`。代码、脚本提示和注释保持英文。
- **自定义检查规则**：复制 `references/style_rules.json` 后修改副本，或直接修改内置文件。词表规则用 `"phrases"`，正则规则用 `"regex"`，可加 `"flags": "i"`。每条规则的 ID 必须唯一并以 `zh.` 或 `en.` 开头，类别和严重程度必须合法，`message` 和 `suggestion` 不能为空。独立副本用 `--rules my-rules.json` 传入。
- **阈值**：`style_rules.json` 顶层的 `thresholds` 控制句子软硬上限、段长、句长 CV 下限、要点比例、破折号与连接词密度、序数路标数量和量化锚点检查。中文用 `min_chars_for_anchor_check`，英文用 `min_words_for_anchor_check`。
- **标准信息**：更新 `references/standards.md` 时写清核对日期和来源。不要凭记忆补条款号或数值限值，不确定时保留“按现行版本核实”的提示。
- **修改规则、示例或参考资料之后**：重新运行校验和测试，生成新的 `evaluation/report.json`；规则集或示例有变化时，同步更新 `docs/EFFECT*.md` 中的数字，并重新打包。

## 局限与负责任使用

- **不是绕过 AI 检测器的工具。** 不承诺也不追求检测器分数。检测器本身不可靠，还可能歧视非英语母语作者；经常使用大模型的人也能看出通用文本的套路。目标是让工程文字更专业，而不是伪装。
- **必须人工审阅。** 这是一套指令包，不是微调后的模型，效果取决于宿主模型、提示词、上下文和提供的资料。正式出文前，应逐项核对数字、单位、标准版本、引用和结论是否与原始资料一致。
- **示例数据为虚构。** 对照案例中的量测值、钻孔、配合比、评定等级和计算结果都是为了展示写法编出来的，只有 `zh-11` 使用公开事实。不得当作工程数据引用。
- **标准会更新。** `references/standards.md` 记录的是 2026-12-26 核对的结果，未核实的条款号和限值一律不写。应确认现行版本、地方修订和项目技术条件；这套 Skill 不能替代规范原文或设计验算。
- **覆盖不均。** 案例以岩土、结构、桥梁、隧道、监测、混凝土和施工交底为主，另有摘要、专利、软件文档和新闻。水利、铁路、海上工程和水工结构主要依靠通用规则、术语和标准索引；英文 4 组，中文 11 组。
- **不构成法律、专利或合规意见。** 专利和软件著作权示例只示范文体。`review` 模式不会签发它无法核实的合规、结构安全或事实准确性结论。
- **学术与职业诚信。** 遵守目标期刊、单位和雇主的披露规定。不得用这套 Skill 编造数据、隐瞒实际贡献或伪造作者身份。

## 研究依据与主要来源

规则与示例参考了生成文本与人类文本的对比研究、期刊作者指南、标准平台、专利与软件著作权公开信息以及工程新闻。完整文献、访问说明和版本备注见 [civil-engineering-humanizer/references/sources.md](civil-engineering-humanizer/references/sources.md)。主要来源：

- Zhu, J., Wang, M., Yang, E., Nie, J., Wang, Y., Yue, Y., & Yang, L. (2023). 人工智能生成语言与人类语言对比研究——以ChatGPT为例. *Proceedings of CCL 2023*, 523–534. https://aclanthology.org/2023.ccl-1.46/
- Russell, J., Karpinska, M., & Iyyer, M. (2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text. *Proceedings of ACL 2025 (Volume 1: Long Papers)*, 5342–5373. https://aclanthology.org/2025.acl-long.267/
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
- [ASCE Author Center](https://ascelibrary.org/)、[住房和城乡建设部](https://www.mohurd.gov.cn/)、[国家标准全文公开系统](https://openstd.samr.gov.cn/)
- `zh-11` 使用的深中通道公开报道，链接列于 `sources.md`

## 常见问题

- **列表里看不到 Skill**：确认宿主平台指定的 Skill 导入目录中存在 `civil-engineering-humanizer/SKILL.md`，且没有套两层目录；再按平台要求刷新/重新加载 Skill，必要时重启宿主应用。
- **检查脚本返回状态码 2**：检查文件路径、输入是否为 UTF-8，以及 `--rules` 指定的 JSON 是否符合格式。只想看报告、不希望返回失败状态时可加 `--fail-on never`。
- **Windows 终端中文乱码**：设置 `PYTHONIOENCODING=utf-8`，或在终端执行 `chcp 65001`。工具写出的文件始终为 UTF-8。
- **校验器提示存在多余文档**：把 README、设计说明等仓库文档移出 `civil-engineering-humanizer/`。
- **校验器警告存在缓存目录**：删除 Skill 目录下的 `__pycache__` 和 `.pyc` 文件，或用 `tools/package_skill.py` 重新打包，打包时会自动排除。

## 许可

MIT License，见 [LICENSE](LICENSE)。欢迎提交 Issue 和 Pull Request，提交前请先运行测试、校验器和评测脚本。
