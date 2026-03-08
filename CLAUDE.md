# 网文创作迭代工程 Agent 团队系统

## 1. 项目目标

本项目旨在构建一个**模块化、可迭代、可追溯**的网文创作AI辅助系统。通过人机协作，以文件夹作为"外部记忆"和"生产车间"，将网文创作流程拆解为一系列可独立调用和优化的Agent模块。

核心特点：
- **八维DNA分析（含标签分析与特征提取）**：从文风、情节、开篇、角色、节奏、爽点六个维度深度解析对标作品，并通过标签分析实现差异化定位，通过特征提取生成创新空间地图与跨世界平移方案
- **跨世界平移体系**：基于内核平移理论，为每个对标作品生成4-5个世界观的等价结构（赛博朋克、古风修仙、异世界奇幻、末世废土等），实现"结构同构、内容异构"的创新创作
- **逆向工程提示词**：将分析结果转化为可执行的创作DNA，支持世界观适配
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本，形成完整追溯链

## 2. 文件夹结构约定

```
webnovel_agent_system/
├── CLAUDE.md                          # 项目说明书（本文件）
├── .claude/                           # Claude Code 配置目录
│   └── agents/                        # Agent 配置文件（运行时调用）
│       ├── style-dna.md               # 文风DNA分析师
│       ├── plot-dna.md                # 情节DNA分析师
│       ├── opening-dna.md             # 开篇DNA分析师
│       ├── character-dna.md           # 角色DNA分析师
│       ├── rhythm-dna.md              # 节奏DNA分析师
│       ├── emotion-dna.md             # 情绪DNA分析师
│       ├── prompt-integrator.md       # 提示词整合师
│       ├── chapter-generator.md       # 章节生成师
│       ├── novel-generator.md         # 完整小说生成师
│       ├── comparison-agent.md        # 对比分析师
│       ├── attribution-agent.md       # 定责分析师
│       ├── iteration-agent.md         # 迭代优化师
│       ├── tag-analyzer.md            # 标签分析师
│       └── feature-extraction.md      # 特征提取分析师
├── subagents/                         # 子智能体库（版本管理）
│   ├── dna_analysis_layer/            # DNA分析层（6个Agent）
│   │   ├── style_dna_analyzer/        # 文风DNA分析师
│   │   │   ├── v1.md                  # 第1版系统提示词
│   │   │   └── changelog.md           # 版本变更记录
│   │   ├── plot_dna_analyzer/         # 情节DNA分析师
│   │   ├── opening_dna_analyzer/      # 开篇DNA分析师
│   │   ├── character_dna_analyzer/    # 角色DNA分析师
│   │   ├── rhythm_dna_analyzer/       # 节奏DNA分析师
│   │   ├── emotion_dna_analyzer/      # 情绪DNA分析师
│   │   ├── tag_analyzer/              # 标签分析师
│   │   └── feature_extraction_analyzer/  # 特征提取分析师
│   ├── generation_layer/              # 生成层（3个Agent）
│   │   ├── prompt_integrator/         # 提示词整合师
│   │   ├── chapter_generator/         # 章节生成师
│   │   └── novel_generator/           # 完整小说生成师
│   └── iteration_layer/               # 迭代层（3个Agent）
│       ├── comparison_agent/          # 对比分析师
│       ├── attribution_agent/         # 定责分析师
│       └── iteration_agent/           # 迭代优化师
├── mcp/                               # MCP服务器配置
├── plugin/                            # 插件库
├── skill/                             # 技能库
├── hook/                              # 钩子库
└── workspace/                         # 工作区
    ├── project_config.json            # 项目配置
    ├── reference_works/               # 对标作品存放目录
    ├── dna_analysis/                  # DNA分析报告存放目录（按对标作品分子目录）
    │   ├── {work_id}/                 # 某对标作品的DNA报告
    │   │   ├── style_dna_v{n}_{date}.md
    │   │   ├── plot_dna_v{n}_{date}.md
    │   │   ├── opening_dna_v{n}_{date}.md
    │   │   ├── character_dna_v{n}_{date}.md
    │   │   ├── rhythm_dna_v{n}_{date}.md
    │   │   ├── emotion_dna_v{n}_{date}.md
    │   │   ├── tag_analysis_v{n}_{date}.md
    │   │   └── feature_extraction_v{n}_{date}.md
    │   └── ...
    ├── master_prompt/                 # 主生成提示词（按对标作品标识命名）
    ├── drafts/                        # 章节草稿（按对标作品标识命名）
    ├── novel/                         # 完整短篇小说（16000字，按对标作品标识命名）
    ├── feedback/                      # 反馈文件（按对标作品标识命名）
    ├── archive/                       # 归档（按小说类型）
    └── golden_rules.md                # 黄金创作规则
```

