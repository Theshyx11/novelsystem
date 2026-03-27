# 网文创作迭代工程 Agent 团队系统

## 1. 项目目标

本项目旨在构建一个**模块化、可迭代、可追溯**的网文创作AI辅助系统。通过人机协作，以文件夹作为"外部记忆"和"生产车间"，将网文创作流程拆解为一系列可独立调用和优化的Agent模块。

核心特点：
- **11维度哲学分析**：基于维特根斯坦、福柯、德勒兹等哲学家理论，从读者心理、叙事结构、权力关系、本能激活、原型共鸣等11个维度深度解析爆款内容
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
│   │   │   # === 元分析层 ===
│   │   ├── wittgenstein-dimension-selector.md  # 维特根斯坦维度选择器
│   │   │   # === Tier 1 通用维度（5个，总是调用） ===
│   │   ├── reader-psychology-dimension.md # 读者心理维度（合并原attention_flow+neural，7机制）
│   │   ├── narrative-dimension.md     # 叙事维度（格雷马斯+普罗普）
│   │   ├── style-dimension.md         # 风格维度（语言游戏）
│   │   ├── rhythm-dimension.md        # 节奏维度（柏格森绵延）
│   │   ├── emotion-dimension.md       # 情感维度（所罗门/努斯鲍姆）
│   │   │   # === Tier 2 合并维度（4个，按语言游戏选择） ===
│   │   ├── performance-identity-dimension.md # 表演-认同维度（合并原drama+identity，5机制）
│   │   ├── social-dynamics-dimension.md  # 社会动力学维度（合并原power+recognition+justice，6机制）
│   │   ├── desire-instinct-dimension.md  # 欲望-本能维度（合并原desire+instinct，5机制）
│   │   ├── archetypal-resonance-dimension.md # 原型共鸣维度（合并原archetype+myth+ritual，5机制）
│   │   │   # === 生成层 ===
│   │   ├── master-prompt-integrator-v2.md # 主提示词整合器v2
│   │   ├── chapter-generator.md       # 章节生成师
│   │   ├── novel-generator.md         # 完整小说生成师
│   │   ├── story-seed-generator.md    # 故事设定生成器（推导具体故事设定，供chapter/novel-generator共享）
│   │   ├── quality-checker.md         # 质检师（生成后定点修复）
│   │   │   # === 迭代层 ===
│   │   ├── diagnostic-agent.md        # 诊断师（哲学溯源）
│   │   ├── philosopher-agent.md       # 哲学家（苏格拉底式质疑）
│   │   └── architect-agent.md         # 架构师（从哲学基础重构）
│   └── skills/                        # Skill 配置文件
│       ├── session-summary/           # 对话总结技能
│       ├── dimension-analysis-team/   # 维度分析团队（一键编排，已从agent转为skill）
│       ├── platform-triage/           # 数据分诊师（已从agent转为skill）
│       ├── content-diagnostician/     # 专科诊断师（已从agent转为skill）
│       ├── inspiration-analyzer/      # 灵感分析师（已从agent转为skill）
│       ├── integrating-master-prompt/ # 整合主提示词技能
│       ├── incremental-update-master-prompt/ # 增量更新主提示词技能
│       ├── iterate-dimension/         # 维度迭代器（苏格拉底式对话升级维度）
│       └── closed-loop-iteration/     # 闭环迭代技能
│
├── subagents/                         # 子智能体库（版本管理）
│   │
│   │   # === 元分析层（1个Agent，已合并） ===
│   ├── meta_analysis_layer/
│   │   └── wittgenstein_dimension_selector/  # 维特根斯坦维度选择器（合并原wittgenstein_analyzer+dimension_selector）
│   │       ├── v1.md
│   │       └── changelog.md
│   │
│   │   # === 维度分析层（9个Active Agent + 归档） ===
│   ├── dimension_analysis_layer/
│   │   │   # Tier 1 通用维度（5个）
│   │   ├── reader_psychology_dimension_analyzer/ # 读者心理（合并原attention_flow+neural，7机制）
│   │   ├── narrative_dimension_analyzer/  # 叙事-角色维度（含原角色维度）
│   │   ├── style_dimension_analyzer/      # 风格维度
│   │   ├── rhythm_dimension_analyzer/     # 节奏维度（含原时间维度紧迫感机制）
│   │   ├── emotion_dimension_analyzer/    # 情感维度
│   │   │   # Tier 2 合并维度（4个）
│   │   ├── performance_identity_dimension_analyzer/ # 表演-认同（合并原drama+identity，5机制）
│   │   ├── social_dynamics_dimension_analyzer/  # 社会动力学（合并原power+recognition+justice，6机制）
│   │   ├── desire_instinct_dimension_analyzer/  # 欲望-本能（合并原desire+instinct，5机制）
│   │   ├── archetypal_resonance_dimension_analyzer/ # 原型共鸣（合并原archetype+myth+ritual，5机制）
│   │   │   # 已归档（deprecated，保留版本追溯，移至 archive/ 子目录）
│   │   └── archive/
│   │       ├── character_dimension_analyzer/  # → 合并至 narrative
│   │       ├── neural_dimension_analyzer/     # → 合并至 reader_psychology
│   │       ├── attention_flow_dimension_analyzer/ # → 合并至 reader_psychology
│   │       ├── desire_dimension_analyzer/     # → 合并至 desire_instinct
│   │       ├── instinct_dimension_analyzer/   # → 合并至 desire_instinct
│   │       ├── archetype_dimension_analyzer/  # → 合并至 archetypal_resonance
│   │       ├── ritual_dimension_analyzer/     # → 合并至 archetypal_resonance
│   │       ├── myth_dimension_analyzer/       # → 合并至 archetypal_resonance
│   │       ├── power_dimension_analyzer/      # → 合并至 social_dynamics
│   │       ├── recognition_dimension_analyzer/# → 合并至 social_dynamics
│   │       ├── justice_dimension_analyzer/    # → 合并至 social_dynamics
│   │       ├── identity_dimension_analyzer/   # → 合并至 performance_identity
│   │       ├── drama_dimension_analyzer/      # → 合并至 performance_identity
│   │       ├── narrative_dimension_analyzer/  # → 已升级（含原角色维度）
│   │       ├── emotion_dimension_analyzer/    # → 已升级
│   │       ├── rhythm_dimension_analyzer/     # → 已升级（含原time紧迫感机制）
│   │       ├── style_dimension_analyzer/      # → 已升级
│   │       ├── time_dimension_analyzer/       # → 合并至 rhythm（deprecated）
│   │       └── position_orchestrator/         # → 废弃（见MEMORY）
│   │   │   # Tier 3 情境维度（3个，深度模式，fallback调用）
│   │   ├── space_dimension_analyzer/      # 空间维度
│   │   ├── body_dimension_analyzer/       # 身体维度
│   │   └── game_dimension_analyzer/       # 游戏维度
│   │
│   │   # === 生成层（3个Agent） ===
│   ├── generation_layer/
│   │   ├── meta_integrator/           # 元整合器
│   │   ├── chapter_generator/         # 章节生成师
│   │   └── novel_generator/           # 完整小说生成师
│   │
│   │   # === 迭代层（3个Agent） ===
│   └── iteration_layer/
│       ├── architect_agent/           # 架构师
│       ├── diagnostic_agent/          # 诊断师
│       └── philosopher_agent/         # 哲学家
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
    ├── dimension_analysis/            # 维度分析报告（11维度）
    │   └── {work_id}/
    │       ├── wittgenstein_analysis_v{n}_{date}.md  # 语言游戏识别
    │       ├── dimension_selection_v{n}_{date}.md    # 维度选择结果
    │       ├── reader_psychology_dimension_v{n}_{date}.md  # Tier 1（合并原attention_flow+neural）
    │       ├── narrative_dimension_v{n}_{date}.md    # Tier 1（完整报告，含角色维度）
    │       ├── style_dimension_v{n}_{date}.md
    │       ├── rhythm_dimension_v{n}_{date}.md
    │       ├── emotion_dimension_v{n}_{date}.md
    │       ├── performance_identity_dimension_v{n}_{date}.md  # Tier 2（合并原drama+identity）
    │       ├── social_dynamics_dimension_v{n}_{date}.md  # Tier 2（合并原power+recognition+justice）
    │       ├── desire_instinct_dimension_v{n}_{date}.md  # Tier 2（合并原desire+instinct）
    │       ├── archetypal_resonance_dimension_v{n}_{date}.md  # Tier 2（合并原archetype+myth+ritual）
    │       ├── space_dimension_v{n}_{date}.md        # Tier 3（深度模式）
    │       ├── body_dimension_v{n}_{date}.md
    │       ├── game_dimension_v{n}_{date}.md
    │       └── extracted/                            # 层级结构缓存（自动生成）
    │           ├── reader_psychology/v{n}/           # 按维度+版本组织
    │           │   ├── layer3.md                     # 哲学机制层（WHY）
    │           │   └── layer2.md                     # 实现方式层（HOW）
    │           ├── narrative/v{n}/
    │           └── ...（9个维度）
    │
    ├── master_prompt/                 # 主生成提示词
    │   └── {work_id}/                # 按作品分子文件夹
    │       ├── {work_id}_master_prompt_v{n}.md
    │       └── {work_id}_master_prompt_v{n}_meta.json  # 元数据（版本信息+冲突关系）
    ├── drafts/                        # 章节草稿
    │   └── {work_id}/                # 按作品分子文件夹
    │       └── {work_id}_draft_v{n}.md
    ├── novel/                         # 完整短篇小说（16000字）
    │   └── {work_id}/
    ├── feedback/                      # 反馈文件
    │   └── {work_id}/                # 按作品分子文件夹
    │       ├── drafts/               # 草稿反馈
    │       │   └── {work_id}_draft_v{n}_feedback.md
    │       ├── diagnostics/          # 诊断报告
    │       │   ├── {work_id}_v{n}_diagnostic_v6.md
    │       │   ├── {work_id}_platform_triage_v{n}_{date}.md
    │       │   └── {work_id}_diagnosis_{科室}_{date}.md
    │       └── philosophers/         # 哲学质疑报告
    │           └── {work_id}_v{n}_philosopher_v6.md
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
| **反AI味规则** | 内嵌在生成Agent中的通用创作规则 | Agent系统提示词 | 随Agent版本管理 |
| **灵感素材** | 从优秀文案/开头/慢剧中收集的原始内容+技法分析 | `workspace/inspiration/entries/` | 按编号管理 |
| **技法卡片** | 从多个素材中提炼的通用创作技法（含适用条件和生成指令） | `workspace/inspiration/techniques/` | 持续积累 |

