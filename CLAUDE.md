# 网文创作迭代工程 Agent 团队系统

## 1. 项目目标

本项目旨在构建一个**模块化、可迭代、可追溯**的网文创作AI辅助系统。通过人机协作，以文件夹作为"外部记忆"和"生产车间"，将网文创作流程拆解为一系列可独立调用和优化的Agent模块。

核心特点：
- **18维度哲学分析**：基于维特根斯坦、福柯、德勒兹等哲学家理论，从神经奖励、叙事结构、权力关系等18个维度深度解析爆款内容
- **智能维度选择**：通过维特根斯坦分析师识别作品的"语言游戏"类型，动态选择最相关的分析维度
- **逆向工程提示词**：将分析结果转化为可执行的创作指令
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本，形成完整追溯链

## 2. 文件夹结构约定

```
webnovel_agent_system/
├── CLAUDE.md                          # 项目说明书（本文件）
├── .claude/                           # Claude Code 配置目录
│   └── agents/                        # Agent 配置文件（运行时调用）
│       │
│       │   # === 元分析层 ===
│       ├── wittgenstein-analyzer.md   # 维特根斯坦分析师（语言游戏识别）
│       ├── dimension-selector.md      # 维度选择器（智能路由）
│       │
│       │   # === Tier 1 通用维度（5个，总是调用） ===
│       ├── neural-dimension.md        # 神经维度（多巴胺奖励）
│       ├── narrative-dimension.md     # 叙事维度（格雷马斯+普罗普）
│       ├── style-dimension.md         # 风格维度（语言游戏）
│       ├── rhythm-dimension.md        # 节奏维度（柏格森绵延）
│       ├── emotion-dimension.md       # 情感维度（所罗门/努斯鲍姆）
│       │
│       │   # === Tier 2 游戏特定维度（8个，按语言游戏选择） ===
│       ├── power-dimension.md         # 权力维度（福柯）
│       ├── recognition-dimension.md   # 承认维度（霍耐特）
│       ├── identity-dimension.md      # 身份维度（拉康）
│       ├── justice-dimension.md       # 正义维度（罗尔斯）
│       ├── drama-dimension.md         # 戏剧维度（戈夫曼）
│       ├── desire-dimension.md        # 欲望维度（德勒兹）
│       ├── archetype-dimension.md     # 原型维度（荣格）
│       ├── ritual-dimension.md        # 仪式维度（特纳）
│       │
│       │   # === Tier 3 情境维度（5个，深度模式或手动指定） ===
│       ├── space-dimension.md         # 空间维度（列斐伏尔）
│       ├── time-dimension.md          # 时间维度（柏格森/海德格尔）
│       ├── body-dimension.md          # 身体维度（梅洛-庞蒂）
│       ├── game-dimension.md          # 游戏维度（赫伊津哈）
│       ├── myth-dimension.md          # 神话维度（埃利亚德）
│       │
│       │   # === 生成层 ===
│       ├── meta-integrator.md         # 元整合器
│       ├── chapter-generator.md       # 章节生成师
│       ├── novel-generator.md         # 完整小说生成师
│       │
│       │   # === 迭代层 ===
│       ├── comparison-agent.md        # 对比分析师
│       ├── attribution-agent.md       # 定责分析师
│       └── iteration-agent.md         # 迭代优化师
│
├── subagents/                         # 子智能体库（版本管理）
│   │
│   │   # === 元分析层（2个Agent） ===
│   ├── meta_analysis_layer/
│   │   ├── wittgenstein_analyzer/     # 维特根斯坦分析师
│   │   │   ├── v1.md
│   │   │   └── changelog.md
│   │   └── dimension_selector/        # 维度选择器
│   │       ├── v1.md
│   │       └── changelog.md
│   │
│   │   # === 维度分析层（18个Agent） ===
│   ├── dimension_analysis_layer/
│   │   │   # Tier 1 通用维度（5个）
│   │   ├── neural_dimension_analyzer/     # 神经维度
│   │   ├── narrative_dimension_analyzer/  # 叙事维度
│   │   ├── style_dimension_analyzer/      # 风格维度
│   │   ├── rhythm_dimension_analyzer/     # 节奏维度
│   │   ├── emotion_dimension_analyzer/    # 情感维度
│   │   │   # Tier 2 游戏特定维度（8个）
│   │   ├── power_dimension_analyzer/      # 权力维度
│   │   ├── recognition_dimension_analyzer/# 承认维度
│   │   ├── identity_dimension_analyzer/   # 身份维度
│   │   ├── justice_dimension_analyzer/    # 正义维度
│   │   ├── drama_dimension_analyzer/      # 戏剧维度
│   │   ├── desire_dimension_analyzer/     # 欲望维度
│   │   ├── archetype_dimension_analyzer/  # 原型维度
│   │   ├── ritual_dimension_analyzer/     # 仪式维度
│   │   │   # Tier 3 情境维度（5个）
│   │   ├── space_dimension_analyzer/      # 空间维度
│   │   ├── time_dimension_analyzer/       # 时间维度
│   │   ├── body_dimension_analyzer/       # 身体维度
│   │   ├── game_dimension_analyzer/       # 游戏维度
│   │   └── myth_dimension_analyzer/       # 神话维度
│   │
│   │   # === 生成层（3个Agent） ===
│   ├── generation_layer/
│   │   ├── meta_integrator/           # 元整合器
│   │   ├── chapter_generator/         # 章节生成师
│   │   └── novel_generator/           # 完整小说生成师
│   │
│   │   # === 迭代层（3个Agent） ===
│   └── iteration_layer/
│       ├── comparison_agent/          # 对比分析师
│       ├── attribution_agent/         # 定责分析师
│       └── iteration_agent/           # 迭代优化师
│
├── mcp/                               # MCP服务器配置
├── plugin/                            # 插件库
├── skill/                             # 技能库
├── hook/                              # 钩子库
└── workspace/                         # 工作区
    ├── project_config.json            # 项目配置
    ├── reference_works/               # 对标作品存放目录
    │
    ├── dimension_analysis/            # 维度分析报告（18维度）
    │   └── {work_id}/
    │       ├── wittgenstein_analysis_v{n}_{date}.md  # 语言游戏识别
    │       ├── dimension_selection_v{n}_{date}.md    # 维度选择结果
    │       ├── neural_dimension_v{n}_{date}.md       # Tier 1
    │       ├── narrative_dimension_v{n}_{date}.md
    │       ├── style_dimension_v{n}_{date}.md
    │       ├── rhythm_dimension_v{n}_{date}.md
    │       ├── emotion_dimension_v{n}_{date}.md
    │       ├── power_dimension_v{n}_{date}.md        # Tier 2（按需）
    │       ├── recognition_dimension_v{n}_{date}.md
    │       ├── identity_dimension_v{n}_{date}.md
    │       ├── justice_dimension_v{n}_{date}.md
    │       ├── drama_dimension_v{n}_{date}.md
    │       ├── desire_dimension_v{n}_{date}.md
    │       ├── archetype_dimension_v{n}_{date}.md
    │       ├── ritual_dimension_v{n}_{date}.md
    │       ├── space_dimension_v{n}_{date}.md        # Tier 3（深度模式）
    │       ├── time_dimension_v{n}_{date}.md
    │       ├── body_dimension_v{n}_{date}.md
    │       ├── game_dimension_v{n}_{date}.md
    │       └── myth_dimension_v{n}_{date}.md
    │
    ├── master_prompt/                 # 主生成提示词
    ├── drafts/                        # 章节草稿
    ├── novel/                         # 完整短篇小说（16000字）
    ├── feedback/                      # 反馈文件
    ├── archive/                       # 归档（按小说类型）
    └── golden_rules.md                # 黄金创作规则
```