## 3. 核心概念

| 概念 | 定义 | 存放位置 | 版本管理 |
|:---|:---|:---|:---|
| **Subagent** | 专家角色，定义"我是谁" | `subagents/{layer}/{name}/v{n}.md` | 独立版本管理 |
| **DNA报告** | 对标作品的维度分析结果 | `workspace/dna_analysis/` | 关联Subagent版本 |
| **主提示词** | 整合DNA后的创作指令 | `workspace/master_prompt/` | 独立版本管理 |
| **草稿** | 生成的导语+章节内容 | `workspace/drafts/` | 关联主提示词版本 |
| **完整短篇** | 基于草稿扩展的16000字小说 | `workspace/novel/` | 关联草稿版本 |
| **反馈** | 人类审阅+AI对比的反馈 | `workspace/feedback/` | 按章节组织 |
| **黄金规则** | 从反馈中提炼的永久性规则 | `workspace/golden_rules.md` | 持续积累 |

## 4. Agent 团队架构

### 4.1 DNA分析层（8个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **文风DNA分析师** | 分析语言风格、句式节奏、用词特征 | 对标作品 | 文风DNA逆向提示词 |
| **情节DNA分析师** | 分析情节结构、冲突设计、伏笔布局 | 对标作品 | 情节DNA逆向提示词 |
| **开篇DNA分析师** | 分析开篇钩子、悬念设置、代入感营造 | 对标作品 | 开篇DNA逆向提示词 |
| **角色DNA分析师** | 分析角色塑造、人设特征、关系网络 | 对标作品 | 角色DNA逆向提示词 |
| **节奏DNA分析师** | 分析叙事节奏、张弛控制、场景切换 | 对标作品 | 节奏DNA逆向提示词 |
| **爽点DNA分析师** | 分析爽点设计、情绪曲线、读者满足感 | 对标作品 | 爽点DNA逆向提示词 |
| **标签分析师** | 分析标签特征，生成差异化的新标签组合（5维） | 对标作品 | 标签分析报告 |
| **特征提取分析师** | 提取深层抽象结构，生成创新空间地图与跨世界平移方案（五维模型+4-5个世界观方案） | 对标作品+DNA报告 | 特征提取报告（含平移方案） |

### 4.2 生成层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **提示词整合师** | 整合八维DNA为统一创作指令，支持世界观选择与符号映射 | 8份分析报告+用户选择的世界观 | 主生成提示词（含世界观适配） |
| **章节生成师** | 根据主提示词生成内容，支持跨世界平移执行 | 主提示词+章节要求 | 导语+前三章 |
| **完整小说生成师** | 基于初稿扩展为完整短篇 | 初稿+主提示词 | 16000字完整短篇 |

### 4.3 迭代层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **对比分析师** | 对比生成内容与对标作品 | 草稿+对标作品 | AI反馈报告 |
| **定责分析师** | 定位问题出在哪个Agent | 人类反馈+AI反馈 | 定责报告+迭代建议 |
| **迭代优化师** | 优化指定Agent的系统提示词 | 定责报告+原Agent提示词 | 新版Agent提示词 |

### 4.4 Agent 调用命令对照表

