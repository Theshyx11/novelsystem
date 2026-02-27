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

### 使用流程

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