## 3. 核心概念

| 概念 | 定义 | 存放位置 | 版本管理 |
|:---|:---|:---|:---|
| **Subagent** | 专家角色，定义"我是谁" | `subagents/{layer}/{name}/v{n}.md` | 独立版本管理 |
| **维度报告** | 对标作品的18维度哲学分析结果 | `workspace/dimension_analysis/` | 关联Subagent版本 |
| **语言游戏** | 维特根斯坦分析师识别的作品类型（如"打脸游戏"、"逆袭游戏"） | 维度报告内 | - |
| **主提示词** | 整合维度报告后的创作指令 | `workspace/master_prompt/` | 独立版本管理 |
| **草稿** | 生成的导语+章节内容 | `workspace/drafts/` | 关联主提示词版本 |
| **完整短篇** | 基于草稿扩展的16000字小说 | `workspace/novel/` | 关联草稿版本 |
| **反馈** | 人类审阅+AI对比的反馈 | `workspace/feedback/` | 按章节组织 |
| **黄金规则** | 从反馈中提炼的永久性规则 | `workspace/golden_rules.md` | 持续积累 |

## 4. Agent 团队架构

本系统采用**18维度哲学分析架构**，通过维特根斯坦分析师智能选择分析维度。

---

### 4.1 元分析层（2个Agent）

