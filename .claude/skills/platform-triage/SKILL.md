---
name: platform-triage
description: 平台数据分诊，解读漏斗数据定位读者流失区间，编排分诊→专科诊断→迭代的完整流程
---

# 平台数据分诊

## 概述

基于平台真实数据（漏斗、点击率、留存等）驱动的迭代入口。Skill 负责编排和用户交互，分诊和诊断的重活交给 general-purpose subagent。

**触发词**：`平台数据迭代`（对应 CLAUDE.md Skill 13）

## 执行流程

### Step 1: 收集平台数据

询问用户以下信息（如上下文已有则跳过）：

1. **work_id**：要诊断哪个作品
2. **平台名称**：如"番茄小说"、"七猫"
3. **数据统计周期**：如"2026-02-20 ~ 2026-02-27"
4. **核心指标**：总展现量、总阅读量、点击率、评论数、点赞数、书架量
5. **漏斗数据**：展示人数 → 阅读人数 → 15秒阅读人数 → 30秒阅读人数 → 60秒阅读人数 → 触底人数
6. **其他数据**（如有）

### Step 2: 确认作品文件路径

从 `workspace/project_config.json` 读取 work_id 对应的：
- 作品文件路径（`workspace/novel/{work_id}/` 或 `workspace/drafts/{work_id}/` 下最新版）
- 对标作品路径（`workspace/reference_works/` 下对应文件）

### Step 3: 调用数据分诊师

使用 general-purpose subagent 执行分诊分析：

```
Task(
  subagent_type="general-purpose",
  description="分诊{work_id}平台数据",
  prompt="你的角色定义在 subagents/diagnosis_layer/platform_triage/v1.md，请先读取该文件作为你的系统提示词，然后执行以下任务：

对 {work_id} 的平台数据进行分诊分析。

平台：{平台名}
数据周期：{周期}
核心指标：{指标数据}
漏斗数据：{漏斗数据}

作品文件：{作品路径}
对标作品：{对标路径}

请生成分诊报告，保存到 workspace/feedback/{work_id}/diagnostics/{work_id}_platform_triage_v{n}_{date}.md"
)
```

### Step 4: 展示分诊摘要

等待 Task 完成后，读取分诊报告的摘要部分（主要流失点 + 分诊指令数量），向用户展示：

```
分诊完成。主要发现：
- 最大流失点：{区间}（{转化率}）
- 生成分诊指令：{N}条
- 涉及科室：{科室列表}

是否继续执行专科诊断？
```

### Step 5: 调用专科诊断师

用户确认后，按分诊指令逐条调用专科诊断（可并行）：

```
Task(
  subagent_type="general-purpose",
  description="诊断{work_id}{科室名}",
  prompt="你的角色定义在 subagents/diagnosis_layer/content_diagnostician/v1.md，请先读取该文件作为你的系统提示词，然后执行以下任务：

根据分诊报告 workspace/feedback/{work_id}/diagnostics/{work_id}_platform_triage_v{n}_{date}.md 中的分诊指令{N}，对 {work_id} 进行{科室名}诊断。

作品文件：{作品路径}
对标作品：{对标路径}

请生成诊断报告，保存到 workspace/feedback/{work_id}/diagnostics/{work_id}_diagnosis_{科室}_{date}.md"
)
```

### Step 6: 展示诊断摘要

等待所有诊断 Task 完成后，汇总展示：

```
诊断完成。汇总：
- {科室1}：{病因摘要} → 责任Agent：{agent_name}
- {科室2}：{病因摘要} → 责任Agent：{agent_name}

建议迭代的Agent：{agent列表}

是否确认执行迭代？
```

### Step 7: 执行迭代（需用户确认）

用户确认后，调用迭代流程（新的三步流程）：

1. diagnostic-agent：诊断根本原因
2. philosopher-agent：质疑原理的哲学基础
3. architect-agent：从哲学原理重构Agent

```
Task(
  subagent_type="general-purpose",
  description="重构{agent_name}",
  prompt="你的角色定义在 subagents/iteration_layer/architect_agent/ 下最新版本，请先读取该文件作为你的系统提示词，然后执行以下任务：

根据诊断报告 workspace/feedback/{work_id}/diagnostics/{work_id}_diagnosis_{科室}_{date}.md 重构 {agent_name}。
更新 subagents/ 和 .claude/agents/ 两处文件。"
)
```

### Step 8: 触发后续重新生成

迭代完成后，按 CLAUDE.md 约定的两步流程提示用户：

```
Agent 迭代完成。后续步骤：
1. 重新执行维度分析（执行维度分析）
2. 重新整合主提示词（整合主提示词）
3. 生成新 draft（生成初稿）← 必须先走这步
4. 用户确认 draft 后，再生成完整短篇（生成完整短篇）

禁止跳过 chapter-generator 直接调用 novel-generator。
```

## 注意事项

1. **Skill 只做编排**：分诊和诊断的实际分析全部交给 general-purpose subagent，Skill 不读取大文件、不做内容分析
2. **分诊报告版本管理**：文件名包含版本号和日期，不覆盖旧报告
3. **四个专科对应关系**：
   - 点击科：展示→点击（标题/封面/简介/第一句）
   - 留存科：点击→15秒→30秒（前200字）
   - 沉浸科：30秒→60秒（200-400字）
   - 追读科：60秒→触底+书架（400字-结尾+整体）
4. **与迭代层共享管线**：诊断完成后复用 diagnostic-agent → philosopher-agent → architect-agent 的现有流程
