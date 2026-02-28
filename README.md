# 网文创作迭代工程 Agent 团队系统

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-v1.0-purple.svg)
![Dimensions](https://img.shields.io/badge/哲学维度-19个-orange.svg)
![Agents](https://img.shields.io/badge/Agents-30+-green.svg)

一个基于 Claude Code 的模块化、可迭代、可追溯的网文创作AI辅助系统

[快速开始](#-快速开始) • [架构说明](#-系统架构) • [外部依赖](#-外部依赖说明)

</div>

---

## 项目简介

网文创作迭代工程是一个**人机协作的智能创作系统**，通过 **19维度哲学分析框架** 深度解析爆款网文，提取可执行的创作规则。

### 核心特点

- **19维度哲学分析**：基于维特根斯坦、福柯、德勒兹、格雷马斯等哲学家理论
- **智能维度选择**：通过维特根斯坦分析师识别作品的"语言游戏"类型，动态选择分析维度
- **逆向工程提示词**：将分析结果转化为可执行的创作指令
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本

---

## 系统架构

### Agent 团队（30+ Agents）

```
┌─────────────────────────────────────────────────────────────────┐
│                        元分析层 (2)                              │
│  维特根斯坦分析师 → 维度选择器                                    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      维度分析层 (19)                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Tier 1 通用维度 (5) - 总是调用                           │   │
│  │ 神经 | 叙事 | 风格 | 节奏 | 情感                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Tier 2 游戏特定维度 (8) - 按语言游戏类型选择              │   │
│  │ 权力 | 承认 | 身份 | 正义 | 戏剧 | 欲望 | 原型 | 仪式     │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Tier 2.5 本能维度 (1) - 跨游戏通用                       │   │
│  │ 本能（进化心理学+维特根斯坦）                             │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Tier 3 情境维度 (5) - 深度模式或手动指定                  │   │
│  │ 空间 | 时间 | 身体 | 游戏 | 神话                         │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                        生成层 (3)                                │
│  元整合器 → 章节生成师 → 完整小说生成师                          │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                        迭代层 (3)                                │
│  对比分析师 → 定责分析师 → 迭代优化师                            │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                        诊断层 (2)                                │
│  数据分诊师 → 专科诊断师（平台数据驱动）                         │
└─────────────────────────────────────────────────────────────────┘
```

### 哲学理论基础

| 维度 | 哲学家/理论 | 分析内容 |
|:---|:---|:---|
| 神经维度 | 神经美学 | 多巴胺奖励机制、成瘾性设计 |
| 叙事维度 | 格雷马斯+普罗普 | 行动元模型、功能序列 |
| 风格维度 | 维特根斯坦 | 语言游戏、家族相似性 |
| 节奏维度 | 柏格森绵延理论 | 时间体验、节奏控制 |
| 情感维度 | 所罗门/努斯鲍姆 | 情感认知、情绪调动 |
| 权力维度 | 福柯 | 知识-权力关系、规训机制 |
| 承认维度 | 霍耐特 | 蔑视与承认斗争 |
| 身份维度 | 拉康 | 镜像认同、欲望机制 |
| 正义维度 | 罗尔斯 | 正义缺失与恢复 |
| 戏剧维度 | 戈夫曼 | 前后台、面子机制 |
| 欲望维度 | 德勒兹 | 欲望流动、解域化 |
| 原型维度 | 荣格 | 集体无意识、原型共鸣 |
| 仪式维度 | 特纳 | 阈限状态、社会剧 |
| 本能维度 | 进化心理学 | 深层本能激活 |
| 空间维度 | 列斐伏尔 | 空间生产、权力空间化 |
| 时间维度 | 柏格森/海德格尔 | 时间性、绵延体验 |
| 身体维度 | 梅洛-庞蒂 | 具身化体验 |
| 游戏维度 | 赫伊津哈/卡约瓦 | 游戏化体验、魔圈效应 |
| 神话维度 | 埃利亚德/坎贝尔 | 神圣体验、英雄之旅 |

---

## 文件结构

```
novelsystem/
├── CLAUDE.md                          # 项目完整说明书（必读）
├── README.md                          # 本文件
├── .claude/
│   ├── agents/                        # 30个Agent运行时配置
│   │   ├── wittgenstein-analyzer.md   # 元分析层
│   │   ├── dimension-selector.md
│   │   ├── neural-dimension.md        # Tier 1 (5个)
│   │   ├── narrative-dimension.md
│   │   ├── style-dimension.md
│   │   ├── rhythm-dimension.md
│   │   ├── emotion-dimension.md
│   │   ├── power-dimension.md         # Tier 2 (8个)
│   │   ├── recognition-dimension.md
│   │   ├── identity-dimension.md
│   │   ├── justice-dimension.md
│   │   ├── drama-dimension.md
│   │   ├── desire-dimension.md
│   │   ├── archetype-dimension.md
│   │   ├── ritual-dimension.md
│   │   ├── instinct-dimension.md      # Tier 2.5 (1个)
│   │   ├── space-dimension.md         # Tier 3 (5个)
│   │   ├── time-dimension.md
│   │   ├── body-dimension.md
│   │   ├── game-dimension.md
│   │   ├── myth-dimension.md
│   │   ├── meta-integrator.md         # 生成层 (3个)
│   │   ├── chapter-generator.md
│   │   ├── novel-generator.md
│   │   ├── comparison-agent.md        # 迭代层 (3个)
│   │   ├── attribution-agent.md
│   │   ├── iteration-agent.md
│   │   ├── platform-triage.md         # 诊断层 (2个)
│   │   ├── content-diagnostician.md
│   │   ├── dimension-analysis-team.md # 团队编排
│   │   └── inspiration-analyzer.md    # 灵感层
│   └── skills/
│       └── session-summary/           # 对话保存技能
│
├── subagents/                         # Agent版本库（版本追溯）
│   ├── meta_analysis_layer/           # 元分析层版本
│   ├── dimension_analysis_layer/      # 19个维度分析师版本
│   │   ├── neural_dimension_analyzer/ # v1-v6
│   │   ├── narrative_dimension_analyzer/ # v1-v3
│   │   ├── style_dimension_analyzer/  # v1-v5
│   │   ├── rhythm_dimension_analyzer/ # v1-v4
│   │   ├── power_dimension_analyzer/  # v1-v3
│   │   ├── instinct_dimension_analyzer/ # v1
│   │   └── ...
│   ├── generation_layer/              # 生成层版本
│   │   ├── meta_integrator/           # v1-v11.2
│   │   ├── chapter_generator/         # v1-v9.1
│   │   └── novel_generator/           # v1-v2
│   ├── iteration_layer/               # 迭代层版本
│   │   ├── comparison_agent/          # v1-v4
│   │   ├── attribution_agent/         # v1-v2.3
│   │   └── iteration_agent/           # v1-v2.1
│   ├── diagnosis_layer/               # 诊断层版本
│   └── inspiration_layer/             # 灵感层版本
│
├── workspace/                         # 工作区（包含实际创作数据）
│   ├── reference_works/               # 对标作品
│   ├── dimension_analysis/            # 维度分析报告
│   ├── master_prompt/                 # 主生成提示词
│   ├── drafts/                        # 草稿
│   ├── novel/                         # 完整小说
│   ├── feedback/                      # 反馈报告
│   ├── conversations/                 # 对话记录
│   ├── inspiration/                   # 灵感素材库
│   └── golden_rules.md                # 黄金创作规则
│
└── docs/
    └── plans/                         # 设计文档
```

---

## 快速开始

### 环境要求

- [Claude Code CLI](https://github.com/anthropics/claude-code)
- Git

### 30 秒上手流程

```bash
# 1. 克隆仓库
git clone https://github.com/Theshyx11/novelsystem.git
cd novelsystem

# 2. 启动 Claude Code
claude

# 3. 初始化项目
> 初始化项目

# 4. 执行维度分析
> 执行维度分析

# 5. 整合主提示词
> 整合主提示词

# 6. 生成初稿
> 生成初稿

# 7. 迭代优化
> 开始迭代
```

详细使用说明请阅读 [CLAUDE.md](CLAUDE.md)。

---

## 人机协作方式（必须读）

### 角色分工

- 你（人类）负责：目标设定、风格判断、结果验收、迭代决策
- Agent 系统负责：分析、生成、对比、定责、版本化落盘

### 协作原则

- 所有产出按 `work_id` 隔离，避免串档
- 大任务由 Subagent 执行，主会话只做编排和确认
- 每次迭代必须先定责，再执行优化
- 版本文件与历史产出不删除，保证可追溯

---

## 系统如何工作（端到端）

### 一张图看懂流程

```mermaid
flowchart TD
    A[初始化项目] --> B[执行维度分析]
    B --> C[整合主提示词<br/>先生成计划文件]
    C --> D{选择执行方式}
    D -->|当前会话| E[并行生成 Part1/2/3]
    D -->|新会话| F[执行计划文件]
    E --> G[拼接主提示词]
    F --> G
    G --> H[生成初稿]
    H --> I[对比分析 + 人类反馈]
    I --> J[开始迭代]
    J --> B
    H --> K[保存对话/归档配置]
```

### 阶段 1：准备

1. `初始化项目`
2. 录入/复制对标作品到 `workspace/reference_works/`
3. 创建或更新 `workspace/project_config.json`

### 阶段 2：分析

1. `执行维度分析`
2. 产出 5-19 份维度报告到 `workspace/dimension_analysis/{work_id}/`

### 阶段 3：整合

1. `整合主提示词`
2. 先生成计划文件：`docs/plans/{date}-{work_id}-master-prompt-v{n}.md`
3. 用户选择执行方式（当前会话 / 新会话）
4. 分 Part 生成并拼接主提示词到 `workspace/master_prompt/{work_id}/`

### 阶段 4：生成

1. `生成初稿` → `workspace/drafts/{work_id}/`
2. （可选）`生成完整短篇` → `workspace/novel/{work_id}/`

### 阶段 5：反馈与迭代

1. `执行对比分析` + 人类反馈
2. `开始迭代`（先定责，后优化）
3. 回到“分析/整合/生成”形成闭环

### 阶段 6：沉淀

1. `保存对话`（或 `/session-summary`）
2. `归档配置`
3. 更新 `workspace/golden_rules.md`

---

## Skills 使用手册（1-13）

> 触发方式：在 Claude Code 会话中直接输入“触发词”。

| Skill | 触发词 | 你需要提供 | 主要输出 | 下一步 |
|:---|:---|:---|:---|:---|
| Skill 1 初始化项目 | `初始化项目` | work_id、作品名、类型、对标文件路径 | `project_config.json` + 对标作品入库 | 执行维度分析 |
| Skill 2 执行维度分析 | `执行维度分析` | work_id、模式（标准/深度） | `workspace/dimension_analysis/{work_id}/` 报告 | 整合主提示词 |
| Skill 3 整合主提示词 | `整合主提示词` | 通常无需额外输入（可自动推断 work_id） | 计划文件 + 主提示词 `master_prompt` | 生成初稿 |
| Skill 4 生成初稿 | `生成初稿` | work_id | 导语+前三章草稿 | 对比分析/继续生成 |
| Skill 5 执行对比分析 | `执行对比分析` | work_id | AI 对比反馈追加到 feedback | 开始迭代 |
| Skill 6 开始迭代 | `开始迭代` | work_id + 用户确认 | 定责报告 + Agent 优化版本 | 重新分析/生成 |
| Skill 7 归档配置 | `归档配置` | work_id、归档类型 | archive 归档及说明 | 项目复用 |
| Skill 8 查看状态 | `当前状态` | 无或 work_id | 项目状态汇总 | 继续任意流程 |
| Skill 9 生成完整短篇 | `生成完整短篇` | work_id | 16000 字完整短篇 | 上线/诊断 |
| Skill 10 调用原则 | （规范性 Skill） | 无 | 约束主会话与 Subagent 边界 | 全流程遵循 |
| Skill 11 保存对话摘要 | `保存对话` / `/session-summary` | 主题确认 | 对话摘要 + INDEX 更新 | 结束会话 |
| Skill 12 收录灵感 | `收录灵感` | 素材原文、来源、题材、主观感受 | 灵感条目 + 技法提炼 | 更新创作规则 |
| Skill 13 平台数据迭代 | `平台数据迭代` | 漏斗数据、核心指标、work_id | 分诊报告 + 诊断报告 + 迭代建议 | 执行迭代 |

### Skill 3（整合主提示词）重点说明

这是新版核心能力，流程为：

1. 扫描维度报告并统计真实规模
2. 生成可执行计划文件到 `docs/plans/`
3. 你选择执行方式：
   - 当前会话 subagent 并行执行（快，但进度可见性差）
   - 新会话执行计划（推荐大体量任务，可见进度、可断点续跑）
4. 分 Part 产出后拼接最终 `master_prompt`

当维度报告总行数 `>6000` 时，推荐新会话执行计划命令：

```text
执行计划 docs/plans/{YYYY-MM-DD}-{work_id}-master-prompt-v{n}.md
```

---

## 新用户推荐路径

1. 先跑一次最小闭环：`初始化项目` → `执行维度分析` → `整合主提示词` → `生成初稿`
2. 用 `执行对比分析` + 人类反馈完成第一轮评审
3. 再用 `开始迭代` 做最小改动优化
4. 结束前执行 `保存对话`，保证跨会话连续性

---

## 外部依赖说明

本项目使用了一些**外部 Skills**（来自 Claude Code 插件系统），这些不在本仓库中，需要单独安装：

### 必需的外部 Skills

| Skill | 来源 | 用途 | 安装方式 |
|:---|:---|:---|:---|
| `superpowers:brainstorming` | superpowers 插件 | 创作前的头脑风暴 | 安装 superpowers 插件 |
| `superpowers:systematic-debugging` | superpowers 插件 | 系统性调试 | 安装 superpowers 插件 |
| `superpowers:verification-before-completion` | superpowers 插件 | 完成前验证 | 安装 superpowers 插件 |
| `episodic-memory:search-conversations` | episodic-memory 插件 | 跨会话记忆搜索 | 安装 episodic-memory 插件 |
| `episodic-memory:remembering-conversations` | episodic-memory 插件 | 对话记忆恢复 | 安装 episodic-memory 插件 |

### 可选的外部 Skills

| Skill | 来源 | 用途 |
|:---|:---|:---|
| `superpowers:writing-plans` | superpowers 插件 | 编写实施计划 |
| `superpowers:executing-plans` | superpowers 插件 | 执行实施计划 |
| `superpowers:requesting-code-review` | superpowers 插件 | 请求代码审查 |
| `superpowers-chrome:browsing` | superpowers-chrome 插件 | 浏览器控制 |

### 安装外部插件

```bash
# 安装 superpowers 插件（推荐）
claude plugins install superpowers

# 安装 episodic-memory 插件（推荐，用于跨会话记忆）
claude plugins install episodic-memory

# 安装 superpowers-chrome 插件（可选，用于浏览器操作）
claude plugins install superpowers-chrome
```

### 本项目自带的 Skills

| Skill | 路径 | 用途 |
|:---|:---|:---|
| `session-summary` | `.claude/skills/session-summary/` | 保存对话摘要到 workspace/conversations/ |
| `integrating-master-prompt` | `.claude/skills/integrating-master-prompt/` | 先生成计划文件，再执行主提示词分批整合 |

> 说明：除上述目录化 Skill 外，Skill 1-13 的完整执行规范在 `CLAUDE.md` §5 中定义。

---

## 已知限制

### Agent 数量上限

Claude Code 的 `.claude/agents/` 目录受系统提示词容量限制，当前上限约 24 个自定义 agent。本项目有 30 个 agent，部分会被挤掉。

**解决方案**：使用 Fallback 机制，被挤掉的 agent 用 `general-purpose` 替代，prompt 中指定读取 `subagents/` 下的提示词文件。详见 CLAUDE.md §8。

### 主提示词生成卡死

meta-integrator 生成的主提示词约 1200 行，一次性生成会卡死。

**解决方案**：采用分 3 次调用的方式（Part 1/2/3），详见 CLAUDE.md §5 Skill 3。

---

## 版本历史

- **v2.0** (2026-02-28): 升级到 19 维度哲学分析框架
  - 新增维特根斯坦分析师 + 维度选择器
  - 新增本能维度（Tier 2.5）
  - 新增诊断层（平台数据驱动）
  - meta-integrator 升级到 v11.2（分段输出 + 三层蓝图结构）
  - chapter-generator 升级到 v9.1（三层消费规则）

- **v1.0** (2026-01-14): 初始版本
  - 6 维 DNA 分析框架
  - 12 个 Agent

---

## 许可证

[MIT License](LICENSE)

---

<div align="center">

Made with Claude Code by [Theshyx11](https://github.com/Theshyx11)

</div>
