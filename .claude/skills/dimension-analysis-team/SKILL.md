---
name: dimension-analysis-team
description: Use when user says "执行维度分析" - orchestrates the full dimension analysis pipeline from Wittgenstein analysis to parallel dimension analysis and summary generation
---

# 维度分析团队编排

## 概述

一键完成对标作品的完整维度分析流程：读取配置 → 维特根斯坦分析+维度选择 → 并行维度分析 → 汇总报告。

**触发词**：`执行维度分析`（对应 CLAUDE.md Skill 2）

## 执行流程

当用户说"执行维度分析"时，严格按以下步骤执行：

### Step 1: 获取参数

1. 询问用户：
   - 要分析哪个对标作品（work_id）
   - 选择分析模式：`[1] 标准模式`（Tier 1 + Tier 2 + Tier 2.5，约13维度） / `[2] 深度模式`（全部19维度）
2. 可选参数（不主动询问，用户提到时接受）：
   - `extra_dimensions`：额外指定维度
   - `exclude_dimensions`：排除维度

### Step 2: 读取项目配置

```bash
cat workspace/project_config.json
```

- 确认 work_id 对应的作品信息存在
- 获取对标作品文件路径（`workspace/reference_works/` 下）
- 确认对标作品文件存在

### Step 3: 准备工作目录

```bash
mkdir -p workspace/dimension_analysis/{work_id}
```

### Step 4: 维特根斯坦分析 + 维度选择（串行，单次调用）

调用合并后的维特根斯坦维度选择器，一步完成语言游戏识别和维度选择：

```
Task(
  subagent_type="wittgenstein-dimension-selector",
  description="分析{work_id}语言游戏并选择维度",
  prompt="分析对标作品 {work_id}，读取 workspace/reference_works/ 下对应文件，
         以{analysis_mode}模式执行语言游戏识别+维度选择，
         保存合并报告到 workspace/dimension_analysis/{work_id}/wittgenstein_dimension_selection_v{n}_{date}.md"
)
```

等待完成后，读取生成的合并报告，提取 `selected_dimensions` 和 `execution_plan`。

### Step 5: 分批维度分析（避免API并发限制）

**重要**：为避免触发API并发限制（429错误），采用分批执行策略，每批最多3个并发agent。

根据维度选择结果，按以下批次顺序执行：

**批次1：Tier 1核心维度（3个）**

同时发起3个Task（后台运行）：

```
Task(subagent_type="Neural Dimension Analyzer", description="神经维度分析{work_id}",
     prompt="分析 {work_id}，读取 workspace/reference_works/ 下对应文件，保存到 workspace/dimension_analysis/{work_id}/",
     run_in_background=true)
Task(subagent_type="Narrative Dimension Analyzer", description="叙事维度分析{work_id}",
     prompt="...", run_in_background=true)
Task(subagent_type="Style Dimension Analyzer", description="风格维度分析{work_id}",
     prompt="...", run_in_background=true)
```

**等待批次1全部完成后，继续批次2**

**批次2：Tier 1剩余维度（2个）**

同时发起2个Task（后台运行）：

```
Task(subagent_type="Rhythm Dimension Analyzer", description="节奏维度分析{work_id}",
     prompt="...", run_in_background=true)
Task(subagent_type="Emotion Dimension Analyzer", description="情感维度分析{work_id}",
     prompt="...", run_in_background=true)
```

**等待批次2全部完成后，继续批次3**

**批次3：Tier 2游戏特定维度（每批最多3个）**

从维度选择结果的 `tier2_game_specific` 中提取选中的维度，按3个一批分批调用。

维度ID到subagent_type的映射：

| 维度ID | subagent_type |
|:---|:---|
| power_dimension | power-dimension |
| recognition_dimension | recognition-dimension |
| identity_dimension | identity-dimension |
| justice_dimension | justice-dimension |
| drama_dimension | drama-dimension |
| desire_dimension | desire-dimension |
| archetype_dimension | archetype-dimension |
| ritual_dimension | ritual-dimension |

示例（假设选中6个Tier 2维度）：

**批次3a（前3个）**：
```
Task(subagent_type="power-dimension", ..., run_in_background=true)
Task(subagent_type="recognition-dimension", ..., run_in_background=true)
Task(subagent_type="identity-dimension", ..., run_in_background=true)
```