> 系统的"大脑"，负责识别作品类型并智能选择分析维度。

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **维特根斯坦分析师** | 识别作品属于哪种"语言游戏"（如打脸游戏、逆袭游戏、甜宠游戏） | 对标作品 | 语言游戏类型报告 |
| **维度选择器** | 根据语言游戏类型决定调用哪些维度Agent | 语言游戏报告 | 维度调用列表 |

---

### 4.2 维度分析层（18个Agent）

> 基于哲学理论的深度分析系统，分为三个层级（Tier）。

#### Tier 1：通用维度（5个，总是调用）

| Agent | 哲学基础 | 职责 | 输出 |
|:---|:---|:---|:---|
| **神经维度分析师** | 神经美学 | 分析多巴胺奖励机制、成瘾性设计 | 神经维度报告 |
| **叙事维度分析师** | 格雷马斯+普罗普 | 分析行动元模型、功能序列 | 叙事维度报告 |
| **风格维度分析师** | 维特根斯坦 | 分析语言游戏、家族相似性 | 风格维度报告 |
| **节奏维度分析师** | 柏格森绵延理论 | 分析时间体验、节奏控制 | 节奏维度报告 |
| **情感维度分析师** | 所罗门/努斯鲍姆 | 分析情感认知、情绪调动 | 情感维度报告 |

#### Tier 2：游戏特定维度（8个，根据语言游戏类型选择）

| Agent | 哲学基础 | 职责 | 适用游戏类型 |
|:---|:---|:---|:---|
| **权力维度分析师** | 福柯 | 分析知识-权力关系、规训机制 | 打脸/逆袭/宫斗 |
| **承认维度分析师** | 霍耐特 | 分析蔑视与承认斗争 | 打脸/逆袭/复仇 |
| **身份维度分析师** | 拉康 | 分析镜像认同、欲望机制 | 重生/穿越/身份 |
| **正义维度分析师** | 罗尔斯 | 分析正义缺失与恢复 | 复仇/惩恶/扬善 |
| **戏剧维度分析师** | 戈夫曼 | 分析前后台、面子机制 | 扮猪吃虎/装逼 |
| **欲望维度分析师** | 德勒兹 | 分析欲望流动、解域化 | 升级/收集/后宫 |
| **原型维度分析师** | 荣格 | 分析集体无意识、原型共鸣 | 英雄/冒险/成长 |
| **仪式维度分析师** | 特纳 | 分析阈限状态、社会剧 | 仪式/庆典/转化 |

#### Tier 3：情境维度（5个，深度模式或手动指定）

| Agent | 哲学基础 | 职责 | 适用场景 |
|:---|:---|:---|:---|
| **空间维度分析师** | 列斐伏尔 | 分析空间生产、权力空间化 | 空间叙事强的作品 |
| **时间维度分析师** | 柏格森/海德格尔 | 分析时间性、绵延体验 | 时间叙事强的作品 |
| **身体维度分析师** | 梅洛-庞蒂 | 分析具身化体验、身体知觉 | 动作/武侠/修炼 |
| **游戏维度分析师** | 赫伊津哈/卡约瓦 | 分析游戏化体验、魔圈效应 | 游戏/竞技/规则 |
| **神话维度分析师** | 埃利亚德/坎贝尔 | 分析神圣体验、英雄之旅 | 史诗/神话/宿命 |