以下是 Subagent 与 Claude Code 命令的映射关系：

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dna_analysis_layer/style_dna_analyzer` | `/style-dna` | `.claude/agents/style-dna.md` |
| `dna_analysis_layer/plot_dna_analyzer` | `/plot-dna` | `.claude/agents/plot-dna.md` |
| `dna_analysis_layer/opening_dna_analyzer` | `/opening-dna` | `.claude/agents/opening-dna.md` |
| `dna_analysis_layer/character_dna_analyzer` | `/character-dna` | `.claude/agents/character-dna.md` |
| `dna_analysis_layer/rhythm_dna_analyzer` | `/rhythm-dna` | `.claude/agents/rhythm-dna.md` |
| `dna_analysis_layer/emotion_dna_analyzer` | `/emotion-dna` | `.claude/agents/emotion-dna.md` |
| `generation_layer/prompt_integrator` | `/prompt-integrator` | `.claude/agents/prompt-integrator.md` |
| `generation_layer/chapter_generator` | `/chapter-generator` | `.claude/agents/chapter-generator.md` |
| `generation_layer/novel_generator` | `/novel-generator` | `.claude/agents/novel-generator.md` |
| `iteration_layer/comparison_agent` | `/comparison-agent` | `.claude/agents/comparison-agent.md` |
| `iteration_layer/attribution_agent` | `/attribution-agent` | `.claude/agents/attribution-agent.md` |
| `iteration_layer/iteration_agent` | `/iteration-agent` | `.claude/agents/iteration-agent.md` |
| `dna_analysis_layer/tag_analyzer` | `/tag-analyzer` | `.claude/agents/tag-analyzer.md` |
| `dna_analysis_layer/feature_extraction_analyzer` | `/feature-extraction` | `.claude/agents/feature-extraction.md` |

> **注意**：`subagents/` 目录存放版本化的系统提示词（用于版本追溯），`.claude/agents/` 存放运行时配置（用于实际调用）。迭代时需同步更新两处。

## 5. Skills（技能）
你（Claude Code）的角色是本项目的"总工程师"。当收到以下Skill触发词时，请严格按照对应的操作步骤执行。

---

### Skill 1：初始化项目

**触发词**：`初始化项目`

**操作步骤**：
1. 询问用户：
   - 项目名称
   - 对标作品文件路径
   - 对标作品简称（work_id，建议3-6个字母/拼音，如"zdxs"、"dushi01"）
   - 对标作品全名（work_name，如"遮天"）
   - 作品类型（genre，如"玄幻"、"都市"、"言情"）
2. 将对标作品复制到 `workspace/reference_works/`
3. 创建 `workspace/project_config.json`，记录项目元信息：
   ```json
   {
     "project_name": "玄幻小说创作",
     "created_at": "2026-01-14",
     "reference_works": [
       {
         "work_id": "zdxs",
         "work_name": "遮天",
         "file_path": "reference_works/遮天_前三章.txt",
         "genre": "玄幻",
         "added_at": "2026-01-14"
       }
     ]
   }
   ```
4. 初始化 `workspace/golden_rules.md`
5. 报告初始化完成，提示用户执行「执行DNA分析」并指定work_id

---

### Skill 2：执行DNA分析

**触发词**：`执行DNA分析`

**前置条件**：`workspace/reference_works/` 下有对标作品文件

**操作步骤**：
1. 询问用户要分析哪个对标作品（work_id），从 `project_config.json` 中读取对应信息
2. 读取对应的对标作品文件
3. 创建子目录 `workspace/dna_analysis/{work_id}/`（如不存在）
4. 依次调用六个 Claude Code Agent（参考4.4节调用命令）：
   - `/style-dna` → 保存为 `{work_id}/style_dna_v{n}_{date}.md`
   - `/plot-dna` → 保存为 `{work_id}/plot_dna_v{n}_{date}.md`
   - `/opening-dna` → 保存为 `{work_id}/opening_dna_v{n}_{date}.md`
   - `/character-dna` → 保存为 `{work_id}/character_dna_v{n}_{date}.md`
   - `/rhythm-dna` → 保存为 `{work_id}/rhythm_dna_v{n}_{date}.md`
   - `/emotion-dna` → 保存为 `{work_id}/emotion_dna_v{n}_{date}.md`
5. 继续调用两个扩展分析 Agent（可参考已生成的DNA报告）：
   - `/tag-analyzer` → 保存为 `{work_id}/tag_analysis_v{n}_{date}.md`
   - `/feature-extraction` → 保存为 `{work_id}/feature_extraction_v{n}_{date}.md`
   - **说明**：标签分析师生成差异化新标签；特征提取分析师提取深层抽象结构并生成创新空间地图
6. 每份分析报告头部必须包含元数据：
   ```yaml
   ---
   generated_by: {analyzer_name}
   agent_command: /{agent-name}
   agent_version: v{版本}
   generated_at: {时间}
   work_id: {work_id}
   work_name: {作品全名}
   ---
   ```
7. 报告分析完成，提示用户执行「整合主提示词」并指定work_id

---

### Skill 3：整合主提示词

**触发词**：`整合主提示词`

**前置条件**：`workspace/dna_analysis/{work_id}/` 下有八份分析报告（含标签分析与特征提取报告）

**操作步骤**：
1. 询问用户要整合哪个对标作品（work_id）
2. 读取 `workspace/dna_analysis/{work_id}/` 下最新的八份报告（含标签分析与特征提取报告）
3. **询问用户选择目标世界观**（v2.0新增）：
   - 从特征提取报告中读取可用的世界观方案列表
   - 向用户展示可选项：现代都市（保持原世界观）| 赛博朋克 | 古风修仙 | 异世界奇幻 | 末世废土 | 其他
   - 获取用户选择
4. 调用 `/prompt-integrator`，传入八份报告和用户选择的世界观，整合为统一的主生成提示词（包含标签约束、创新空间信息和世界观适配信息）
5. 保存到 `workspace/master_prompt/{work_id}_master_prompt_v{n}.md`，头部记录元数据：
   ```yaml
   ---
   version: v{n}
   work_id: {work_id}
   work_name: {作品全名}
   target_worldview: {用户选择的世界观}
   based_on:
     style_dna: {work_id}/style_dna_v{版本}_{日期}
     plot_dna: {work_id}/plot_dna_v{版本}_{日期}
     opening_dna: {work_id}/opening_dna_v{版本}_{日期}
     character_dna: {work_id}/character_dna_v{版本}_{日期}
     rhythm_dna: {work_id}/rhythm_dna_v{版本}_{日期}
     emotion_dna: {work_id}/emotion_dna_v{版本}_{日期}
     tag_analysis: {work_id}/tag_analysis_v{版本}_{日期}
     feature_extraction: {work_id}/feature_extraction_v{版本}_{日期}
   integrator_version: v2.0
   generated_at: {时间}
   ---
   ```
6. 报告整合完成，提示用户执行「生成初稿」并指定work_id

---

### Skill 4：生成初稿

**触发词**：`生成初稿`

**前置条件**：`workspace/master_prompt/` 下至少有一个版本的主提示词

**操作步骤**：
1. 询问用户要基于哪个主提示词生成（work_id）
2. 找到 `workspace/master_prompt/{work_id}_master_prompt_v{n}.md` 中版本号最高的主提示词
3. 调用 `/chapter-generator`，生成：导语 + 前三章
4. 将输出保存到 `workspace/drafts/{work_id}_draft_v{n}.md`（导语+前三章合并为一个文档）
5. 创建反馈模板 `workspace/feedback/{work_id}_draft_v{n}_feedback.md`
6. 报告完成，提示用户：
   - 可以阅读并填写反馈，用于后续迭代
   - 或者执行「生成完整短篇」，扩展为16000字完整小说

---

### Skill 5：执行对比分析
**触发词**：`执行对比分析`

**前置条件**：`workspace/drafts/` 下有草稿文件

**操作步骤**：
1. 询问用户要对比哪个草稿（work_id）
2. 读取 `workspace/drafts/{work_id}_draft_v{n}.md` 草稿
3. 从 `project_config.json` 中获取对应的对标作品路径，读取对标作品内容
4. 调用 `/comparison-agent`，生成AI反馈报告
5. 保存到 `workspace/feedback/{work_id}_ai_comparison_v{n}.md`
6. 报告完成，提示用户填写人类反馈后执行「开始迭代」

---

### Skill 6：开始迭代

**触发词**：`开始迭代`

**前置条件**：`workspace/feedback/` 下有人类反馈和AI反馈

**操作步骤**：

**第一阶段：定责分析**
1. 询问用户要迭代哪个草稿（work_id）
2. 读取对应的人类反馈和AI反馈：
   - `workspace/feedback/{work_id}_draft_v{n}_feedback.md`（人类反馈）
   - `workspace/feedback/{work_id}_ai_comparison_v{n}.md`（AI反馈）
3. 调用 `/attribution-agent`，分析问题根源
4. 输出定责报告，指出需要迭代的Agent及原因

**第二阶段：确认迭代**
5. 向用户展示定责报告，询问是否确认执行迭代

**第三阶段：执行迭代**（需用户确认）
6. 调用 `/iteration-agent`，针对指定Agent生成新版系统提示词
7. 在 `subagents/{layer}/{agent_name}/` 下创建新版本 `v{n+1}.md`
8. **同步更新 `.claude/agents/{agent-name}.md`**（将新版提示词内容更新到 agent 配置文件，保留 YAML frontmatter）
9. 更新对应的 `changelog.md`
10. 如有新的黄金法则，更新 `workspace/golden_rules.md`
11. 根据迭代层级决定后续操作（**闭环重启，保持work_id一致**）：
    - **若迭代了DNA分析Agent**（如`style_dna_analyzer`）：
      - 自动触发 `Skill 2: 执行DNA分析`（仅针对被修改的维度，使用相同work_id）
      - 接着触发 `Skill 3: 整合主提示词`（使用相同work_id）
      - 最后触发 `Skill 4: 生成初稿`（使用相同work_id）
    - **若迭代了提示词整合师**（`prompt_integrator`）：
      - 自动触发 `Skill 3: 整合主提示词`（使用相同work_id）
      - 接着触发 `Skill 4: 生成初稿`（使用相同work_id）
    - **若迭代了章节生成师**（`chapter_generator`）：
      - 直接触发 `Skill 4: 生成初稿`（使用相同work_id）
12. 报告迭代完成，并告知用户系统已自动重启生成流程，请等待新的草稿。

> **重要**：步骤8的"双重同步"确保下次调用 `/agent` 命令时使用的是最新版本的系统提示词。

---

### Skill 7：归档成功配置

**触发词**：`归档配置`

**前置条件**：用户确认当前版本的导语+前三章已过关

**操作步骤**：
1. 询问用户要归档哪个配置（work_id）和小说类型（如：都市、玄幻、言情等）
2. 在 `workspace/archive/{小说类型}/{work_id}_{date}/` 下创建归档目录
3. 复制当前所有Subagent的最新版本到归档目录
4. 复制对应的DNA分析报告到归档目录
5. 复制对应的主提示词到归档目录
6. 复制对应的成功草稿到归档目录
7. 如果存在完整短篇，也复制到归档目录
8. 创建归档说明文件 `README.md`，记录：
   - 对标作品信息（work_id、work_name、genre）
   - 各Agent版本号
   - DNA报告版本
   - 主提示词版本
   - 草稿版本
   - 完整短篇版本（如有）
   - 迭代次数
   - 黄金规则
9. 报告归档完成

---

### Skill 8：查看状态

**触发词**：`当前状态`

**操作步骤**：
1. 读取 `project_config.json`，列出所有对标作品
2. 扫描各目录，汇总每个对标作品的状态
3. 以表格形式展示：
   - 对标作品列表（work_id、work_name、genre）
   - 各对标作品的DNA分析完成度（8/8）
   - 主提示词版本
   - 草稿版本
   - 完整短篇状态（已生成/未生成）
   - 反馈状态
   - 各Subagent版本号

---

### Skill 9：生成完整短篇

**触发词**：`生成完整短篇`

**前置条件**：`workspace/drafts/` 下有草稿文件

**操作步骤**：
1. 询问用户要基于哪个初稿扩展（work_id）
2. 读取对应的初稿：`workspace/drafts/{work_id}_draft_v{n}.md`
3. 读取对应的主提示词：`workspace/master_prompt/{work_id}_master_prompt_v{n}.md`
4. 调用 `/novel-generator`，生成16000字完整短篇小说：
   - 保持初稿的风格、节奏、人物设定
   - 扩展情节，完成故事闭环
   - 确保情感线和主线完整
5. 将输出保存到 `workspace/novel/{work_id}_novel.md`，头部记录元数据：
   ```yaml
   ---
   based_on_draft: {work_id}_draft_v{版本}
   based_on_prompt: {work_id}_master_prompt_v{版本}
   generator_version: v{版本}
   generated_at: {时间}
   word_count: {字数}
   work_id: {work_id}
   work_name: {作品全名}
   ---
   ```
6. 报告完成，提示用户阅读完整作品

---

## 6. 迭代层级说明

| 迭代层级 | 问题特征 | 影响范围 | 操作 |
|:---|:---|:---|:---|
| **Subagent层** | DNA分析框架有缺陷 | 最大 | 迭代对应DNA分析Agent，重新分析 |
| **整合层** | DNA整合方式有问题 | 中等 | 迭代提示词整合师，重新整合 |
| **生成层** | 生成规则有问题 | 较小 | 迭代章节生成师，重新生成 |
| **内容层** | 具体内容问题 | 最小 | 用当前配置重新生成 |

## 7. 版本追溯机制
```
┌─────────────────────────────────────────────────────────────────┐
│                      对标作品 (Reference)                        │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 文风DNA分析师 │   │ 情节DNA分析师 │   │ 开篇DNA分析师 │
│    v{n}       │   │    v{n}       │   │    v{n}       │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 文风DNA报告   │   │ 情节DNA报告   │   │ 开篇DNA报告   │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        │     ┌───────────────┼───────────────┐     │
        │     │               │               │     │
        ▼     ▼               ▼               ▼     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 角色DNA分析师 │   │ 节奏DNA分析师 │   │ 爽点DNA分析师 │
