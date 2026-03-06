# 闭环迭代 Skill

## 触发词
- `闭环迭代`
- `开始迭代`
- `我要迭代`
- `迭代`
- `执行迭代`

## 功能描述
执行完整的迭代循环：对比分析 → 定责 → 迭代Agent → 重新分析 → 重新整合 → 重新生成草稿。
一轮结束后停下，等待用户决定是否继续下一轮。

## 前置条件
- `workspace/drafts/{work_id}/` 下有草稿文件
- `workspace/feedback/{work_id}/` 下有人类反馈

## 操作步骤

### 步骤1：询问基本信息
询问用户：
- 要迭代哪个作品（work_id）
- 要迭代哪个草稿版本（draft_version）

### 步骤2：执行对比分析
调用comparison-agent生成AI对比报告（如果还没有）：
```
Task(
  subagent_type="comparison-agent",
  description="对比分析{work_id}",
  prompt="对比 {work_id} 的草稿 v{n} 与对标作品，生成AI对比报告，追加到 workspace/feedback/{work_id}/{work_id}_draft_v{n}_feedback.md"
)
```

### 步骤3：执行定责分析
调用attribution-agent v4进行定责：
```
Task(
  subagent_type="attribution-agent",
  description="定责分析{work_id}",
  prompt="根据 workspace/feedback/{work_id}/{work_id}_draft_v{n}_feedback.md 中的人类反馈和AI对比报告，执行定责分析（v4哲学理论回溯），保存到 workspace/feedback/{work_id}/{work_id}_v{n}_attribution_v4.md"
)
```

### 步骤4：向用户展示定责摘要
读取定责报告，向用户展示：
- 失效机制列表
- 问题层级（Layer 3/1/2）
- 责任Agent
- 迭代优先级（P0/P1/P2）

询问用户是否确认执行迭代。

### 步骤5：执行迭代优化（需用户确认）
调用iteration-agent v4迭代对应的Agent：
```
Task(
  subagent_type="iteration-agent",
  description="迭代优化{agent_name}",
  prompt="根据定责报告 workspace/feedback/{work_id}/{work_id}_v{n}_attribution_v4.md，迭代优化 {agent_name}，更新 subagents/ 和 .claude/agents/ 两处文件，更新changelog"
)
```

### 步骤6：重新分析维度
调用被迭代的维度分析Agent重新分析：
```
Task(
  subagent_type="{dimension}-dimension",
  description="重新分析{work_id}的{dimension}维度",
  prompt="重新分析 {work_id}，使用新版本的Agent提示词，保存到 workspace/dimension_analysis/{work_id}/{dimension}_dimension_v{n+1}_{date}.md"
)
```

### 步骤7：增量更新主提示词
使用incremental-update-master-prompt Skill更新主提示词：
```
Skill(
  skill="incremental-update-master-prompt",
  prompt="增量更新 {work_id} 的主提示词，更新维度：{dimension}"
)
```

### 步骤8：重新生成草稿
调用chapter-generator生成新版本草稿：
```
Task(
  subagent_type="chapter-generator",
  description="生成{work_id}新版草稿",
  prompt="根据 {work_id} 的最新主提示词 v{n+1} 生成导语+前三章，保存到 workspace/drafts/{work_id}/{work_id}_draft_v{n+1}.md"
)
```

### 步骤9：创建新反馈模板
创建新版本的反馈模板：
```
workspace/feedback/{work_id}/{work_id}_draft_v{n+1}_feedback.md
```

### 步骤10：报告完成
向用户报告：
- 迭代完成的Agent及版本号
- 新版本草稿路径
- 提示用户阅读新草稿，填写反馈后决定：
  - 继续迭代：再次触发本Skill
  - 停止迭代：草稿已达标

## 输出示例

```
闭环迭代完成！

本轮迭代摘要：
- 迭代Agent：neural-dimension v10 → v11
- 问题层级：Layer 1（禁止清单不完整）
- 新版草稿：workspace/drafts/micang/micang_draft_v2.md

请阅读新版草稿，然后决定：
1. 继续迭代：填写反馈后再次执行「闭环迭代」
2. 停止迭代：草稿已达标，执行「生成完整短篇」
```

## 注意事项

1. **一次只迭代一个Agent**：如果定责报告指出多个Agent有问题，优先迭代P0级别的Agent
2. **版本号自动递增**：每次迭代后，草稿版本号+1
3. **人类控制循环**：系统执行一轮后停下，由人类决定是否继续
4. **保持work_id一致**：整个迭代过程中work_id不变，确保追溯链完整