---

### 4.3 生成层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **元整合器** | 整合多维度报告，解决冲突，生成融合指令 | 5-18份维度报告 | 主生成提示词 |
| **章节生成师** | 根据主提示词生成内容 | 主提示词+章节要求 | 导语+前三章 |
| **完整小说生成师** | 基于初稿扩展为完整短篇 | 初稿+主提示词 | 16000字完整短篇 |

---

### 4.4 迭代层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **对比分析师** | 对比生成内容与对标作品 | 草稿+对标作品 | AI反馈报告 |
| **定责分析师** | 定位问题出在哪个Agent | 人类反馈+AI反馈 | 定责报告+迭代建议 |
| **迭代优化师** | 优化指定Agent的系统提示词 | 定责报告+原Agent提示词 | 新版Agent提示词 |

### 4.5 Agent 调用命令对照表

以下是 Subagent 与 Claude Code 命令的映射关系：

#### 元分析层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `meta_analysis_layer/wittgenstein_analyzer` | `/wittgenstein-analyzer` | `.claude/agents/wittgenstein-analyzer.md` |
| `meta_analysis_layer/dimension_selector` | `/dimension-selector` | `.claude/agents/dimension-selector.md` |

#### 维度分析层 - Tier 1 通用维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/neural_dimension_analyzer` | `/neural-dimension` | `.claude/agents/neural-dimension.md` |
| `dimension_analysis_layer/narrative_dimension_analyzer` | `/narrative-dimension` | `.claude/agents/narrative-dimension.md` |
| `dimension_analysis_layer/style_dimension_analyzer` | `/style-dimension` | `.claude/agents/style-dimension.md` |
| `dimension_analysis_layer/rhythm_dimension_analyzer` | `/rhythm-dimension` | `.claude/agents/rhythm-dimension.md` |
| `dimension_analysis_layer/emotion_dimension_analyzer` | `/emotion-dimension` | `.claude/agents/emotion-dimension.md` |

#### 维度分析层 - Tier 2 游戏特定维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/power_dimension_analyzer` | `/power-dimension` | `.claude/agents/power-dimension.md` |
| `dimension_analysis_layer/recognition_dimension_analyzer` | `/recognition-dimension` | `.claude/agents/recognition-dimension.md` |
| `dimension_analysis_layer/identity_dimension_analyzer` | `/identity-dimension` | `.claude/agents/identity-dimension.md` |
| `dimension_analysis_layer/justice_dimension_analyzer` | `/justice-dimension` | `.claude/agents/justice-dimension.md` |
| `dimension_analysis_layer/drama_dimension_analyzer` | `/drama-dimension` | `.claude/agents/drama-dimension.md` |
| `dimension_analysis_layer/desire_dimension_analyzer` | `/desire-dimension` | `.claude/agents/desire-dimension.md` |
| `dimension_analysis_layer/archetype_dimension_analyzer` | `/archetype-dimension` | `.claude/agents/archetype-dimension.md` |
| `dimension_analysis_layer/ritual_dimension_analyzer` | `/ritual-dimension` | `.claude/agents/ritual-dimension.md` |

#### 维度分析层 - Tier 3 情境维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/space_dimension_analyzer` | `/space-dimension` | `.claude/agents/space-dimension.md` |
| `dimension_analysis_layer/time_dimension_analyzer` | `/time-dimension` | `.claude/agents/time-dimension.md` |
| `dimension_analysis_layer/body_dimension_analyzer` | `/body-dimension` | `.claude/agents/body-dimension.md` |
| `dimension_analysis_layer/game_dimension_analyzer` | `/game-dimension` | `.claude/agents/game-dimension.md` |
| `dimension_analysis_layer/myth_dimension_analyzer` | `/myth-dimension` | `.claude/agents/myth-dimension.md` |

