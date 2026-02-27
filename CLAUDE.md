# 网文创作迭代工程 Agent 团队系统

## 1. 项目目标

本项目旨在构建一个**模块化、可迭代、可追溯**的网文创作AI辅助系统。通过人机协作，以文件夹作为"外部记忆"和"生产车间"，将网文创作流程拆解为一系列可独立调用和优化的Agent模块。

核心特点：
- **19维度哲学分析**：基于维特根斯坦、福柯、德勒兹等哲学家理论，从神经奖励、叙事结构、权力关系、本能激活等19个维度深度解析爆款内容
- **智能维度选择**：通过维特根斯坦分析师识别作品的"语言游戏"类型，动态选择最相关的分析维度
- **逆向工程提示词**：将分析结果转化为可执行的创作指令
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本，形成完整追溯链

## 2. 文件夹结构约定

```
webnovel_agent_system/
├── CLAUDE.md                          # 项目说明书（本文件）
├── .claude/                           # Claude Code 配置目录
│   ├── agents/                        # Agent 配置文件（运行时调用）
│   └── skills/                        # Skill 配置文件
│       └── session-summary/           # 对话总结技能
│       │
│       │   # === 元分析层 ===
│       ├── wittgenstein-analyzer.md   # 维特根斯坦分析师（语言游戏识别）
│       ├── dimension-selector.md      # 维度选择器（智能路由）
│       ├── dimension-analysis-team.md # 维度分析团队（一键编排）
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
│       │   # === Tier 2.5 本能维度（1个，跨游戏通用） ===
│       ├── instinct-dimension.md      # 本能维度（进化心理学+维特根斯坦）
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
│       ├── iteration-agent.md         # 迭代优化师
│       │
│       │   # === 诊断层（平台数据驱动） ===
│       ├── platform-triage.md         # 数据分诊师（漏斗数据→症状定位）
│       └── content-diagnostician.md   # 专科诊断师（内容对比→病因追溯）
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
│   │   # === 维度分析层（19个Agent） ===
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
│   │   │   # Tier 2.5 本能维度（1个）
│   │   ├── instinct_dimension_analyzer/   # 本能维度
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
│   │   # === 诊断层（2个Agent，平台数据驱动） ===
│   ├── diagnosis_layer/
│   │   ├── platform_triage/           # 数据分诊师
│   │   │   ├── v1.md
│   │   │   └── changelog.md
│   │   └── content_diagnostician/     # 专科诊断师
│   │       ├── v1.md
│   │       └── changelog.md
│
│   │   # === 灵感层（1个Agent） ===
│   └── inspiration_layer/
│       └── inspiration_analyzer/      # 灵感分析师
│
├── mcp/                               # MCP服务器配置
├── plugin/                            # 插件库
├── skill/                             # 技能库
├── hook/                              # 钩子库
└── workspace/                         # 工作区
    ├── project_config.json            # 项目配置
    ├── reference_works/               # 对标作品存放目录
    │
    ├── dimension_analysis/            # 维度分析报告（19维度）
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
    │       ├── instinct_dimension_v{n}_{date}.md   # Tier 2.5（本能维度）
    │       ├── space_dimension_v{n}_{date}.md        # Tier 3（深度模式）
    │       ├── time_dimension_v{n}_{date}.md
    │       ├── body_dimension_v{n}_{date}.md
    │       ├── game_dimension_v{n}_{date}.md
    │       └── myth_dimension_v{n}_{date}.md
    │
    ├── master_prompt/                 # 主生成提示词
    │   └── {work_id}/                # 按作品分子文件夹
    │       └── {work_id}_master_prompt_v{n}.md
    ├── drafts/                        # 章节草稿
    │   └── {work_id}/                # 按作品分子文件夹
    │       └── {work_id}_draft_v{n}.md
    ├── novel/                         # 完整短篇小说（16000字）
    │   └── {work_id}/
    ├── feedback/                      # 反馈文件
    │   └── {work_id}/                # 按作品分子文件夹
    │       ├── {work_id}_draft_v{n}_feedback.md  # 人类反馈+AI对比报告（合并在同一文件）
    │       └── {work_id}_v{n}_attribution_report.md
    ├── archive/                       # 归档（按小说类型）
    ├── inspiration/                   # 灵感素材库
    │   ├── INDEX.md                  # 素材索引（按技法/标签聚合）
    │   ├── ENTRY_TEMPLATE.md         # 素材条目模板
    │   ├── TECHNIQUE_TEMPLATE.md     # 技法卡片模板
    │   ├── entries/                   # 素材条目
    │   │   └── INS{xxx}_{短名}.md   # 原文+分析+技法提炼
    │   └── techniques/               # 技法卡片（跨素材提炼）
    │       └── {技法名}.md           # 技法说明+关联素材+使用建议
    ├── conversations/                # 对话记录（跨会话上下文）
    │   ├── INDEX.md                  # 对话索引
    │   └── {类别}/                   # 按主题分类
    └── golden_rules.md                # 黄金创作规则
```

