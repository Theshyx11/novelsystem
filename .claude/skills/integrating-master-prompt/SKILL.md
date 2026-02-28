---
name: integrating-master-prompt
description: Use when user says "整合主提示词" - scans dimension reports, generates execution plan file, lets user choose execution method
---

# 整合主提示词

## Overview

扫描维度报告 → 生成执行计划文件 → 用户选择执行方式。

**核心原则**：先规划后执行，计划文件是真正可执行的，不是模板。

**触发词**：`整合主提示词`

## 执行流程

当用户说"整合主提示词"时，严格按以下步骤执行：

### Step 1: 自动获取 work_id 和版本号

**不要问用户**，从上下文自动获取：

1. **work_id**：从当前对话上下文获取（刚执行完维度分析的那个作品）
2. **版本号**：自动计算

```bash
# 查找最新版本号
ls workspace/master_prompt/{work_id}/*.md | grep -oP 'v\d+' | sort -V | tail -1
# 新版本 = 最新版本 + 1
```

如果上下文中没有 work_id（用户直接说"整合主提示词"而没有先执行维度分析），才询问。

### Step 2: 扫描维度报告

执行以下命令，获取真实数据：

```bash
# 列出所有维度报告
ls workspace/dimension_analysis/{work_id}/*.md

# 统计行数
wc -l workspace/dimension_analysis/{work_id}/*.md
```

记录：
- 有哪些维度报告文件（完整文件名）
- 每个文件的行数
- 总行数

### Step 3: 分配维度报告到 Part

根据扫描结果，将维度报告分配到3个Part：

| Part | 分配的维度报告 | 生成内容 |
|:---|:---|:---|
| Part 1 | style_dimension + instinct_dimension | 规则层（元数据+原则+禁止必须+场景约束） |
| Part 2 | rhythm_dimension + narrative_dimension + power_dimension | 参数层（整合参数+冲突解决+规则检查） |
| Part 3 | neural + emotion + recognition + justice + drama + desire + identity | 蓝图层（导语+章节+高潮+结尾蓝图） |

**如果有 batch_summary.md**：优先使用 summary 文件，减少读取量。

### Step 4: 生成执行计划文件

**必须执行**：使用 Write 工具创建计划文件。

文件路径：`docs/plans/{YYYY-MM-DD}-{work_id}-master-prompt-v{n}.md`

**计划文件内容**（用真实数据填充，不是占位符）：