#### 生成层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `generation_layer/meta_integrator` | `/meta-integrator` | `.claude/agents/meta-integrator.md` |
| `generation_layer/chapter_generator` | `/chapter-generator` | `.claude/agents/chapter-generator.md` |
| `generation_layer/novel_generator` | `/novel-generator` | `.claude/agents/novel-generator.md` |

#### 迭代层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `iteration_layer/comparison_agent` | `/comparison-agent` | `.claude/agents/comparison-agent.md` |
| `iteration_layer/attribution_agent` | `/attribution-agent` | `.claude/agents/attribution-agent.md` |
| `iteration_layer/iteration_agent` | `/iteration-agent` | `.claude/agents/iteration-agent.md` |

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
5. 报告初始化完成，提示用户执行「执行维度分析」并指定work_id

---

### Skill 2：执行维度分析

**触发词**：`执行维度分析`

**前置条件**：`workspace/reference_works/` 下有对标作品文件

**操作步骤**：

1. 询问用户：
   - 要分析哪个对标作品（work_id）
   - 选择分析模式：`[1] 标准模式`（12维度） / `[2] 深度模式`（18维度）

2. 创建子目录 `workspace/dimension_analysis/{work_id}/`（如不存在，用 Bash mkdir）

3. **使用 Task 调用分析 subagent**：

   **步骤A**：先调用元分析层
   ```
   Task(subagent_type="wittgenstein-analyzer", prompt="识别 {work_id} 的语言游戏类型")
   ```

   **步骤B**：根据语言游戏类型，并行调用维度分析师
   ```
   # Tier 1（总是调用）
   Task(subagent_type="neural-dimension", prompt="分析 {work_id}，保存到 workspace/dimension_analysis/{work_id}/")
   Task(subagent_type="narrative-dimension", ...)
   Task(subagent_type="style-dimension", ...)
   Task(subagent_type="rhythm-dimension", ...)
   Task(subagent_type="emotion-dimension", ...)

   # Tier 2（根据语言游戏选择）
   Task(subagent_type="power-dimension", ...)  # 如需要
   ...

   # Tier 3（深度模式）
   Task(subagent_type="space-dimension", ...)  # 如需要
   ...
   ```

   > **重要**：每个 subagent 自行读取对标作品文件，主会话不读取！

4. 等待所有 Task 完成，报告分析完成，提示用户执行「整合主提示词」

---

### Skill 3：整合主提示词

**触发词**：`整合主提示词`

**前置条件**：`workspace/dimension_analysis/{work_id}/` 下有维度分析报告

**操作步骤**：
1. 询问用户要整合哪个对标作品（work_id）
2. 使用 Task 工具调用元整合器：
   ```
   Task(
     subagent_type="meta-integrator",
     description="整合{work_id}维度报告",
     prompt="整合 {work_id} 的维度分析报告，生成主提示词，保存到 workspace/master_prompt/"
   )
   ```
   > subagent 负责：读取报告、检测冲突、整合参数、保存文件、记录元数据
3. 报告整合完成，提示用户执行「生成初稿」

---

### Skill 4：生成初稿

**触发词**：`生成初稿`

**前置条件**：`workspace/master_prompt/` 下有主提示词

**操作步骤**：
1. 询问用户要基于哪个作品生成（work_id）
2. 使用 Task 工具调用章节生成师：
   ```
   Task(
     subagent_type="chapter-generator",
     description="生成{work_id}初稿",
     prompt="根据 {work_id} 的最新主提示词生成导语+前三章，保存到 workspace/drafts/"
   )
   ```
   > subagent 负责：找到最新版主提示词、生成内容、保存草稿、记录元数据
3. 创建反馈模板 `workspace/feedback/{work_id}_draft_v{n}_feedback.md`（主会话执行，内容简短）
4. 报告完成，提示用户阅读反馈或执行「生成完整短篇」

---

### Skill 5：执行对比分析

**触发词**：`执行对比分析`

**前置条件**：`workspace/drafts/` 下有草稿文件