## 3. 核心概念

| 概念 | 定义 | 存放位置 | 版本管理 |
|:---|:---|:---|:---|
| **Subagent** | 专家角色，定义"我是谁" | `subagents/{layer}/{name}/v{n}.md` | 独立版本管理 |
| **维度报告** | 对标作品的19维度哲学分析结果 | `workspace/dimension_analysis/` | 关联Subagent版本 |
| **语言游戏** | 维特根斯坦分析师识别的作品类型（如"打脸游戏"、"逆袭游戏"） | 维度报告内 | - |
| **主提示词** | 整合维度报告后的创作指令 | `workspace/master_prompt/` | 独立版本管理 |
| **草稿** | 生成的导语+章节内容 | `workspace/drafts/` | 关联主提示词版本 |
| **完整短篇** | 基于草稿扩展的16000字小说 | `workspace/novel/` | 关联草稿版本 |
| **反馈** | 人类审阅+AI对比的反馈 | `workspace/feedback/` | 按章节组织 |
| **黄金规则** | 从反馈中提炼的永久性规则 | `workspace/golden_rules.md` | 持续积累 |
| **灵感素材** | 从优秀文案/开头/慢剧中收集的原始内容+技法分析 | `workspace/inspiration/entries/` | 按编号管理 |
| **技法卡片** | 从多个素材中提炼的通用创作技法（含适用条件和生成指令） | `workspace/inspiration/techniques/` | 持续积累 |

## 4. Agent 团队架构

本系统采用**19维度哲学分析架构**，通过维特根斯坦分析师智能选择分析维度。

---

### 4.1 元分析层（2个Agent）

> 系统的"大脑"，负责识别作品类型并智能选择分析维度。

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **维特根斯坦分析师** | 识别作品属于哪种"语言游戏"（如打脸游戏、逆袭游戏、甜宠游戏） | 对标作品 | 语言游戏类型报告 |
| **维度选择器** | 根据语言游戏类型决定调用哪些维度Agent | 语言游戏报告 | 维度调用列表 |

---

### 4.2 维度分析层（19个Agent）

> 基于哲学理论的深度分析系统，分为四个层级（Tier）。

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

#### Tier 2.5：本能维度（1个，跨游戏通用）

| Agent | 哲学基础 | 职责 | 适用场景 |
|:---|:---|:---|:---|
| **本能维度分析师** | 进化心理学+维特根斯坦 | 分析语言"逻辑形式"如何激活深层本能反应 | 所有涉及本能驱动的作品 |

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
| **元整合器** | 整合多维度报告，解决冲突，生成融合指令 | 5-19份维度报告 | 主生成提示词 |
| **章节生成师** | 根据主提示词生成内容 | 主提示词+章节要求 | 导语+前三章 |
| **完整小说生成师** | 基于初稿扩展为完整短篇 | 初稿+主提示词 | 16000字完整短篇 |