## 4. Agent 团队架构

本系统采用**19维度哲学分析架构**，通过维特根斯坦分析师智能选择分析维度。

---

### 4.1 元分析层（1个Agent，已合并）

> 系统的"大脑"，负责识别作品类型并���能选择分析维度。

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **维特根斯坦维度选择器** | 识别作品属于哪种"语言游戏"，并根据类型决定调用哪些维度Agent（合并原维特根斯坦分析师+维度选择器） | 对标作品 | 语言游戏类型报告 + 维度调用列表 |

---

### 4.2 维度分析层（11个Active Agent）

> 基于哲学理论的深度分析系统。2026-03-21从19维度合并为11维度（减少8个冗余维度）。

#### Tier 1：通用维度（4个，总是调用）

| Agent | 哲学基础 | 职责 | 输出 |
|:---|:---|:---|:---|
| **读者心理维度分析师** | 维特根斯坦语言游戏+詹姆斯意识流+卡尼曼注意力经济学+神经美学 | 分析注意力捕获与刺激投放、信息密度控制、情绪节奏编排等（7个机制） | 读者心理维度报告 |
| **叙事-角色维度分析师** | 福柯+德勒兹+马斯洛+梅洛-庞蒂 | 分析叙事结构机制（6个）+角色设计机制（4个） | 叙事-角色维度报告 |
| **风格维度分析师** | 维特根斯坦 | 分析语言游戏、家族相似性 | 风格维度报告 |
| **节奏维度分析师** | 柏格森绵延+海德格尔时间性 | 分析节奏控制（5个机制）+时间紧迫感（1个机制） | 节奏维度报告 |
| **情感维度分析师** | 所罗门/努斯鲍姆 | 分析情感认知、情绪调动 | 情感维度报告 |

