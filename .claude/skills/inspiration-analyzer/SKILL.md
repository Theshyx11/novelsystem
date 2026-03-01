---
name: inspiration-analyzer
description: 收录灵感素材并提取技法，保存到 workspace/inspiration/ 目录
---

# 灵感素材收录与技法提取

## 概述

从用户提供的优秀短篇文案、小说开头、慢剧脚本中收录素材，调用分析师提取可复用的创作技法，维护灵感素材库。

## 触发条件

用户说"收录灵感"时触发（对应 CLAUDE.md Skill 12）。

## 执行流程

### 1. 接收素材内容

用户粘贴素材内容（文案/开头/对话片段等）。如果用户尚未提供，请求用户粘贴。

### 2. 询问补充信息

使用 AskUserQuestion 询问以下信息（用户已主动提供的跳过）：

- **来源**：平台/作者/链接
- **你觉得好在哪**：直觉感受（如"开头一句话就想看下去"）
- **题材分类**：情感/都市/悬疑/玄幻/其他

### 3. 生成素材编号

扫描 `workspace/inspiration/entries/` 目录，找到最大编号，自增生成新编号：

```bash
ls workspace/inspiration/entries/ | grep -oP 'INS\d+' | sort -t'S' -k2 -n | tail -1
```

如果目录为空或不存在，从 INS001 开始。

### 4. 创建素材条目文件

按照 `workspace/inspiration/ENTRY_TEMPLATE.md` 的格式，创建文件：

```
workspace/inspiration/entries/INS{xxx}_{短名}.md
```

填入以下内容���AI分析部分留空）：
- 编号、收录日期、来源、题材、形式
- 原文（用户提供的素材）
- 用户备注（"你觉得好在哪"）
- 技法分析部分留空，等待 Step 5 的 subagent 填写

### 5. 调用分析师提取技法

使用 Task 工具调用 general-purpose subagent 执行分析：

```
Task(
  subagent_type="general-purpose",
  description="分析灵感素材INS{xxx}",
  prompt="你的角色定义在 subagents/inspiration_layer/inspiration_analyzer/ 目录下的最新版本文件（如 v1.md），请先读取该文件作为你的系统提示词。然后执行以下任务：

1. 读取素材条目文件 workspace/inspiration/entries/INS{xxx}_{短名}.md
2. 读取 workspace/inspiration/INDEX.md 检查已有技法（去重）
3. 按照你的分析流程（亮点识别→技法提取→情绪机制→适用性标注）分析素材
4. 将分析结果写入素材条目文件的「技法分析（AI填写）」部分
5. 更新 workspace/inspiration/INDEX.md，在对应分类下追加本条素材

注意：如果 entries/ 或 techniques/ 目录不存在，用 Bash mkdir -p 创建。"
)
```

### 6. 检查是否需要创建技法卡片

subagent 完成后，检查分析结果中提取的技法名称。扫描 INDEX.md，如果某个技法已出现 >= 2 次（来自不同素材），则：

```
Task(
  subagent_type="general-purpose",
  description="创建技法卡片：{技法名}",
  prompt="读取 workspace/inspiration/TECHNIQUE_TEMPLATE.md 了解技法卡片格式。然后根据以下素材中对该技法的分析，创建技法卡片 workspace/inspiration/techniques/{技法名}.md：
  - 素材1：workspace/inspiration/entries/{素材1文件}
  - 素材2：workspace/inspiration/entries/{素材2文件}
  技法卡片需要包含：技法定义、结构公式、关联素材、适用条件、生成指令片段。"
)
```

如果技法出现次数 < 2，跳过此步。

### 7. 完成确认

向用户展示：

```
灵感素材已收录

编号：INS{xxx}
文件：workspace/inspiration/entries/INS{xxx}_{短名}.md
提取技法：{技法1}、{技法2}（列出技法名称）
技法卡片：{已创建/未触发（出现次数不足）}
INDEX.md 已更新
```

## 注意事项

1. 主会话只负责编排（询问信息、创建条目文件、调用 subagent、展示结果），分析重活交给 subagent
2. 素材条目文件的创建在主会话完成（内容简短），技法分析由 subagent 填写
3. 如果 `workspace/inspiration/entries/` 目录不存在，用 `mkdir -p` 创建
4. 编号严格自增，不跳号
5. 短名用2-4个中文字，概括素材核心内容（如"反转开头"、"身份反差"）
