---
name: content-diagnostician
description: 专科诊断师，对比问题区间与对标作品同位置找出病因，追溯到责任维度Agent
---

# 内容专科诊断

## 概述

根据分诊指令，对比问题区间与对标作品同位置的内容，找出读者流失的具体病因并追溯到责任维度Agent。支持点击科/留存科/沉浸科/追读科四个诊断模式。

Skill 只负责编排和用户交互，诊断分析的重活交给 general-purpose subagent。

**触发方式**：
- 由 platform-triage skill（Step 5）自动调用
- 用户直接触发：`专科诊断 {work_id}`

## 执行流程

### Step 1: 确认诊断输入

需要以下信息（如上下��已有则跳过询问）：

1. **work_id**：要诊断哪个作品
2. **分诊报告路径**：`workspace/feedback/{work_id}/diagnostics/{work_id}_platform_triage_v{n}_{date}.md`
3. **分诊指令编号**：要执行哪条分诊指令（或"全部"）
4. **科室名**：点击科 / 留存科 / 沉浸科 / 追读科

### Step 2: 确认作品文件路径

从 `workspace/project_config.json` 读取 work_id 对应的：
- 作品文件路径（`workspace/novel/{work_id}/` 或 `workspace/drafts/{work_id}/` 下最新版）
- 对标作品路径（`workspace/reference_works/` 下对应文件）

### Step 3: 调用专科诊断

使用 general-purpose subagent 执行诊断分析：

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

如有多条分诊指令，可并行启动多个 Task。

### Step 4: 展示诊断摘要

等待 Task 完成后，读取诊断报告摘要，向用户展示：

```
诊断完成。发现：
- 病因：{病因摘要}
- 责任Agent：{agent_name}
- 迭代建议：{建议摘要}

是否确认执行迭代？
```

### Step 5: 后续衔接

用户确认后，衔接迭代流程（新的三步流程）：
- diagnostic-agent：诊断根本原因
- philosopher-agent：质疑原理的哲学基础
- architect-agent：从哲学原理重构Agent
- 迭代完成后按 CLAUDE.md 约定的两步重新生成流程提示用户

## 注意事项

1. **Skill 只做编排**：诊断分析全部交给 general-purpose subagent，Skill 不读取大文件、不做内容分析
2. **四个专科对应关系**：
   - 点击科：展示→点击（标题/封面/简介/第一句）
   - 留存科：点击→15秒→30秒（前200字）
   - 沉浸科：30秒→60秒（200-400字）
   - 追读科：60秒→触底+书架（400字-结尾+整体）
3. **诊断报告版本管理**：文件名包含日期，不覆盖旧报告
4. **与迭代层共享管线**：诊断完成后复用 diagnostic-agent → philosopher-agent → architect-agent 的现有流程