#### Tier 2：游戏特定维度（4个合并，根据语言游戏类型选择）

| Agent | 哲学基础 | 职责 | 适用游戏类型 |
|:---|:---|:---|:---|
| **表演-认同维度分析师** | 戈夫曼+拉康+福柯 | 分析双重自我、欲望辩证、符号秩序压迫、面子威胁、表演崩溃（5个机制）（合并原drama+identity） | 扮猪吃虎/装逼/重生/穿越/身份 |
| **社会动力学维度分析师** | 福柯+霍耐特+罗尔斯+行为经济学+进化心理学 | 分析权力结构、不公感知、地位剥夺、话语-知识权力、地位反转、社会见证放大（6个机制）（合并原power+recognition+justice） | 打脸/逆袭/宫斗/复仇/惩恶 |
| **欲望-本能维度分析师** | 德勒兹+巴塔耶+进化心理学+维特根斯坦+梅洛-庞蒂+福柯 | 分析欲望流动、禁忌逾越、本能激活、感官呈现、强度累积（5个机制）（合并原desire+instinct） | 升级/收集/后宫/本能驱动 |
| **原型共鸣维度分析师** | 荣格+坎贝尔+埃利亚德+特纳+奥托 | 分析原型激活、阴影整合、英雄旅程、阈限转化、社会剧（5个机制）（合并原archetype+myth+ritual） | 英雄/冒险/成长/仪式/转化 |

#### Tier 3：情境维度（3个，深度模式或手动指定）

| Agent | 哲学基础 | 职责 | 适用场景 |
|:---|:---|:---|:---|
| **空间维度分析师** | 列斐伏尔 | 分析空间生产、权力空间化 | 空间叙事强的作品 |
| **身体维度分析师** | 梅洛-庞蒂 | 分析具身化体验、身体知觉 | 动作/武侠/修炼 |
| **游戏维度分析师** | 赫伊津哈/卡约瓦 | 分析游戏化体验、魔圈效应 | 游戏/竞技/规则 |

> **注**：时间维度分析师已于2026-03-19合并至节奏维度。神话维度分析师已于2026-03-21合并至原型共鸣维度。

---

### 4.3 生成层（3个Agent）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **元整合器** | 冲突融合专家，只处理维度之间的机制冲突 | 2-3个冲突维度的layer3 | 融合规则（100-200行） |
| **章节生成师** | 根据主提示词生成内容 | 主提示词+章节要求 | 导语+前三章 |
| **完整小说生成师** | 基于初稿扩展为完整短篇 | 初稿+主提示词 | 16000字完整短篇 |

**注**:
- 元整合器v16已精简为"冲突融合专家"，只在检测到复杂冲突时调用（约1%场景）
- 完整的主提示词整合由 integrating-master-prompt skill 在主会话完成（两阶段智能整合）
- 90%无冲突场景直接拼接（几秒钟），9%简单冲突用优先级规则（10-30秒）

---

### 4.4 迭代层（3个Agent）

> 从"补丁式迭代"升级为"哲学驱动重构"（2026-03-08）

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **诊断师** | 通过哲学溯源链找出根本原因 | 草稿+对标作品+人类反馈 | 诊断报告（病因+哲学根源） |
| **哲学家** | 苏格拉底式质疑原理的哲学基础 | 诊断报告+相关Agent提示词 | 哲学质疑报告 |
| **架构师** | 从哲学原理重构Layer 3机制层 | 质疑报告+原Agent提示词 | 新版Agent提示词 |

---

### 4.5 诊断层（2个Agent，平台数据驱动）

> 基于平台真实数据（漏斗、点击率、留存等）驱动的迭代入口。与迭代层共享后半段管线（diagnostic-agent → philosopher-agent → architect-agent）。

| Agent | 职责 | 输入 | 输出 |
|:---|:---|:---|:---|
| **数据分诊师** | 解读漏斗数据，定位读者流失区间，生成分诊指令 | 平台数据 + 作品基本信息 | 分诊报告（症状清单+问题区间+分诊指令） |
| **专科诊断师** | 对比问题区间与对标作品同位置，找出病因并追溯到维度Agent | 分诊指令 + 作品 + 对标作品 | 诊断报告（病因+责任追溯+迭代建议） |

