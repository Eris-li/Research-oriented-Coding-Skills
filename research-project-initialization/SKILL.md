---
name: research-project-initialization
description: "初始化或整理理论与计算科研项目，建立 reference 文献及 PDF→Markdown 归档、discussion 讨论、instruction 指导方案、calculations、notes、script、LaTeX Beamer slides、mindmap 和 WARNING 的目录职责、写作形式及可追溯流程。用于用户要求采用这套科研项目架构、迁移已有研究材料或统一项目规范时；不因普通代码修改、单篇论文摘要或一次数学问答而重组项目。"
---

# Research Project Initialization

将研究讨论、导师及其他人的项目指导方案、探索推导、计算证据、正式笔记与原始文献分开保存，并用相对链接和稳定公式标识连接。

## 范围与现有项目

先读取目标项目已有的 `AGENTS.md`、入口文档和相关目录，结合当前会话识别研究主题、读者背景、已采用结论、现有授权与需要整理的范围。用户的明确要求优先于本 skill 的默认约定。保留既有项目有效的目录和工作方式；局部任务只处理有关部分，不因调用 skill 就创建整套空目录或重写全部文稿。

完整初始化采用下面的架构；已有项目迁移则先识别旧路径、引用方、公式锚点与运行入口，再移动材料并维护关联。目录重组不改变结果成立的条件、风险定义或采用状态。不得将示例项目的结论、历史批准、论文数量、固定日期、公式前缀、用户绝对路径或机器环境照搬到新项目。

## 目录与职责

```text
<project>/
├── AGENTS.md
├── notes.md
├── mindmap.md
├── WARNING.md
├── reference.bib
├── discussion/
│   ├── index.md
│   └── YYYY-MM-DD/
│       ├── index.md
│       └── <topic>.md
├── instruction/
│   ├── index.md
│   └── YYYY-MM-DD/
│       ├── index.md
│       └── <topic>.md
├── reference/
│   ├── index.md
│   └── <paper-title-slug>/
│       ├── index.md
│       └── source/
├── calculations/
│   └── <topic>/<derivation>.md
├── script/
│   └── <topic>/
│       ├── README.md
│       ├── python/
│       ├── wolfram/
│       ├── output/
│       └── logs/
└── slides/
    ├── index.md
    └── <title>（YYYY-MM-DD）/
        ├── main.tex
        ├── README.md
        ├── <build-entry-and-config>
        ├── main.pdf
        ├── assets/
        └── build/
```

这是可用结构，非要求立即建立所有节点。根目录使用 `reference/`、`instruction/` 和 `script/` 单数；skill 包自身的 `references/` 是指导文件，不是研究项目的文献目录。`reference.bib` 由用户维护，初始化只说明其位置，缺失时记录情况，不生成伪条目或自动补充条目。语言子目录、图片、输出及构建目录仅在实际需要时创建。

`discussion/` 保存用户要求、方向比较、判断依据和已确认决定。`instruction/` 是按需启用的指导方案归档，保存导师、合作者及其他人对项目的指导意见，按实际指导日期组织，沿用 discussion 的总索引、每日索引与主题稿结构；记录指导者与来源，相关讨论链接指导原稿。`calculations/` 保存探索性模型、完整推导、解释与核验摘要。`script/` 保存程序、原始输出及日志。`notes.md` 保存已获授权采用的正式推导及文献基线。研究地图概括源稿，slides 按当前任务展示研究内容，二者均不能替代完整证明或擅自扩大采用范围。

## 科研写作分工

论文、提案、报告、讲义、正式 notes、slides 及单独委托的科研图表都遵守以下分工，包括初稿、合稿、临时预览、局部修改和审后返修。