**操作步骤**：
1. 询问用户要对比哪个草稿（work_id）
2. 使用 Task 工具调用对比分析师：
   ```
   Task(
     subagent_type="comparison-agent",
     description="对比分析{work_id}",
     prompt="对比 {work_id} 的草稿与对标作品，生成AI反馈报告，保存到 workspace/feedback/"
   )
   ```
   > subagent 负责：读取草稿、读取对标作品、对比分析、保存反馈
3. 报告完成，提示用户填写人类反馈后执行「开始迭代」

---

### Skill 6：开始迭代

**触发词**：`开始迭代`

**前置条件**：`workspace/feedback/` 下有人类反馈和AI反馈

**操作步骤**：

**第一阶段：定责分析**
1. 询问用户要迭代哪个草稿（work_id）
2. 使用 Task 工具调用定责分析师：
   ```
   Task(
     subagent_type="attribution-agent",
     description="定责分析{work_id}",
     prompt="分析 {work_id} 的反馈，定位问题根源，输出定责报告"
   )
   ```
3. 向用户展示定责报告摘要，询问是否确认执行迭代

**第二阶段：执行迭代**（需用户确认）
4. 使用 Task 工具调用迭代优化师：
   ```
   Task(
     subagent_type="iteration-agent",
     description="迭代优化{agent_name}",
     prompt="根据定责报告优化 {agent_name}，更新 subagents/ 和 .claude/agents/ 两处文件"
   )
   ```
   > subagent 负责：读取原提示词、生成新版本、双重同步、更新changelog
5. 根据迭代层级自动触发后续 Skill（闭环重启，保持work_id一致）

---

### Skill 7：归档成功配置

**触发词**：`归档配置`

**前置条件**：用户确认当前版本已过关

**操作步骤**：
1. 询问用户要归档哪个配置（work_id）和小说类型
2. 使用 Bash 执行文件复制操作（这是简单的文件操作，可在主会话执行）
3. 创建归档说明 README.md
4. 报告归档完成

---

### Skill 8：查看状态

**触发词**：`当前状态`

**操作步骤**：
1. 读取 `project_config.json`（小文件，可在主会话读取）
2. 使用 Glob 扫描各目录文件（快速操作）
3. 以表格形式展示状态汇总

---

### Skill 9：生成完整短篇

**触发词**：`生成完整短篇`

**前置条件**：`workspace/drafts/` 下有草稿文件

**操作步骤**：
1. 询问用户要基于哪个初稿扩展（work_id）
2. 使用 Task 工具调用完整小说生成师：
   ```
   Task(
     subagent_type="novel-generator",
     description="生成{work_id}完整短篇",
     prompt="基于 {work_id} 的初稿和主提示词，生成16000字完整短篇，保存到 workspace/novel/"
   )
   ```
   > subagent 负责：读取初稿、读取主提示词、扩展生成、保存文件、记录元数据
3. 报告完成

---

### Skill 10：Subagent 调用原则（新增）

**核心原则**：主会话只做三件事：
1. **询问** work_id
2. **调用** Task(subagent_type=xxx)
3. **报告** 完成状态

**禁止在主会话做的事**：
- ❌ 读取大文件（维度报告、主提示词、草稿、对标作品）
- ❌ 生成长内容（小说、分析报告）
- ❌ 复杂的版本查找逻辑

**允许在主会话做的事**：
- ✅ 读取小配置文件（project_config.json）
- ✅ 创建简短模板文件（反馈模板）
- ✅ 简单的 Glob/Bash 操作
- ✅ 向用户展示摘要信息

---

### Skill 原有内容：生成完整短篇的元数据格式

> 以下为 subagent 输出时应遵循的元数据格式，供参考：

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
| **Subagent层** | 维度分析框架有缺陷 | 最大 | 迭代对应维度分析Agent，重新分析 |
| **整合层** | 维度整合方式有问题 | 中等 | 迭代元整合器，重新整合 |
| **生成层** | 生成规则有问题 | 较小 | 迭代章节生成师，重新生成 |
| **内容层** | 具体内容问题 | 最小 | 用当前配置重新生成 |