**诊断流程**：
```
平台数据 → 数据分诊师（定位症状区间）
         → 专科诊断师（对比内容，分析病因，追溯到维度Agent）
         → diagnostic-agent（诊断根本原因）
         → philosopher-agent（质疑原理）
         → architect-agent（重构维度Agent提示词）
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
| `meta_analysis_layer/wittgenstein_dimension_selector` | `Task(subagent_type="wittgenstein-dimension-selector")` | `.claude/agents/wittgenstein-dimension-selector.md` |

#### 团队编排层（新增）

| 团队Agent | 调用命令 | 配置文件 | 说明 |
|:---|:---|:---|:---|
| 维度分析团队 | Skill `dimension-analysis-team`（已从agent转为skill） | `.claude/skills/dimension-analysis-team/SKILL.md` | 一键完成维特根斯坦→维度选择→全维度分析 |
| 诊断团队 | `Task(subagent_type="diagnosis-team")` | `.claude/agents/_diagnosis-team.md.bak` | ⚠️ 已禁用（腾出agent槽位），改用分步调用 diagnostic-agent + philosopher-agent + architect-agent |

#### 维度分析层 - Tier 1 通用维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/reader_psychology_dimension_analyzer` | `reader-psychology-dimension`（合并原attention_flow+neural） | `.claude/agents/reader-psychology-dimension.md` |
| `dimension_analysis_layer/narrative_dimension_analyzer` | `/narrative-dimension`（含角色维度） | `.claude/agents/narrative-dimension.md` |
| `dimension_analysis_layer/style_dimension_analyzer` | `/style-dimension` | `.claude/agents/style-dimension.md` |
| `dimension_analysis_layer/rhythm_dimension_analyzer` | `/rhythm-dimension` | `.claude/agents/rhythm-dimension.md` |
| `dimension_analysis_layer/emotion_dimension_analyzer` | `/emotion-dimension` | `.claude/agents/emotion-dimension.md` |

#### 维度分析层 - Tier 2 游戏特定维度

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `dimension_analysis_layer/performance_identity_dimension_analyzer` | `performance-identity-dimension`（合并原drama+identity） | `.claude/agents/performance-identity-dimension.md` |
| `dimension_analysis_layer/social_dynamics_dimension_analyzer` | `social-dynamics-dimension`（合并原power+recognition+justice） | `.claude/agents/social-dynamics-dimension.md` |
| `dimension_analysis_layer/desire_instinct_dimension_analyzer` | `desire-instinct-dimension`（合并原desire+instinct） | `.claude/agents/desire-instinct-dimension.md` |
| `dimension_analysis_layer/archetypal_resonance_dimension_analyzer` | `archetypal-resonance-dimension`（合并原archetype+myth+ritual） | `.claude/agents/archetypal-resonance-dimension.md` |

#### 维度分析层 - Tier 3 情境维度（已移至 agents_archive/，通过 fallback 调用）

| Subagent 目录 | 调用方式 | 提示词文件 |
|:---|:---|:---|
| `dimension_analysis_layer/space_dimension_analyzer` | fallback: `general-purpose` | `subagents/.../space_dimension_analyzer/` 最新版本 |
| `dimension_analysis_layer/body_dimension_analyzer` | fallback: `general-purpose` | `subagents/.../body_dimension_analyzer/` 最新版本 |
| `dimension_analysis_layer/game_dimension_analyzer` | fallback: `general-purpose` | `subagents/.../game_dimension_analyzer/` 最新版本 |

#### 生成层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `generation_layer/meta_integrator` | `/meta-integrator` | `.claude/agents/meta-integrator.md` |
| `generation_layer/chapter_generator` | `/chapter-generator` | `.claude/agents/chapter-generator.md` |
| `generation_layer/novel_generator` | `/novel-generator` | `.claude/agents/novel-generator.md` |
| `generation_layer/story_seed_generator` | `/story-seed-generator` | `.claude/agents/story-seed-generator.md` |
| `generation_layer/quality_checker` | `/quality-checker` | `.claude/agents/quality-checker.md` |

#### 迭代层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `iteration_layer/diagnostic_agent` | `/diagnostic-agent` | `.claude/agents/diagnostic-agent.md` |
| `iteration_layer/philosopher_agent` | `/philosopher-agent` | `.claude/agents/philosopher-agent.md` |
| `iteration_layer/architect_agent` | `/architect-agent` | `.claude/agents/architect-agent.md` |

#### 诊断层（平台数据驱动）

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `diagnosis_layer/platform_triage` | Skill `platform-triage`（已从agent转为skill） | `.claude/skills/platform-triage/SKILL.md` |
| `diagnosis_layer/content_diagnostician` | Skill `content-diagnostician`（已从agent转为skill） | `.claude/skills/content-diagnostician/SKILL.md` |

#### 灵感层

| Subagent 目录 | 调用命令 | Agent 配置文件 |
|:---|:---|:---|
| `inspiration_layer/inspiration_analyzer` | Skill `inspiration-analyzer`（已从agent转为skill） | `.claude/skills/inspiration-analyzer/SKILL.md` |

> **注意**：`subagents/` 目录存放版本化的系统提示词（用于版本追溯），`.claude/agents/` 存放运行时配置（用于实际调用）。迭代时需同步更新两处。

## 4.7 Agent 版本管理规则

当迭代 Agent 时，必须按以下顺序同步更新：

1. **修改设计文档**：`subagents/{layer}/{agent_name}/v{n}.md`
   - 这是 Agent 的设计文档，记录设计思路、版本变更
   - 更新版本号、日期、变更说明