---

### 4.4 迭代层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **对比分析师** | 对比生成内容与对标作品 | 草稿+对标作品 | AI反馈报告 |
| **定责分析师** | 定位问题出在哪个Agent | 人类反馈+AI反馈 | 定责报告+迭代建议 |
| **迭代优化师** | 优化指定Agent的系统提示词 | 定责报告+原Agent提示词 | 新版Agent提示词 |

---

### 4.5 诊断层（2个Agent，平台数据驱动）

> 基于平台真实数据（漏斗、点击率、留存等）驱动的迭代入口。与迭代层共享后半段管线（attribution-agent → iteration-agent）。

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **数据分诊师** | 解读漏斗数据，定位读者流失区间，生成分诊指令 | 平台数据 + 作品基本信息 | 分诊报告（症状清单+问题区间+分诊指令） |
| **专科诊断师** | 对比问题区间与对标作品同位置，找出病因并追溯到维度Agent | 分诊指令 + 作品 + 对标作品 | 诊断报告（病因+责任追溯+迭代建议） |

**诊断流程**：
```
平台数据 → 数据分诊师（定位症状区间）
         → 专科诊断师（对比内容，分析病因，追溯到维度Agent）
         → attribution-agent（定责，复用现有管线）
         → iteration-agent（迭代维度Agent提示词）
```

**专科诊断师的四个诊断模式**：
| 模式 | 对应漏斗层 | 关注区域 | 核心问题 |
|:---|:---|:---|:---|
| 点击科 | 展示→点击 | 标题/封面/简介/第一句 | 为什么看到了但不点？ |
| 留存科 | 点击→15秒→30秒 | 前200字 | 为什么点进来很快离开？ |
| 沉浸科 | 30秒→60秒 | 200-400字 | 为什么没能沉浸进去？ |
| 追读科 | 60秒→触底+书架 | 400字-结尾+整体 | 为什么中后段放弃/不加书架？ |

---

### 4.6 Agent 调用命令对照表

以下是 Subagent 与 Claude Code 命令的映射关系：

#### 元分析层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `meta_analysis_layer/wittgenstein_analyzer` | `/wittgenstein-analyzer` | `.claude/agents/wittgenstein-analyzer.md` |
| `meta_analysis_layer/dimension_selector` | `/dimension-selector` | `.claude/agents/dimension-selector.md` |

#### 团队编排层（新增）

| 团队Agent | 调用命令 | 配置文件 | 说明 |
|:---|:---|:---|:---|
| 维度分析团队 | `Task(subagent_type="dimension-analysis-team")` | `.claude/agents/dimension-analysis-team.md` | 一键完成维特根斯坦→维度选择→全维度分析 |
| 诊断团队 | `Task(subagent_type="diagnosis-team")` | `.claude/agents/_diagnosis-team.md.bak` | ⚠️ 已禁用（腾出agent槽位），改用分步调用 comparison-agent + attribution-agent |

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

#### 维度分析层 - Tier 2.5 本能维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/instinct_dimension_analyzer` | `/instinct-dimension` | `.claude/agents/instinct-dimension.md` |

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

#### 诊断层（平台数据驱动）

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `diagnosis_layer/platform_triage` | `Task(subagent_type="platform-triage")` | `.claude/agents/platform-triage.md` |
| `diagnosis_layer/content_diagnostician` | `Task(subagent_type="content-diagnostician")` | `.claude/agents/content-diagnostician.md` |

#### 灵感层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `inspiration_layer/inspiration_analyzer` | `Task(subagent_type="inspiration-analyzer")` | `.claude/agents/inspiration-analyzer.md` |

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
   - 选择分析模式：`[1] 标准模式`（13维度） / `[2] 深度模式`（19维度）

2. 创建子目录 `workspace/dimension_analysis/{work_id}/`（如不存在，用 Bash mkdir）