- Codex／GPT 只做内容指导。给出问题、论证顺序、公式与条件、证据出处、应展示的数据、比较对象和结论边界。可只读核对并指出问题，转达用户的原话和具体要求。不提供可直接入稿的句子、图稿、表格或生成代码，不代定画法或版式。
- **Claude Opus 4.6**（Claude Code `--model claude-opus-4-6`）独立完成全部遣词造句、翻译润色、标题与图表注释、绘图、制表、版式和合稿。包括 TikZ、绘图与制表脚本、生成图表、表头与单元格、图例及最终源文件的修改。即使只改一个词、一处标注或一行表格，也交回同一型号。
- 现有研究推导、数据计算和独立审核流程照旧。审核意见只说明问题、依据与要求，修订一律交回 Opus 4.6。按已有授权调用并核对实际模型，记录任务和产物。无法使用或核实该型号时，说明待办，禁止由主控、其他模型或通用编程任务代写代画。

新建及维护项目指引时保留这项分工，并明确文稿写作入口。论文与 LaTeX 提案使用 `research-paper-writing`，幻灯片使用 `research-beamer-slides`。独立推导、实验和文献忠实转写按原流程开展。

## 初始化 LaTeX 文稿

每份 LaTeX 文稿默认只设一个可直接编辑的 `main.tex`，正文、各节、图表说明和附录写在其中。使用章节命令和编辑器大纲导航，保留独立图片、必要样式及已有文献库。编译直接更新同目录 `main.pdf` 和 `main.synctex.gz`，不经由第二份 PDF。把这一约定写进项目指引并传给合稿者。既有项目只在授权范围内调整，明确分稿要求或强制模板优先。Markdown 材料保持原格式。

按实际工作区配置 VS Code LaTeX Workshop 保存编译、内置预览与双向定位。远程 SSH 在远端验证，主文件搜索排除构建、备份和试排目录，保留其他有效入口。具体构建与验收见 [编辑和编译](references/slides.md#编辑和编译)。

## 按任务读取规范

建立目录、迁移材料、归档指导方案、维护索引、讨论或指导日期、研究地图或待办时，读取 [架构与导航](references/architecture.md)。撰写计算稿、正式笔记或运行说明时，读取 [研究文稿与计算证据](references/research-writing.md)。

归档文献、执行 PDF→Markdown 或检查转换质量时，读取 [文献归档与忠实转写](references/reference-archive.md)。若当前环境有 `pdf-to-markdown` skill，实际执行全文转换时同时使用其工具流程；输出路径服从本项目的 `reference/<paper-title-slug>/source/` 约定。没有该专门 skill 时，本规范仍可指导现有提取工具，不假设已安装某个 OCR 服务。

创建或调整 Beamer slides 时，读取 [slides 项目](references/slides.md)。新建或归并 `AGENTS.md` 时，使用 [AGENTS 模板](assets/AGENTS.template.md) 中适用的段落，替换变量并核对路径，不覆盖已有规则或保留无效占位符。不要把模板作为每次任务都必须改写的文件。

## 证据与采用

分别说明推导进展、实际核验范围和正式采用状态。指导方案的归档不自动表示用户已决定执行或正式采用。数值符合、符号计算通过或获得探索授权均不自动表示结果获准进入 `notes.md`。用户在当前或此前会话明确要求纳入正式笔记时，按已授权范围完成整合，不重复索要批准。尚无采用授权时，先完成计算稿、核验和必要的讨论记录，再将确需确认的采用范围具体呈现。

结论改变时先更新其源稿，再同步 `mindmap.md`、讨论索引和受影响的正式笔记、slides 及 README；只更新属于当前授权范围的内容。保留原始文献和运行证据，不能为统一项目符号而改写原论文或历史日志。

## 完成检查

检查实际新增或移动文件的相对链接、稳定锚点、Mermaid 跳转与构建入口。脚本验证按本次改动的数学或运行风险选择；slides 必须实际编译并检查版面后才能称为已验证，文献转写必须按所做审校范围报告质量。未执行的检查与未解决的来源问题如实记录到相应证据文件，并由根目录 `WARNING.md` 提供待办入口。

交付说明实际创建或调整的入口、已完成的验证和剩余问题。只总结已执行结果，不将目录存在、程序退出成功或公式能渲染表述为科学正确性证明。