│    v{n}       │   │    v{n}       │   │    v{n}       │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│ 角色DNA报告   │   │ 节奏DNA报告   │   │ 爽点DNA报告   │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 提示词整合师  │
                    │    v{n}       │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │  主生成提示词  │
                    │    v{n}       │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 章节生成师    │
                    │    v{n}       │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 导语+前三章   │
                    │   草稿        │
                    └───────────────┘
                              │
              ┌───────────────┴───────────────┐
              │                               │
              ▼                               ▼
    ┌───────────────┐               ┌───────────────┐
    │   人类反馈    │               │ 对比分析师    │
    │               │               │    v{n}       │
    └───────────────┘               └───────────────┘
              │                               │
              │                               ▼
              │                     ┌───────────────┐
              │                     │   AI反馈      │
              │                     └───────────────┘
              │                               │
              └───────────────┬───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 定责分析师    │
                    │    v{n}       │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 迭代优化师    │
                    │    v{n}       │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 新版Agent     │
                    │  提示词       │
                    └───────────────┘
                              │
                              ▼
                        [重新执行对应流程]
```

## 8. 重要约束

1. **版本追溯**：所有产出物必须记录生成它的Subagent版本
2. **版本不可删除**：禁止删除任何历史版本，以保证可追溯性
3. **迭代需确认**：「开始迭代」必须先定责、获得用户确认后才能执行
4. **最小化迭代**：优先选择影响范围最小的迭代层级
5. **黄金法则积累**：每次迭代都要检查是否有新的黄金法则
6. **反AI味**：所有生成内容必须遵循反AI味规则
7. **归档机制**：成功配置按小说类型归档，便于复用
8. **双重同步**：迭代 Subagent 提示词时，必须同步更新 `subagents/` 和 `.claude/agents/` 两处文件
9. **对标作品隔离**：所有产出物必须包含 work_id，确保多对标作品不会混淆

## 9. 多对标作品管理约定

本系统支持分析多个对标作品。以下是管理规则：

### 9.1 work_id 命名规范
- **长度**：3-6个字符
- **格式**：小写字母+数字，建议使用拼音首字母或缩写
- **示例**：
  - "zdxs" → 《遮天》小说
  - "dushi01" → 都市作品1号
  - "yanqing" → 言情作品

### 9.2 文件组织策略
采用**混合方案**：
- **DNA分析层**：按 work_id 子目录分隔
  ```
  workspace/dna_analysis/
  ├── zdxs/          # 遮天的6份DNA报告
  └── dushi01/       # 都市作品1的6份DNA报告
  ```
- **其他层**：文件名带 work_id 前缀
  ```
  workspace/master_prompt/
  ├── zdxs_master_prompt_v1.md
  └── dushi01_master_prompt_v1.md
  ```

### 9.3 作品新增流程
1. 触发 `初始化项目`，提供新的对标作品信息
2. 系统自动更新 `project_config.json`，添加新作品到 `reference_works` 数组
3. 后续可独立分析新作品

---

## 10. 跨世界平移工作流程（v2.0新增）

### 10.1 核心理念

**多维叙事同构与内核平移体系**：基于哲学框架（维特根斯坦、福柯、拉康、德勒兹、巴赫金），将具体故事解构为可复用的抽象模式，实现"结构同构、内容异构"的跨世界观创作。

**核心原则**：
- **本质还原论**：通过三层剥离法（表象层→结构层→内核层）提取故事内核
- **符号映射学**：基于功能等价原则，将原作符号映射为目标世界观的等价符号
- **哲学升华**：原作内核 + 目标世界观哲学 = 升华后的主题
- **核心DNA保护**：核心叙事结构、情感机制在世界观转换中保持不变

### 10.2 工作流程

**阶段1：DNA分析（含跨世界方案生成）**
1. 执行八维DNA分析（文风、情节、开篇、角色、节奏、爽点、标签、特征提取）
2. 特征提取分析师v2.0自动生成4-5个世界观的平移方案：
   - 赛博朋克（后人类主义、肉体异化）
   - 古风修仙（天道、宿命、长生代价）
   - 异世界奇幻（命运、契约、神与人博弈）
   - 末世废土（可选）
3. 每个方案包含：世界观设定、符号映射表、哲学升华、导语示例、核心结构验证、情节大纲

**阶段2：世界观选择**
1. 用户在「整合主提示词」阶段选择目标世界观
2. 系统从特征提取报告中提取对应的平移方案

**阶段3：主提示词整合（含世界观适配）**
1. 提示词整合师v2.0接收八份DNA报告和用户选择的世界观
2. 执行符号映射：将原作符号替换为目标世界观的等价符号
3. 融入哲学升华：将升华后的主题融入主提示词
4. 生成包含世界观适配信息的主生成提示词v2.0

**阶段4：章节生成（执行跨世界平移）**
1. 章节生成师v3.0识别主提示词中的世界观适配信息
2. 严格使用符号映射表中的目标世界观符号
3. 确保语言风格、场景描写符合目标世界观逻辑
4. 在关键情节点自然融入哲学升华主题
5. 验证核心DNA（叙事结构、情感机制）保持不变

### 10.3 版本对应关系

| 组件 | 版本 | 核心功能 |
|:---|:---|:---|
| 特征提取分析师 | v2.0 | 生成跨世界平移方案（4-5个世界观） |
| 提示词整合师 | v2.0 | 支持世界观选择与符号映射整合 |
| 章节生成师 | v3.0 | 执行跨世界平移（符号映射+世界观一致性） |

### 10.4 示例流程

**输入**：对标作品《和哥哥玩游戏后》（现代都市、误解悲剧）

**DNA分析输出**：
- 8份DNA报告
- 特征提取报告（含4个世界观方案：赛博朋克、古风修仙、异世界奇幻、末世废土）

**用户选择**：赛博朋克

**符号映射示例**：
- 智力障碍 → 神经芯片损坏
- 捉迷藏 → 虚拟空间隔离
- 树洞 → 废弃数据节点
- 糖 → 记忆碎片
- 日记 → 加密日志

**哲学升华**：
- 原主题：爱的误解
- 升华后：神经信号的幻觉（爱是否只是生物电信号？）

**生成结果**：
- 主提示词（赛博朋克版）：包含符号映射表、哲学升华主题、核心DNA保留验证
- 章节内容：赛博朋克世界观，保持原作的误解悲剧+死后觉醒机制

### 10.5 创新度控制

- **现代都市**（保持原世界观）：创新度 2-3/10
- **赛博朋克/古风修仙/异世界奇幻**：创新度 4-6/10（大幅创新，核心DNA保留）
- **末世废土**：创新度 5-7/10（极大创新，核心DNA保留）

### 10.6 理论依据

详见 `.kiro/steering/narrative-core-transfer-system.md`（多维叙事同构与内核平移体系）