```markdown
# {work_id} 主提示词 v{n} 整合计划

> **执行指令**：新会话中输入"执行计划 {此文件路径}"

**目标**：整合维度报告，生成主提示词 v{n}

**维度报告统计**：
- 总文件数：{实际数量}
- 总行数：{实际行数}
- 预估主提示词：{预估行数} 行

---

## Task 1: 生成 Part 1（规则层）

**读取文件**：
- {实际的 style_dimension 文件路径}
- {实际的 instinct_dimension 文件路径}

**参考整合器**：`subagents/generation_layer/meta_integrator/v11.2.md`

**输出文件**：`workspace/master_prompt/{work_id}/v{n}_part1.md`

**生成内容**：
1. 元数据（work_id: {work_id}, version: v{n}, date: {今天日期}）
2. 创作原则声明（深层规则 vs 表层模板）
3. 禁止行为清单（从 style_dimension 提取）
4. 必须行为清单（从 instinct_dimension 提取）
5. 场景载体约束

**验证命令**：
```bash
wc -l workspace/master_prompt/{work_id}/v{n}_part1.md
# 预期：>100 行
```

---

## Task 2: 生成 Part 2（参数层）

**读取文件**：
- {实际的 rhythm_dimension 文件路径}
- {实际的 narrative_dimension 文件路径}
- {实际的 power_dimension 文件路径}

**参考整合器**：`subagents/generation_layer/meta_integrator/v11.2.md`

**输出文件**：`workspace/master_prompt/{work_id}/v{n}_part2.md`

**生成内容**：
1. 整合参数摘要表格
2. 递进模式参数表
3. 悬念管理参数表
4. 冲突解决记录
5. 规则传达检查

**验证命令**：
```bash
wc -l workspace/master_prompt/{work_id}/v{n}_part2.md
# 预期：>80 行
```

---

## Task 3: 生成 Part 3（蓝图层）

**读取文件**：
- {实际的 neural_dimension 文件路径}
- {实际的 emotion_dimension 文件路径}
- {实际的其他维度文件路径...}
- 或使用：{batch3_summary.md 路径}（如果存在）

**参考整合器**：`subagents/generation_layer/meta_integrator/v11.2.md`

**输出文件**：`workspace/master_prompt/{work_id}/v{n}_part3.md`

**生成内容**：
1. 导语蓝图（6字段结构：叙事引擎/剧情模式/情感曲线/对标实现/创新约束/关联规则）
2. 章节蓝图（分章节情节骨架）
3. 高潮蓝图（核心冲突设计）
4. 结尾蓝图（收尾设计）

**验证命令**：
```bash
wc -l workspace/master_prompt/{work_id}/v{n}_part3.md
# 预期：>150 行
```

---

## Task 4: 拼接最终文件

**命令**：
```bash
cd workspace/master_prompt/{work_id}
cat v{n}_part1.md v{n}_part2.md v{n}_part3.md > {work_id}_master_prompt_v{n}.md
wc -l {work_id}_master_prompt_v{n}.md
```

**验证**：最终文件行数 ≈ part1 + part2 + part3

---

## Task 5: 清理临时文件（可选）

```bash
rm workspace/master_prompt/{work_id}/v{n}_part1.md
rm workspace/master_prompt/{work_id}/v{n}_part2.md
rm workspace/master_prompt/{work_id}/v{n}_part3.md
```
```

### Step 5: 预估规模并推荐执行方式

根据维度报告总行数：

| 维度报告总行数 | 预估主提示词 | 推荐执行方式 |
|:---|:---|:---|
| <3000行 | <400行 | 当前会话直接执行 |
| 3000-6000行 | 400-800行 | subagent 后台执行 |
| >6000行 | >800行 | **新会话执行**（能看进度） |

### Step 6: 向用户展示选择

```
计划已保存到：docs/plans/{filename}.md

维度报告：{X} 行 → 预估主提示词：{Y} 行

执行方式：

1. **当前会话 subagent**
   - 3个并行 subagent 生成 Part1/2/3
   - 后台执行，完成后通知
   - 缺点：看不到进度

2. **新会话执行**（推荐：{如果>6000行}）
   - 开新对话框，输入：执行计划 docs/plans/{filename}.md
   - 每步都能看到进度
   - 中断后可从断点继续

选哪个？
```

### Step 7A: 如果用户选"当前会话 subagent"

并行启动3个 subagent：

```python
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part1规则层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 1，生成 Part 1"
)
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part2参数层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 2，生成 Part 2"
)
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part3蓝图层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 3，生成 Part 3"
)
```

等待完成后执行 Task 4（拼接）。

### Step 7B: 如果用户选"新会话执行"

告诉用户：

```
请开一个新的 Claude Code 会话，输入：

执行计划 docs/plans/{filename}.md

新会话会读取计划，按 Task 1 → 2 → 3 → 4 顺序执行。
每完成一个 Task 会报告进度。
```

## 断点续传

如果执行中断，检查哪些 part 文件已存在：

```bash
ls workspace/master_prompt/{work_id}/v{n}_part*.md
```

- part1 存在 → 从 Task 2 继续
- part1 + part2 存在 → 从 Task 3 继续
- 三个都存在 → 执行 Task 4（拼接）

## 与 CLAUDE.md Skill 3 的关系

本 skill 替换 CLAUDE.md 中的 Skill 3（整合主提示词）：
- 旧版：直接启动 subagent，用户看不到进度
- 新版：先生成计划文件，用户选择执行方式，支持断点续传