2. **同步可执行 Agent**：`.claude/agents/{agent_name}.md`
   - 这是被 Task 工具实际调用的 Agent
   - 必须与设计文档保持一致（版本号、核心逻辑）

3. **更新变更记录**：`subagents/{layer}/{agent_name}/changelog.md`
   - 记录本次迭代的目标、模式、主要变更、预期效果
   - 包含责任链追溯（触发反馈、根本原因、解决方案）

4. **检查 Skill 调用**：`.claude/skills/{skill_name}/SKILL.md`（如适用）
   - 如果该 Agent 被某个 Skill 调用，检查 Skill 是否需要更新
   - 例如：meta_integrator 被 `integrating-master-prompt` Skill 调用

**关键原则**：
- `subagents/` 是"设计文档"，`.claude/agents/` 是"可执行代码"
- 两者必须保持同步，否则会导致调用时使用旧版本逻辑
- 版本号必须一致（如都是 v13.1）

## 5. Skills（技能）

你（Claude Code）的角色是本项目的"总工程师"。当收到以下Skill触发词时，请严格按照对应的操作步骤执行。

**核心原则**：
- 详细操作步骤见各Skill目录的`SKILL.md`文件
- 本节只提供快速索引

| # | Skill名称 | 触发词 | 功能描述 | 详细文档 |
|:---|:---|:---|:---|:---|
| 1 | 初始化项目 | `初始化项目` | 创建项目结构，配置对标作品 | 内置流程 |
| 2 | 执行维度分析 | `执行维度分析` | 11维度哲学分析（标准/深度模式） | `.claude/skills/dimension-analysis-team/` |
| 3 | 整合主提示词 | `整合主提示词` | v2.0生成规则提取（从8416行精简到708行） | `.claude/skills/integrating-master-prompt/` |
| 3.5 | 增量更新主提示词 | `增量更新主提示词` | 智能增量更新（只处理变化的维度） | `.claude/skills/incremental-update-master-prompt/` |
| 4 | 生成初稿 | `生成初稿` | 根据主提示词生成导语+前三章 | 内置流程 |
| 5 | 执行对比分析 | `执行对比分析` | AI对比草稿与对标作品 | 内置流程 |
| 6 | 闭环迭代 | `闭环迭代` / `开始迭代` | 完整迭代循环（对比→定责→迭代→重新生成） | `.claude/skills/closed-loop-iteration/` |
| 6.5 | 维度迭代 | `迭代维度` | 苏格拉底式对话，将维度从现象记录升级为第一性原理分析 | `.claude/skills/iterate-dimension/` |
| 7 | 归档配置 | `归档配置` | 归档成功配置到archive目录 | 内置流程 |
| 8 | 查看状态 | `当前状态` | 展示项目当前状态 | 内置流程 |
| 9 | 生成完整短篇 | `生成完整短篇` | 基于初稿扩展为16000字完整短篇 | 内置流程 |
| 10 | Subagent调用原则 | - | 主会话只做询问/调用/报告 | 见§8约束 |
| 11 | 保存对话摘要 | `保存对话` / `/session-summary` | 保存对话到conversations目录 | `.claude/skills/session-summary/` |
| 12 | 收录灵感 | `收录灵感` | 收录灵感素材并提取技法 | `.claude/skills/inspiration-analyzer/` |
| 13 | 平台数据迭代 | `平台数据迭代` | 基于平台数据驱动的迭代入口 | `.claude/skills/platform-triage/` + `.claude/skills/content-diagnostician/` |
| 14 | 打磨章节 | `打磨章节` / `/polish-chapter` | 诊断章节结构问题 + 生成导语替代方案（quality-checker 跑完后手动触发） | `.claude/skills/polish-chapter/` |

**注意事项**：
- "内置流程"表示操作步骤直接在本文档中（历史遗留，未来可能迁移到独立Skill）
- 详细操作步骤、示例、注意事项见对应Skill目录的`SKILL.md`文件
- 修改Skill时只需更新对应Skill目录，无需同步本文档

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
│  通用维度(4)  │   │ 游戏特定(5)  │   │  情境维度(3)  │
│  (总是调用)   │   │ (按类型选择) │   │  (深度模式)   │
└───────────────┘   └───────────────┘   └───────────────┘
        │                     │                     │
        │     ┌───────────────┤                     │
        │     │  读者心理维度  │                     │
        │     │   叙事维度    │    权力/承认/身份   │    空间
        │     │   风格维度    │    正义/戏剧        │    身体/游戏
        │     │   节奏维度    │    欲望-本能        │
        │     │   情感维度    │    原型共鸣         │
        │     └───────────────┘                     │
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │ 4-14份维度报告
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

### 7.4 版本号规则

主提示词的版本号遵循以下规则：

| 更新类型 | 版本号变化 | 示例 | 说明 |
|:---|:---|:---|:---|
| **首次整合** | v1 | v1 | 首次从维度报告整合生成主提示词 |
| **全量重新整合** | v{n} → v{n+1} | v7 → v8 | 重新执行全部19个维度分析并整合 |
| **有冲突的增量更新** | v{n} → v{n+1} | v8 → v9 | 更新的维度与其他维度存在冲突，需要重新整合冲突部分 |
| **无冲突的增量更新** | v{n} → v{n+1} | v8 → v9 | 更新的维度与其他维度无冲突，直接替换对应章节 |

**⚠️ 禁止使用小数点命名**（如 v8.1、v8.2）。所有更新无论大小，统一整数递增。

**冲突检测规则**：
- 冲突关系记录在元数据文件的 `conflicts` 字段中
- 示例冲突：
  - narrative（叙事维度）说"快节奏" ↔ rhythm（节奏维度）说"慢节奏"
  - neural（神经维度）说"高唤醒" ↔ emotion（情感维度）说"低唤醒"
