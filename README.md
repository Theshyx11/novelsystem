# 网文创作迭代工程 Agent 团队系统

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-v1.0-purple.svg)
![Dimensions](https://img.shields.io/badge/哲学维度-11个-orange.svg)
![Agents](https://img.shields.io/badge/Agents-16个-green.svg)

一个基于 Claude Code 的模块化、可迭代、可追溯的网文创作AI辅助系统

[快速开始](#快速开始) · [系统如何工作](#���统如何工作) · [Skills 使用手册](#skills-使用手册) · [架构说明](#系统架构)

</div>

---

## 项目简介

网文创作迭代工程是一个**人机协作的智能创作系统**，通过 **19维度哲学分析框架** 深度解析爆款网文，提取可执行的创作规则。

### 核心特点

- **19维度哲学分析**：基于维特根斯坦、福柯、德勒兹、格雷马斯等哲学家理论
- **智能维��选择**：通过维特根斯坦分析师识别作品的"语言游戏"类型，动态选择分析维度
- **逆向工程提示词**：将分析结果转化为可执行的创作指令
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本

---

## 快速开始

### 环境要求

- [Claude Code CLI](https://github.com/anthropics/claude-code)（必须）
- Git

### 推荐安装的插件

```bash
# superpowers 插件（推荐，提供头脑风暴、计划执行等能力）
claude plugins install superpowers

# episodic-memory 插件（推荐，跨会话记忆搜索）
claude plugins install episodic-memory
```

<!-- PLACEHOLDER_SECTION_1 -->

### 第一次使用：从零到生成初稿

```bash
# 1. 克隆仓库
git clone https://github.com/Theshyx11/novelsystem.git
cd novelsystem

# 2. 启动 Claude Code
claude

# 3. 初始化项目（系统会问你作品信息）
> 初始化项目

# 4. 执行维度分析（系统自动调度 5-19 个分析 Agent）
> 执行维度分析

# 5. 整合主提示词（系统生成计划文件，你选择执行方式）
> 整合主提示词

# 6. 生成初稿
> 生成初稿

# 7. 阅读初稿，写反馈，然后迭代
> 开始迭代
```

每一步的详细说明见下方 [Skills 使用手册](#skills-使用手册)。

---

## 人机协作方式

### 角色分工

| 你（人类）负责 | Agent 系统负责 |
|:---|:---|
| 选择对标作品 | 19维度哲学分析 |
| 选择分析模式（标准/深度） | 自动调度分析 Agent |
| 阅读初稿、写反馈 | 对比分析、定责、迭代优化 |
| 确认迭代方向 | 版本管理、文件落盘 |
| ��终验收 | 归档、对话记录 |

### 协作原则

- 所有产出按 `work_id` 隔离，支持同时分析多部作品
- 大任务由 Subagent 后台执行，主会话只做编排和确认
- 每次迭代必须先定责（找到问题出在哪个 Agent），再执行优化
- 版本文件永不删除，保证完整追溯链

---

## 系统如何工作

### 端到端流程

```
对标作品
  ↓
初始化项目 ─── 录入作品信息，创建 work_id
  ↓
执行维度分析 ─── 维特根斯坦分析师识别"语言游戏"类型
  │                → 维度选择器决定调用哪些维度
  │                → 5-19 个维度 Agent 并行分析
  ↓
整合主提示词 ─── 生成执行计划 → 你选择执行方式
  │                → 分 3 个 Part 生成 → 拼接为完整主提示词
  ↓
生成初稿 ─── 章节生成师根据主提示词生成导语+前三章
  ↓
你阅读初稿，写反馈
  ↓
开始迭代 ─── 对比分析师找差距 → 定责分析师定位问题 Agent
  │            → 迭代优化师升级 Agent 提示词
  ↓
回到"维度分析"或"整合"或"生成"（取决于问题层级）
  ↓
满意后 → 生成完整短篇（16000字）→ 归档配置
```

### 迭代层级

问题出在不同层级，迭代范围不同：

| 层级 | 问题特征 | 操作 |
|:---|:---|:---|
| 维度分析层 | 分析框架有缺陷 | 迭代维度 Agent → 重新分析 → 重新整合 → 重新生成 |
| 整合层 | 维度整合方式有问题 | 迭代元整合器 → 重新整合 → 重新生成 |
| 生成层 | 生成规则有问题 | 迭代章节生成师 → 重新生成 |
| 内容层 | 具体内容问题 | 用当前配置重新生成 |

### 平台数据驱动的迭代（上线后）

作品发布到平台后，可以用真实数据驱动迭代：

```
平台漏斗数据（展示→点击→15秒→30秒→60秒→触底）
  ↓
数据分诊师 ─── 定位读者流失区间
  ↓
专科诊断师 ─── 对比问题区间与对标作品，找出病因
  ↓
定责 → 迭代 → 重新生成
```

触发方式：`平台数据迭代`

---

## 版本迭代记录

### v0.4.0 (2026-03-22) - 19维度合并为11维度 + 整合层修复

**核心变更**：

**维度合并（三批）**：
- Batch 1: attention_flow + neural → **reader_psychology**（7机制）
- Batch 2: archetype + myth + ritual → **archetypal_resonance**（5机制）
- Batch 3: desire + instinct → **desire_instinct**（5机制）
- Batch 4: power + recognition + justice → **social_dynamics**（6机制）
- Batch 5: drama + identity → **performance_identity**（5机制）
- 结果：19维度 → 11维度（Tier1×5 + Tier2×4 + Tier3×3），agents 从21个降至16个

**整合层修复**：
- 修复 master-prompt-integrator-v2 维度名称映射过时（旧名→合并后新名）
- 在第二步新增"性功能框架提取要求"，防止开篇种族本能框架被降维翻译为外貌描写
- 修复主提示词规则 O-4：从"具体感官信号"精确化为"种族/生物设定性功能框架"

**生成层修复**：
- chapter-generator v17 格式修复：章节标识从 `# 第一章` + `**01**` 双重格式，统一为只用 `**01**` `**02**` `**03**`

**siyang 项目**：
- 维度分析 v2（9维度，含3批合并后新维度）
- 主提示词 v25（基于修复后的整合器重新整合）
- draft v25（导语已正确建立魅魔种族性功能框架）

**架构文档更新**：
- CLAUDE.md 更新维度架构（§4.2）、文件结构（§2）、层级结构缓存（已移除 layer1）
- subagents/meta_analysis_layer 清理废弃的 dimension_selector、wittgenstein_analyzer 目录

---

### v0.3.0 (2026-03-01) - Agent槽位优化与Skill 3动态扫描

**核心变更**：
- **Agent槽位优化**：从31个agent降至21个，解决系统提示词容量限制
  - 合并：wittgenstein-analyzer + dimension-selector → wittgenstein-dimension-selector
  - Skill化：dimension-analysis-team、inspiration-analyzer、platform-triage、content-diagnostician
  - 归档：Tier 3情境维度5个agent（space/time/body/game/myth）移至agents_archive/，通过fallback调用
- **Skill 3动态扫描**：整合主提示词流程重构
  - 从硬编码12维度改为动态扫描所有维度报告
  - 新增维度→Part映射表（Part 1规则层/Part 2参数层/Part 3蓝图层）
  - 新增完备性校验（PASS/WARN/FAIL），防止漏掉维度
- **meta_integrator v13.1**：修复Part 3缺失44拍结构
  - 重写Part 3模板，明确要求生成6+10+10+10+4+4拍叙事功能序列
  - 预期行数从>150行提升到>300行
- **style_dimension v6**：修复职业代入感问题
  - 新增"目标读者生活形式映射"分析，解决职业/场景脱离读者真实生活的问题

**架构文档更新**：
- CLAUDE.md新增§4.7 Agent版本管理规则（4步同步更新流程）
- CLAUDE.md更新§8 Agent不可用时的Fallback机制
- AGENTS.md同步更新agent调用命令对照表

**工作产出**：
- micang v18主提示词（基于13维度分析）
- micang v20草稿（修复职业代入感问题）
- 5份对话记录（架构设计3份+迭代优化2份）
- 3份计划文档（Skill 3设计+执行计划）

**相关对话**：
- [Agent槽位优化](workspace/conversations/architecture/2026-03-01-Agent槽位优化.md)
- [Agent版本管理规则](workspace/conversations/architecture/2026-03-01-Agent版本管理规则.md)
- [Meta-Integrator v13.1部署](workspace/conversations/architecture/2026-03-01-Meta-Integrator-v13.1部署.md)
- [meta-integrator v13.1迭代](workspace/conversations/iteration/2026-03-01-meta-integrator-v13.1迭代.md)
- [职业代入感迭代](workspace/conversations/iteration/2026-03-01-职业代入感迭代.md)

---

### v0.2.0 (2026-02-XX) - 19维度哲学分析框架

**核心变更**：
- 建立完整的19维度哲学分析框架（Tier 1通用5维度 + Tier 2游戏特定8维度 + Tier 2.5本能1维度 + Tier 3情境5维度）
- 实现维特根斯坦分析师+维度选择器的智能路由机制
- 完成元整合器、章节生成师、完整小说生成师的初版
- 建立对比分析→定责分析→迭代优化的闭环机制

---

### v0.1.0 (2026-01-XX) - 项目初始化

**核心变更**：
- 建立基础文件夹结构和版本管理机制
- 实现基础的维度分析流程
- 完成CLAUDE.md项目说明书

<!-- PLACEHOLDER_SECTION_2 -->