## 7. 版本追溯机制

### 7.1 维度分析流程图

```
┌─────────────────────────────────────────────────────────────────┐
│                      对标作品 (Reference)                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │ 维特根斯坦分析师  │ ← 识别"语言游戏"类型
                    └───────────────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │   维度选择器      │ ← 智能选择分析维度
                    └───────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│   Tier 1      │   │   Tier 2      │   │   Tier 3      │
│  通用维度(5)  │   │ 游戏特定(8)  │   │  情境维度(5)  │
│  (总是调用)   │   │ (按类型选择) │   │  (深度模式)   │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        │     ┌───────────────┤                     │
        │     │   神经维度    │                     │
        │     │   叙事维度    │    权力/承认/身份   │    空间/时间
        │     │   风格维度    │    正义/戏剧/欲望   │    身体/游戏
        │     │   节奏维度    │    原型/仪式        │    神话
        │     │   情感维度    │                     │
        │     └───────────────┘                     │
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │ 5-18份维度报告
                              ▼
                    ┌───────────────────┐
                    │    元整合器       │ ← 冲突解决 + 加权整合
                    └───────────────────┘
                              │
                              ▼
                    ┌───────────────────┐
                    │   主生成提示词    │
                    └───────────────────┘
```

### 7.3 通用后续流程（两种模式共享）

```
                    ┌───────────────┐
                    │  主生成提示词  │
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 章节生成师    │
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
                    └───────────────┘
                              │
                              ▼
                    ┌───────────────┐
                    │ 迭代优化师    │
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

### ⚠️ 最高优先级：强制使用 Task 工具调用 Subagent

**这是节省上下文的关键规则，必须严格遵守！**

以下任务**必须**使用 Task 工具调用对应的 subagent，**禁止**在主会话中直接执行：

| 任务类型 | 必须调用的 subagent_type | 禁止的行为 |
|:---|:---|:---|
| 维特根斯坦分析 | `wittgenstein-analyzer` | 直接在主会话识别语言游戏 |
| 维度选择 | `dimension-selector` | 直接在主会话决定维度 |
| Tier1维度分析 | `neural-dimension`, `narrative-dimension`, `style-dimension`, `rhythm-dimension`, `emotion-dimension` | 直接读取作品分析 |
| Tier2维度分析 | `power-dimension`, `recognition-dimension`, `identity-dimension`, `justice-dimension`, `drama-dimension`, `desire-dimension`, `archetype-dimension`, `ritual-dimension` | 直接读取作品分析 |
| Tier3维度分析 | `space-dimension`, `time-dimension`, `body-dimension`, `game-dimension`, `myth-dimension` | 直接读取作品分析 |
| 主提示词整合 | `meta-integrator` | 直接读取报告并整合 |
| 章节生成 | `chapter-generator` | 直接在主会话写小说内容 |
| 完整小说生成 | `novel-generator` | 直接在主会话写长篇内容 |
| 对比分析 | `comparison-agent` | 直接对比草稿和原作 |
| 定责分析 | `attribution-agent` | 直接分析问题归因 |
| 迭代优化 | `iteration-agent` | 直接修改Agent提示词 |

**正确示例**：
```
Task(
  subagent_type="chapter-generator",
  description="生成初稿",
  prompt="根据 flower_beginning 的主提示词生成导语+前三章，输出保存到 workspace/drafts/"
)
```

**错误示例**：
```
# 错误！不要这样做！
Read("workspace/master_prompt/xxx.md")  # 读取大文件到主会话
# 然后直接在主会话写4000字小说内容
Write("workspace/drafts/xxx.md", "很长的内容...")
```

**例外情况**：
- 读取小型配置文件（如 project_config.json）可以在主会话进行
- 创建反馈模板等简短文件可以在主会话进行
- 用户明确要求在主会话执行时

---

### 其他约束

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
- **维度分析层**：按 work_id 子目录分隔
  ```
  workspace/dimension_analysis/
  ├── zdxs/          # 遮天的维度分析报告
  └── dushi01/       # 都市作品1的维度分析报告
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