3. **推荐方式：使用团队编排Agent（一键完成）**

   ```
   Task(
     subagent_type="dimension-analysis-team",
     description="维度分析{work_id}",
     prompt="对 {work_id} 执行{标准/深度}模式维度分析"
   )
   ```

   团队Agent内部自动完成：维特根斯坦分析 → 维度选择 → 并行维度分析 → 生成摘要

   **备选方式：手动逐步调用（需要更细粒度控制时）**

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
2. 确定新版本号（查找 workspace/master_prompt/{work_id}/ 下最新版本+1）
3. **分段输出模式（v11.2）**：由于主提示词过长（约1200行），采用分3次调用的方式：

   **第一次调用：生成 Part 1（元数据+创作原则+约束规则）**
   ```
   Task(
     subagent_type="general-purpose",
     description="整合{work_id}主提示词Part1",
     prompt="你的角色定义在 subagents/generation_layer/meta_integrator/v11.2.md，请先读取该文件。
            整合 {work_id} 的维度分析报告（在 workspace/dimension_analysis/{work_id}/ 目录下），
            生成主提示词 Part 1（元数据+创作原则声明+禁止必须行为+场景载体约束）。
            使用 Write 工具新建文件 workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md
            Part 1 末尾添加注释：<!-- Part 1 结束，Part 2 将追加在此处 -->"
   )
   ```

   **第二次调用：生成 Part 2（整合参数+冲突解决+规则检查）**
   ```
   Task(
     subagent_type="general-purpose",
     description="整合{work_id}主提示词Part2",
     prompt="你的角色定义在 subagents/generation_layer/meta_integrator/v11.2.md，请先读取该文件。
            继续整合 {work_id} 的维度分析报告，生成主提示词 Part 2（整合参数摘要+冲突解决记录+规则传达检查）。
            先读取 workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md 确认 Part 1 已存在，
            然后使用 Edit 工具将 Part 2 内容追加到文件末尾（替换 Part 1 末尾的注释）。
            Part 2 末尾添加注释：<!-- Part 2 结束，Part 3 将追加在此处 -->"
   )
   ```

   **第三次调用：生成 Part 3（结构蓝图层）**
   ```
   Task(
     subagent_type="general-purpose",
     description="整合{work_id}主提示词Part3",
     prompt="你的角色定义在 subagents/generation_layer/meta_integrator/v11.2.md，请先读取该文件。
            继续整合 {work_id} 的维度分析报告，生成主提示词 Part 3（结构蓝图层：导语+章节+高潮+结尾蓝图）。
            先读取 workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md 确认 Part 1+2 已存在，
            然后使用 Edit 工具将 Part 3 内容追加到文件末尾（替换 Part 2 末尾的注释）。
            蓝图必须使用6字段三层结构格式（叙事引擎/剧情模式/情感曲线/对标实现/创新约束/关联规则）。"
   )
   ```

4. 等待3个Part全部完成，验证文件完整性
5. 报告整合完成，提示用户执行「生成初稿」