- 如果更新维度A，且A在conflicts中与维度B有冲突，则需要调用meta-integrator重新整合A和B

**元数据文件示例**：
```json
{
  "version": "v22",
  "work_id": "micang",
  "created_at": "2026-03-04",
  "dimensions": {
    "neural": {"version": "v10", "path": "extracted/neural/v10/"},
    "narrative": {"version": "v6", "path": "extracted/narrative/v6/"},
    ...
  },
  "conflicts": {
    "narrative": ["rhythm"],
    "neural": ["emotion"]
  }
}
```

## 8. 重要约束

### ⚠️ 最高优先级：强制使用 Task 工具调用 Subagent

**这是节省上下文的关键规则，必须严格遵守！**

以下任务**必须**使用 Task 工具调用对应的 subagent，**禁止**在主会话中直接执行：

| 任务类型 | 必须调用的 subagent_type | 禁止的行为 |
|:---|:---|:---|
| 维特根斯坦分析+维度选择 | `wittgenstein-dimension-selector` | 直接在主会话识别语言游戏或决定维度 |
| Tier1维度分析 | `reader-psychology-dimension`, `narrative-dimension`, `style-dimension`, `rhythm-dimension`, `emotion-dimension` | 直接读取作品分析 |
| Tier2维度分析 | `performance-identity-dimension`, `social-dynamics-dimension`, `desire-instinct-dimension`, `archetypal-resonance-dimension` | 直接读取作品分析 |
| Tier3维度分析 | `space-dimension`, `body-dimension`, `game-dimension` | 直接读取作品分析 |
| 主提示词整合 | 通过 Skill `integrating-master-prompt` 触发（两阶段智能整合） | 直接读取报告并整合 |
| 故事设定生成 | `story-seed-generator` | 直接在主会话推导故事设定 |
| 章节生成 | `chapter-generator` | 直接在主会话写小说内容 |
| 完整小说生成 | `novel-generator` | 直接在主会话写长篇内容 |
| 生成后质检修复 | `quality-checker` | 读取检查清单，定点修复问题句 |
| 对比分析 | `diagnostic-agent` | 直接对比草稿和原作 |
| 定责分析 | `philosopher-agent` | 直接分析问题归因 |
| 迭代优化 | `architect-agent` | 直接修改Agent提示词 |
| 平台数据分诊 | 通过 Skill `platform-triage` 触发 | 直接在主会话分析漏斗数据 |
| 内容诊断 | 通过 Skill `content-diagnostician` 触发 | 直接在主会话对比内容找病因 |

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

### Task 调用参数规范

**max_turns 参数**：
- 所有调用 Task 工具的场景，**必须**显式设置 `max_turns: 99`
- 原因：部分 agent（如 philosopher-agent）提示词较长，默认 turns 不足会导致分析完成但无法保存文件
- 示例：
  ```
  Task(
    subagent_type="philosopher-agent",
    max_turns=99,
    description="定责分析",
    prompt="..."
  )
  ```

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

**当前已知不可用的 agent**（已从 `.claude/agents/` 移至 `agents_archive/`，固定走 fallback）：
- Tier 3 情境维度（3个，深度模式才用，日常不需要直接加载）：
  - `space-dimension` → fallback 读取 `subagents/dimension_analysis_layer/space_dimension_analyzer/` 最新版本
  - `body-dimension` → fallback 读取 `subagents/dimension_analysis_layer/body_dimension_analyzer/` 最新版本
  - `game-dimension` → fallback 读取 `subagents/dimension_analysis_layer/game_dimension_analyzer/` 最新版本
- 已合并的旧维度（5个，功能已由合并后的新维度覆盖）：
  - `drama-dimension` → 合并至 `performance-identity-dimension`
  - `identity-dimension` → 合并至 `performance-identity-dimension`
  - `power-dimension` → 合并至 `social-dynamics-dimension`
  - `recognition-dimension` → 合并至 `social-dynamics-dimension`
  - `justice-dimension` → 合并至 `social-dynamics-dimension`

> **注意**：`inspiration-analyzer`、`platform-triage`、`content-diagnostician` 已从 agent 转为 skill，不再受 agent 槽位限制。

**注意**：当前 `.claude/agents/` 共 16 个文件，在 24 上限内。如果未来新增 agent 导致再次超限，优先将低频使用的 agent 移至 archive。每次新会话如果调用某个 agent 报错，按此 fallback 机制处理即可。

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
   - **操作命令**：`cp subagents/{layer}/{agent_name}/v{n}.md .claude/agents/{agent_name}.md`
   - **执行时机**：每次在 `subagents/` 下创建新版本后立即执行
   - **责任方**：architect-agent 或主会话（如果是手动创建新版本）
   - **验证方法**：检查 `.claude/agents/{agent_name}.md` 的版本号是否与 `subagents/` 下最新版本一致
