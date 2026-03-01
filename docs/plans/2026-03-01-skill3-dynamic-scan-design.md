# Skill 3 动态扫描方案设计

> 日期：2026-03-01
> 状态：已批准
> 影响文件：`.claude/skills/integrating-master-prompt/SKILL.md`、`CLAUDE.md`

## 问题

Skill 3（整合主提示词）的维度→Part 分配是硬编码的，只覆盖 12 个维度，漏掉了 7 个（wittgenstein_analysis、archetype、ritual、space、time、body、game、myth）。且没有完备性校验，漏了不会报警。

实际案例：micang 的 v17 主提示词只整合了 2 份维度报告（style + instinct），漏掉了 11 份。

## 方案：动态扫描 + 映射表 + 完备性校验

核心思路：从"我告诉你有哪些报告"变成"你自己去看有哪些报告"。

### 1. 动态扫描（改造 Step 2）

扫描 `workspace/dimension_analysis/{work_id}/` 下所有 `.md` 文件：
- 排除辅助文件（`batch*_summary.md`、`dimension_selection_*`）
- 对每个维度只保留版本号最大的那份
- 输出"已发现维度清单"（维度名+版本+行数）

### 2. 维度→Part 映射表（改造 Step 3）

```
Part 1（规则层）：
  - wittgenstein_analysis
  - style_dimension
  - instinct_dimension

Part 2（参数层）：
  - rhythm_dimension
  - narrative_dimension
  - power_dimension

Part 3（蓝图层）：
  - neural_dimension
  - emotion_dimension
  - recognition_dimension
  - justice_dimension
  - drama_dimension
  - desire_dimension
  - identity_dimension
  - archetype_dimension
  - ritual_dimension
  - space_dimension
  - time_dimension
  - body_dimension
  - game_dimension
  - myth_dimension

Fallback：未在映射表中的维度 → 归入 Part 3
```

映射表设计要点：
- 只决定"归哪个 Part"，不决定"是否被纳入"
- 新增维度未加到映射表时 fallback 到 Part 3，不会漏
- 新增维度时只需加一行

### 3. 完备性校验（新增 Step 3.5）

在分配完成后，强制执行校验：

```
完备性校验报告：

✅ 已分配（N/N）：
  Part 1: ...
  Part 2: ...
  Part 3: ...

⚠️ 未在映射表中（走 fallback → Part 3）：
  （列表或"无"）

❌ 扫描到但未分配：
  （列表或"无"）

校验结果：PASS / WARN / FAIL
```

规则：
- 已分配数 == 已扫描数 → PASS
- 有 fallback 维度 → WARN（继续执行，建议更新映射表）
- 已分配数 < 已扫描数 → FAIL（停止报错）

校验结果输出给用户看，也写入计划文件。

### 4. 整体流程

```
Step 1: 自动获取 work_id 和版本号（不变）
Step 2: 动态扫描维度报告（改造）
Step 3: 按映射表分配到 Part（改造）
Step 3.5: 完备性校验（新增）
Step 4: 生成执行计划文件（微调，文件列表从扫描结果动态填充）
Step 5-7: 执行方式选择和执行（不变）
```

### 5. 改动范围

| 文件 | 改动 |
|---|---|
| `.claude/skills/integrating-master-prompt/SKILL.md` | 重写 Step 2/3，新增 Step 3.5，更新计划模板 |
| `CLAUDE.md` | 更新 Skill 3 描述中的 Step 3 分配表说明 |
| meta-integrator | 不需要改 |