> **注意**：3个Part必须按顺序执行，每个Part完成后再调用下一个。如果某个Part失败，可以单独重试该Part。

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
     prompt="对比 {work_id} 的草稿与对标作品，生成AI对比报告，追加到 workspace/feedback/{work_id}/{work_id}_draft_v{n}_feedback.md 的末尾（在人类反馈之后添加'AI对比分析报告'章节）"
   )
   ```
   > subagent 负责：读取草稿、读取对标作品、对比分析、将报告追加到反馈文件末尾（不覆盖人类反馈）
3. 报告完成，提示用户填写人类反馈后执行「开始迭代」

---

### Skill 6：开始迭代

**触发词**：`开始迭代` / `我要迭代` / `迭代` / `执行迭代`

**前置条件**：`workspace/feedback/` 下有人类反馈和AI反馈

**操作步骤**：

**第一阶段：诊断分析**
1. 询问用户要迭代哪个草稿（work_id）
2. **推荐方式：使用诊断团队（一键完成对比+定责）**
   ```
   Task(
     subagent_type="diagnosis-team",
     description="诊断{work_id}",
     prompt="对 {work_id} 草稿 v{n} 执行完整诊断（对比+定责）"
   )
   ```
   诊断团队内部自动完成：对比分析 → 定责分析 → 生成诊断摘要

   **备选方式：手动逐步调用**
   ```
   Task(subagent_type="comparison-agent", description="对比分析{work_id}", prompt="...")
   # 等待完成后
   Task(subagent_type="attribution-agent", description="定责分析{work_id}", prompt="...")
   ```
3. 向用户展示诊断摘要，询问是否确认执行迭代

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

### Skill 11：保存对话摘要

**触发词**：`保存对话` 或 `/session-summary`

**操作步骤**：
1. 分析当前对话内容，识别主题、类别、涉及的work_id和Agent版本变更
2. 使用 AskUserQuestion 确认保存路径和主题名称
3. 生成结构化摘要，保存到 `workspace/conversations/{类别}/{日期}-{主题}.md`
4. 更新 `workspace/conversations/INDEX.md` 索引
5. 如果对话中产生了新的黄金规则，提醒用户更新 `golden_rules.md`

**类别**：dimension-analysis / generation / iteration / architecture / creative-rules / project-mgmt

**详细流程**：见 `.claude/skills/session-summary/SKILL.md`

---

### Skill 12：收录灵感

**触发词**：`收录灵感`

**操作步骤**：
1. 用户提供素材内容（粘贴文案/开头/对话片段）
2. 询问用户：
   - 来源（平台/作者/链接）
   - 你觉得好在哪（直觉感受）
   - 题材分类（情感/都市/悬疑/玄幻/其他）
3. 生成素材编号（INS001, INS002...，自增）
4. 创建素材条目文件 `workspace/inspiration/entries/INS{xxx}_{短名}.md`，填入原文和用户备注
5. 使用 Task 工具调用灵感分析师：
   ```
   Task(
     subagent_type="inspiration-analyzer",
     description="分析灵感素材INS{xxx}",
     prompt="分析素材 workspace/inspiration/entries/INS{xxx}_{短名}.md，提取技法并更新INDEX.md"
   )
   ```
   > 如果 inspiration-analyzer 不可用（agent槽位不足），使用 general-purpose 替代
6. 检查是否需要创建新的技法卡片（当某技法出现≥2次时）
7. 更新 `workspace/inspiration/INDEX.md`
8. 报告完成，展示提取的技法摘要

---

### Skill 13：平台数据迭代

**触发词**：`平台数据迭代`

**前置条件**：作品已发布到平台，有可用的数据

**操作步骤**：

1. 询问用户：
   - 要诊断哪个作品（work_id）
   - 平台名称（如"番茄小说"）
   - 数据统计周期
   - 核心指标：总展现量、总阅读量、点击率、评论数、点赞数、书架量
   - 漏斗数据：展示人数 → 阅读人数 → 15秒阅读人数 → 30秒阅读人数 → 60秒阅读人数 → 触底人数
   - 其他数据（如有）

2. 使用 Task 工具调用数据分诊师：
   ```
   Task(
     subagent_type="platform-triage",
     description="分诊{work_id}平台数据",
     prompt="对 {work_id} 的平台数据进行分诊分析。平台：{平台名}，数据周期：{周期}。核心指标：{指标数据}。漏斗数据：{漏斗数据}。作品文件：{作品路径}，对标作品：{对标路径}。请生成分诊报告，保存到 workspace/feedback/{work_id}/"
   )
   ```
   > 如果 platform-triage 不可用，使用 general-purpose 替代，prompt 中指定读取 `subagents/diagnosis_layer/platform_triage/v1.md`

3. 等待分诊完成，向用户展示分诊摘要（主要流失点+分诊指令数量）

4. 使用 Task 工具调用专科诊断师（按分诊指令逐条或并行调用）：
   ```
   Task(
     subagent_type="content-diagnostician",
     description="诊断{work_id}{科室名}",
     prompt="根据分诊报告 workspace/feedback/{work_id}/{work_id}_platform_triage_v{n}.md 中的分诊指令{N}，对 {work_id} 进行{科室名}诊断。作品文件：{作品路径}，对标作品：{对标路径}。请生成诊断报告，保存到 workspace/feedback/{work_id}/"
   )
   ```
   > 如果 content-diagnostician 不可用，使用 general-purpose 替代，prompt 中指定读取 `subagents/diagnosis_layer/content_diagnostician/v1.md`

5. 等待诊断完成，向用户展示诊断摘要（病因+责任Agent+迭代建议）

6. 询问用户是否确认执行迭代。如果确认：
   - 将诊断报告作为"反馈"输入，调用现有的 attribution-agent 做定责（如果诊断报告已包含充分的责任追溯，可跳过此步）
   - 调用 iteration-agent 迭代对应的维度Agent提示词

7. 根据迭代层级自动触发后续流程：

   **⚠️ 重要：重新生成必须走两步，禁止直接调用 novel-generator**

   ```
   重新分析（维度Agent）
     → 重新整合（meta-integrator → 新版主提示词）
     → 【第一步】chapter-generator → 全新 draft（新故事概念，新人物/场景/冲突）
     → 【暂停】提示用户阅读 draft，等待用户确认故事设定和方向
     → 【第二步】用户确认后，novel-generator → 完整短篇（基于新 draft 扩展）
   ```

   **原因**：novel-generator 的职责是扩展已有 draft，不是发明新故事。如果跳过 chapter-generator 直接调用 novel-generator，它会沿用旧 draft 的故事骨架，导致新版本与已发布版本高度雷同（平台判抄袭风险）。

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
                              │ 5-19份维度报告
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
| 迭代优化 | `iteration-agent` | ���接修改Agent提示词 |
| 平台数据分诊 | `platform-triage` | 直接在主会话分析漏斗数据 |
| 内容诊断 | `content-diagnostician` | 直接在主会话对比内容找病因 |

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

### Agent 不可用时的 Fallback 机制

**背景**：`.claude/agents/` 目录的 agent 数量受系统提示词容量限制（当前上限约24个自定义 agent）。超出上限的 agent 不会被加载，调用时会报 "Agent type not found" 错误。

**Fallback 规则**：当目标 agent 不可用时，使用 `general-purpose` 替代，并在 prompt 中指定读取对应的 subagent 提示词文件：

```
Task(
  subagent_type="general-purpose",
  description="生成初稿（fallback）",
  prompt="你的角色定义在 subagents/generation_layer/chapter_generator/v9.md，请先读取该文件作为你的系统提示词，然后执行以下任务：根据 {work_id} 的最新主提示词生成导语+前三章，保存到 workspace/drafts/"
)
```

**当前已知不可用的 agent**（超出24个上限被挤掉的）：
- `power-dimension` → fallback 读取 `subagents/dimension_analysis_layer/power_dimension_analyzer/` 最新版本
- `meta-integrator` → fallback 读取 `subagents/generation_layer/meta_integrator/` 最新版本
- `chapter-generator` → fallback 读取 `subagents/generation_layer/chapter_generator/` 最新版本
- `iteration-agent` → fallback 读取 `subagents/iteration_layer/iteration_agent/` 最新版本
- `inspiration-analyzer` → fallback 读取 `subagents/inspiration_layer/inspiration_analyzer/` 最新版本
- `platform-triage` → fallback 读取 `subagents/diagnosis_layer/platform_triage/` 最新版本
- `content-diagnostician` → fallback 读取 `subagents/diagnosis_layer/content_diagnostician/` 最新版本

**注意**：每次新会话开始时，被挤掉的 agent 可能不同。如果调用某个 agent 报错，按此 fallback 机制处理即可。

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
采用**统一子目录方案**：所有工作区目录下均按 work_id 建立子文件夹
  ```
  workspace/
  ├── dimension_analysis/{work_id}/          # 维度分析报告
  │   ├── *.md                               # 最新版报告
  │   └── archive/                           # 旧版本归档
  ├── master_prompt/{work_id}/               # 主生成提示词
  ├── drafts/{work_id}/                      # 章节草稿
  ├── novel/{work_id}/                       # 完整短篇
  └── feedback/{work_id}/                    # 反馈/对比/定责报告
  ```

### 9.3 作品新增流程
1. 触发 `初始化项目`，提供新的对标作品信息
2. 系统自动更新 `project_config.json`，添加新作品到 `reference_works` 数组
3. 后续可独立分析新作品

## 10. 维护守则

### 10.1 架构同步

**当项目结构发生变更时，必须同步更新本文件中的对应章节。**

| 变更类型 | 影响的 CLAUDE.md 章节 |
|:---|:---|
| `.claude/agents/` 新增或删除 Agent | §2 文件夹结构、§4.5 Agent调用命令对照表 |
| `.claude/skills/` 新增或删除 Skill | §2 文件夹结构、§5 Skills |
| `subagents/` 新增分析层或 Agent | §2 文件夹结构、§4 Agent团队架构 |
| `workspace/` 目录结构变更 | §2 文件夹结构、§9.2 文件组织策略 |
| Agent 团队编排变更（如新增/移除团队Agent） | §4.5 团队编排层 |

**操作规范**：
- 新增文件/目录时，在架构树中添加对应条目并简要注释用途
- 删除文件/目录时，从架构树中移除对应条目
- 确保本文件始终是项目的准确地图

### 10.2 对话保存

重要对话结束时，使用 `/session-summary` 保存摘要到 `workspace/conversations/`。

### 10.3 安全删除规则

**重要：版本文件永不直接删除。**

- `subagents/` 下的所有版本文件（v1.md, v2.md...）禁止删除，保证可追溯性
- `workspace/` 下的维度报告、主提示词、草稿、反馈等产出物禁止删除
- 如需清理不再使用的 Agent 配置（如 `.claude/agents/` 中的文件），采用重命名方式（加 `_` 前缀或 `.bak` 后缀），而非直接删除
- 清理前必须告知用户并获得确认

## 11. 工作模式

### 11.1 进度更新模式（`/进度`）

**触发方式**：用户在任务指令前加 `/进度`，如 `/进度 整理所有文件`

**核心原则**：详细 + 高频 = 让用户随时知道我在做什么

#### 行为规则

1. **任务拆分**：将任务拆分成尽可能小的步骤，每个步骤都输出进度
2. **详细信息**：每次更新都包含：进度百分比、当前操作、具体细节、中间结果
3. **高频更新**：批量操作时每处理一小批就更新一次，多步骤任务每完成一个子步骤就更新
4. **技术细节**：显示具体文件名、路径、操作类型、数据量，遇到问题时立即说明

#### 适用场景

- 批量处理文件
- 大量数据分析
- 多步骤复杂任务
- 任何需要较长时间的操作

#### 输出格式示例

```
用户：/进度 整理所有文件

AI：开始整理文件...

进度：5% - 正在扫描根目录
- 找到 3 个子文件夹

进度：10% - 正在扫描第一个文件夹
- 找到 12 个文件
- 发现 3 个需要移动的文件

进度：15% - 正在处理文件 1/12
- 文件：「example.md」
- 操作：移动到目标文件夹
- 状态：完成

...（持续更新）

进度：100% - 完成！
- 共处理 20 个文件
```

#### 技术限制说明

Claude Code 的输出是"一次完整回复"，不是真正的"实时流式输出"。在此模式下：
- 通过多个段落模拟"高频更新"的效果
- 每个段落代表一个阶段的详细进度
- 工具调用之间的文本输出作为进度节点