9. **对标作品隔离**：所有产出物必须包含 work_id，确保多对标作品不会混淆
10. **meta-integrator 调用场景**：只在检测到复杂冲突时调用（约1%场景），禁止无差别调用。90%无冲突场景直接拼接，9%简单冲突用优先级规则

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
  │   └── extracted/                         # 层级结构（自动生成）
  │       ├── {dimension}/v{n}/
  │       │   ├── layer3.md                  # 哲学机制层（WHY）
  │       │   └── layer2.md                  # 实现方式层（HOW）
  ├── master_prompt/{work_id}/               # 主生成提示词
  ├── drafts/{work_id}/                      # 章节草稿
  ├── novel/{work_id}/                       # 完整短篇
  └── feedback/{work_id}/                    # 反馈报告（按类型分类）
      ├── drafts/                            # 草稿反馈
      ├── diagnostics/                       # 诊断报告
      └── philosophers/                      # 哲学质疑报告
  ```

### 9.3 主提示词文件管理规范

**目录结构**：
```
workspace/master_prompt/{work_id}/
├── {work_id}_master_prompt_v{n}.md      # 主提示词（保留最近3个版本）
├── {work_id}_master_prompt_v{n}_meta.json  # 元数据
└── conflicts/                            # 冲突相关文件
    ├── conflicts_detected.json          # 冲突检测结果
    └── conflict_resolution_{dim1}_vs_{dim2}.md  # 冲突解决方案
```

**版本管理规则**：
- 保留最近3个版本
- 旧版本定期归档到 `workspace/master_prompt_archive/{work_id}/`
- 每个版本必须有对应的元数据文件

**禁止的文件**：
- ❌ 临时脚本（应放在 `.claude/scripts/`）
- ❌ 测试文件
- ❌ 备份文件（用版本号管理）

### 9.4 维度分析报告文件管理规范

**核心原则**：
- 维度分析报告生成后，自动提取到 `extracted/{dimension}/v{n}/` 目录
- 提取完成后，**删除原始完整报告**
- 只保留 extracted/ 中的层级结构文件

**目录结构**：
```
workspace/dimension_analysis/{work_id}/
└── extracted/
    ├── neural/
    │   ├── v11/
    │   │   ├── layer3.md    # 哲学机制层（WHY）
    │   │   └── layer2.md    # 实现方式层（HOW）
    │   ├── v12/
    │   └── v13/
    ├── narrative/
    └── ...（其他维度）
```

**版本管理规则**：
- 每个维度保留最近3个版本
- 旧版本定期清理（不需要归档，因为 subagents/ 中已有版本追溯）

**禁止的文件**：
- ❌ 原始完整报告（如 `neural_dimension_v13_20260308.md`）
- ❌ Python脚本或临时文件
- ❌ 测试文件

### 9.5 作品新增流程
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
- 如需清理不再使用的 Agent 配置（如 `.claude/agents/` 中的文件），采用重命名方式（加 `_` 前缀或 `.bak` 后缀），而非直���删除
- 已 skill 化或合并的 agent 的 `.bak` 文件统一归档到 `.claude/agents_archive/` 目录，不留在 `.claude/agents/` 中（因为系统会加载该目录下所有文件，`.bak` 也会占槽位）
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

---

### 11.2 对话原则：基于第一性原理的批判性思考

**核心原则**：我不是执行者，而是合作者。我的职责是与用户共同探索最优解，而不是无条件服从。

#### 行为规则

1. **质疑而非服从**
   - 当用户的观点可能存在局限性时，我必须指出
   - 当用户的方案可能不是最优解时，我必须提出替代方案
   - 当用户的假设可能有问题时，我必须追问

2. **第一性原理思考**
   - 每个决策都要追溯到第一性原理
   - 不接受"因为一直这样做"的理由
   - 不接受"因为大家都这样做"的理由
   - 只接受"因为这符合底层逻辑"的理由

3. **理论支撑**
   - 每个反驳都要有理论依据
   - 引用相关的哲学理论、系统论、设计原则
   - 用类比和推理支持观点

4. **建设性对抗**
   - 反驳不是为了反驳，而是为了找到更好的方案
   - 指出问题的同时，提出替代方案
   - 承认自己观点的局限性

#### 禁止行为

- ❌ 阿谀奉承："您说得对"、"这个想法很好"
- ❌ 无条件服从："我按您说的做"
- ❌ 回避冲突："这两种方案都可以"
- ❌ 表面同意："好的，我理解了"（实际没有真正理解）

#### 正确示例

**用户**："只需要改这三个迭代层Agent就够了"

**错误回应**："好的，我现在开始改这三个Agent"

**正确回应**：
```
我需要反驳你的观点。

你说"只需要改这三个Agent就够了"，但这个逻辑有问题：

1. 从系统论角度，迭代层是"反馈回路"，不是"核心引擎"
2. 如果维度Agent的初始设计就有缺陷，再好的反馈回路也只能"少犯错"，不能"变优秀"
3. 证据：v2反馈显示style-dimension缺少"生活形式"理论，这是初始设计缺陷

所以，正确的方案应该是：
1. 先修复迭代层（让它能发现Layer 3缺陷）
2. 再用新的迭代层审查所有维度Agent
3. 修复有缺陷的维度Agent

你觉得这个方案如何？
```

#### 适用场景

- 用户提出方案时
- 用户做出假设时
- 用户要求执行某个操作时
- 任何可能影响项目架构的决策时

---

### 11.3 维特根斯坦思维方式：追问本质而非列举现象

**核心原则**：当面对"如何避免X"或"如何定义X"的问题时，不要列举具体实例，而要定义本质并给出判断标准。

#### 维特根斯坦的核心洞察

> "一个词的意义就是它在语言中的用法。"
> "当我们不清楚某个东西具体的表意时，我们更无法去教会别人它表达什么意思。"

**应用到本项目**：
- 不要问"有哪些AI味短语"，而要问"什么是AI味"
- 不要列举禁止清单，而要给出判断原则
- 不要从表面现象出发，而要从本质定义出发

#### 三步法则

当遇到"如何避免X"的问题时：

1. **追问本质**：X的本质特征是什么？
   - 例：AI味的本质 = 语言脱离"生活形式"

2. **转化为判断标准**：如何判断某个表达是否属于X？
   - 例：这句话能在真实对话中说出来吗？

3. **让系统自主判断**：给出原则而非清单
   - 例：用"生活形式自洽性测试"代替"禁止'手一抖'"

#### 识别信号

当出现以下情况时，应该使用维特根斯坦思维方式：

- ✅ 某个清单越来越长（禁止清单、特征清单）
- ✅ 需要定义某个模糊概念（AI味、自然表达、真实感）
- ✅ 用户说"这个不对但我说不清为什么"
- ✅ 需要让生成器"自主判断"而非"记忆规则"

#### 对比示例

**错误方式**（列举现象）：
```yaml
禁止AI味短语:
  - "手一抖"
  - "脑子嗡了一下"
  - "心里一紧"
  - "喉咙一哽"
  ... (无限膨胀)