等待批次3a完成后，继续批次3b

**批次3b（后3个）**：
```
Task(subagent_type="justice-dimension", ..., run_in_background=true)
Task(subagent_type="drama-dimension", ..., run_in_background=true)
Task(subagent_type="desire-dimension", ..., run_in_background=true)
```

**批次4：Tier 2.5本能维度**（跨游戏通用，标准模式也调用）：

```
Task(subagent_type="instinct-dimension", description="本能维度分析{work_id}", prompt="...", run_in_background=true)
```

**批次5：Tier 3情境维度（仅深度模式，每批最多3个）**

| 维度ID | subagent_type |
|:---|:---|
| space_dimension | space-dimension |
| time_dimension | time-dimension |
| body_dimension | body-dimension |
| game_dimension | game-dimension |
| myth_dimension | myth-dimension |

按3个一批分批调用（与批次3相同策略）。

> **分批策略说明**：
> - 每批最多3个并发agent，避免触发API 429错误
> - 必须等待前一批全部完成后再启动下一批
> - 如遇429错误，等待30秒后重试
> - 总耗时：约15-20分钟（取决于维度数量）

> **Fallback**：如果某个 agent 不可用（报 "Agent type not found"），使用 `general-purpose` 替代，prompt 中指定读取 `subagents/dimension_analysis_layer/{dimension_name}_analyzer/` 下最新版本的提示词文件。
> **Fallback**：如果某个 agent 不可用（报 "Agent type not found"），使用 `general-purpose` 替代，prompt 中指定读取 `subagents/dimension_analysis_layer/{dimension_name}_analyzer/` 下最新版本的提示词文件。

### Step 6: 等待并收集结果

等待所有维度分析Task完成。记录每个维度的完成状态：
- 成功：记录报告文件名和Agent版本
- 失败：记录失败原因，继续其他维度

**失败阈值**：如果超过50%的维度Agent失败，终止流程，建议用户检查对标作品文件。

### Step 7: 生成汇总报告

所有维度分析完成后，扫描 `workspace/dimension_analysis/{work_id}/` 下生成的报告文件，生成团队执行摘要：

保存到：`workspace/dimension_analysis/{work_id}/team_summary_v{n}_{date}.md`

```markdown
# 维度分析团队执行摘要

## 基本信息
- 作品ID: {work_id}
- 分析模式: {analysis_mode}
- 执行时间: {date}

## 语言游戏识别结果
- 主要类型: {primary_type}
- 次要类型: {secondary_type}

## 已完成维度分析
| 维度 | Agent版本 | 状态 | 报告文件 |
|:---|:---|:---|:---|
| 神经维度 | v{n} | 完成 | neural_dimension_v{n}_{date}.md |
| ... | ... | ... | ... |

## 维度总数
- Tier 1: {n}个
- Tier 2: {n}个
- Tier 2.5: {n}个
- Tier 3: {n}个
- 总计: {n}个

## 下一步
请执行「整合主提示词」，work_id: {work_id}
```

### Step 8: 报告完成

向用户展示摘要（语言游戏类型 + 完成的维度数量 + 失败的维度），提示执行「整合主提示词」。

## 关键原则

1. **串行在前，并行在后**：Step 4 必须串行完成（维度分析依赖其输出），Step 5 内部尽量并行
2. **失败隔离**：单个维度Agent失败不影响其他维度，记录失败原因，继续执行
3. **不读取对标作品**：skill 编排层不读取对标作品原文，由各子Agent自行读取
4. **版本追溯**：摘要中记录每个子Agent的版本号
5. **主会话轻量化**：主会话只做编排和状态汇报，重活全部交给子Agent

## 错误处理

- 维特根斯坦维度选择器失败：终止流程，报告错误
- 某个维度Agent失败：标记为"失败"，继续其他维度，在摘要中注明
- 超过50%维度Agent失败：终止流程，建议用户检查对标作品文件

## 与 CLAUDE.md Skill 2 的关系

本 skill 文件是 CLAUDE.md 中 Skill 2（执行维度分析）的详细实现。使用合并后的 `wittgenstein-dimension-selector` 一次完成语言游戏识别+维度选择（原来分两步：wittgenstein-analyzer → dimension-selector），然后由 skill 在主会话中编排各维度分析子Agent。