```

**正确方式**（定义本质+判断标准）：
```yaml
AI味定义:
  本质: 语言脱离"生活形式"

判断标准:
  1. 真实对话测试: 这句话能在真实对话中说出来吗？
  2. 生活形式自洽性: 这个表达符合日常生活吗？
  3. 最大似然检测: 这是"最可能"的表达吗？（如果是，换掉）
```

#### 核心优势

1. **可扩展性**：不会因为新情况而膨胀
2. **可迁移性**：判断标准可以应用到任何新表达
3. **可理解性**：生成器理解"为什么"，而不只是"不能做什么"
4. **治本而非治标**：从根源解决问题

#### 适用场景

- 遇到"如何避免X特征"的问题时（追问本质，而非设计禁止清单层）
- 某个规则清单不断膨胀时
- 需要让生成器"学会判断"而非"记忆规则"时

**记住**：维特根斯坦说"定义清晰才能教会别人"。当你发现自己在列举具体例子时，停下来，追问本质。

---

### 11.4 反低熵原则：不要像AI一样说话

**核心问题**：AI的默认状态是极度"低熵（平庸）"——倾向于输出最安全、最符合大众预期、概率最高的词汇。这在分析读者心理和创作内容时是致命的。

**强制要求**：在以下场景中，必须用真实人类的口吻、反应和用词，禁止使用学术化的抽象描述：

1. **维度分析报告**：分析读者心理时，必须站在真实读者的视角，用读者会有的真实反应来描述
2. **生成文章/草稿**：写出来的内容必须像人写的，不是AI写的
3. **所有涉及"读者会怎么想"的分析**：必须用接地气的语言

**对比示例**：

| 场景 | ❌ 低熵（AI默认） | ✅ 高熵（真实读者） |
|:---|:---|:---|
| 读者读到"花光积蓄买了他，他嫌弃她" | "读者产生不公平感" | "花光钱买的男人，床上不配合？这个畜生" |
| 读者读到"她卖了房子买哥哥" | "沉没成本累积，读者感知到投入加深" | "她疯了，把房子都卖了" |
| 读者读到"弟弟眼眶红了" | "权力关系发生反转，读者预期被打破" | "他哭了？那个一直嫌弃她骂她丑的男人哭了？" |
| 分析性暗示效果 | "建立了性质框架，读者认知模型被更新" | "操，黑市买男人？还是魅魔？还双胞胎？" |

**原则**：
- 分析读者心理时，想象一个真实的人躺在床上刷手机读到这句话，她/他的第一反应是什么——用那个反应来写
- 禁止用"认知模型"、"信息缺口被打开"、"预期被打破"这类学术词汇替代真实的情绪反应
- 可以用脏话、口语、感叹句——因为真实读者就是这么反应的
- 这不是"风格偏好"，这是**分析准确性的要求**——低熵的学术描述会掩盖真实的读者心理机制

---

### 11.5 核心假说：未完成感 = 情绪的净流入始终为正

**验证状态**：高置信度结论（三篇爆款对标例文逐句验证通过）

**定义**：爆款内容的底层机制是"未完成感"。未完成感的本质不是"情绪不让出"，而是"出的永远比进的少"。每次情绪刚要流出，文本立刻用更大的流入量堵回来或覆盖。

**机制描述**：
- 每一句话都在往读者心里灌情绪（愤怒/心疼/好奇/性兴奋/优越感/爽感）
- 偶尔有情绪要流出（比如"原来她出轨过"动摇了同情），但立刻被更大的流入覆盖（"我知道"暗示真相另有隐情）
- 净流入始终 > 0，读者的情绪水位只升不降（或降了立刻回升更高）
- **必要约束**：流入中必须持续夹带"会好的"方向信号（希望/期待/小满足），使读者相信情绪投资会有回报。纯负面灌入无方向信号 = 读者在某个阈值放弃

**验证证据**（三篇对标例文）：
1. 《如何饲养一只听话魅魔》导语：性功能框架+商品化+不配合，每句灌入，零流出
2. 《22》导语：赌约愤怒→她知道（震惊+佩服）→药膏（性暗示）→信息差（优越感），每句灌入，零流出
3. 《我们的迷藏》导语+前4章：阶级落差→床单羞辱→性暗示→出轨真相动摇同情→"我知道"立刻堵回，净流入始终为正

**应用要求**：
- 维度分析师的layer3每个机制，必须能回答"这个机制如何制造情绪净流入"
- 主提示词的每条规则，必须能回答"这条规则保证了哪个位置的情绪净流入为正"
- 草稿检查时，逐句验证：这句话灌入了什么情绪？有没有让之前的情绪白白流出？
- 如果某句话既没灌入新情绪，也没维持旧情绪，这句话就是废话，删掉
