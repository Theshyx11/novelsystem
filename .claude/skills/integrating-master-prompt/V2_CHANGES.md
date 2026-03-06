# integrating-master-prompt Skill v2 变更说明

## 版本信息
- 版本：v2
- 创建日期：2026-03-04
- 基于版本：v1
- 变更类型：架构重构（按维度→按层级）

## 核心变更

### 变更1：Step 3 映射表重构

**修改前（v1）**：按维度分配
```
Part 1（规则层）: wittgenstein + style + instinct
Part 2（参数层）: rhythm + narrative + power
Part 3（蓝图层）: neural + emotion + 其他所有维度
```

**修改后（v2）**：按层级分配
```
Part 1（核心机制）: 所有维度的 Layer 3
Part 2（实现参考）: 所有维度的 Layer 2
Part 3（禁止清单）: 所有维度的 Layer 1
```

**理由**：匹配 meta-integrator v15 的三层架构输入要求

---

### 变更2：Task 调用逻辑重构

**修改前（v1）**：分维度调用
```python
# Task 1: 生成 Part 1
Task(
  subagent_type="meta-integrator",
  prompt="读取维度报告：wittgenstein + style + instinct
         生成内容：元数据、创作原则、禁止/必须行为、场景载体约束、职业约束"
)
```

**修改后（v2）**：分层级调用
```python
# Task 1: 生成 Part 1（核心机制）
Task(
  subagent_type="meta-integrator",
  description="生成v{n} Part1核心机制",
  prompt="""
你是元整合器v15。任务：生成Part 1（核心机制清单）。

输入文件：workspace/dimension_analysis/{work_id}/ 下所有维度报告
提取规则：只读取每个报告的"Layer 3: 哲学机制层"章节

提取内容：
1. 机制公式（如：压缩比 = 完整叙事长度 / 实际文本长度）
2. 验证方法（如：压缩比≥60%，解码成本≤3/10）
3. 触发条件（如：载体描述出现时）
4. 失效标志（如：读者无法解码载体含义）

整合逻辑：
1. 识别冲突机制（如"快节奏"vs"慢节奏"）
2. 按优先级排序（核心机制>辅助机制）
3. 生成融合公式（如"快节奏主导，局部慢节奏调节"）

输出文件：workspace/master_prompt/{work_id}/v{n}_part1.md
"""
)

# Task 2: 生成 Part 2（实现参考）
Task(
  subagent_type="meta-integrator",
  description="生成v{n} Part2实现参考",
  prompt="""
你是元整合器v15。任务：生成Part 2（实现参考库）。

输入文件：workspace/dimension_analysis/{work_id}/ 下所有维度报告
提取规则：只读取每个报告的"Layer 2: 实现模式层"章节

提取内容：
1. 实现模式（implementation patterns）
2. 场景模板（scene templates）
3. 正例反例（positive/negative examples）
4. 失败案例（failure cases）
5. 替代方案（alternative solutions）

整合逻辑：
1. 按场景类型分组（开篇/冲突/高潮/结尾）
2. 提供多方案选择（Plan A/B/C）
3. 标注失败案例（避免陷阱）

输出文件：workspace/master_prompt/{work_id}/v{n}_part2.md（追加到part1末尾）
"""
)

# Task 3: 生成 Part 3（禁止清单）
Task(
  subagent_type="meta-integrator",
  description="生成v{n} Part3禁止清单",
  prompt="""
你是元整合器v15。任务：生成Part 3（禁止清单）。

输入文件：workspace/dimension_analysis/{work_id}/ 下所有维度报告
提取规则：只读取每个报告的"Layer 1: 表层禁止层"章节

提取内容：
1. 禁止行为（prohibited behaviors）
2. 违反后果（violation consequences）
3. 检测方法（detection methods）

整合逻辑：
1. 去重重复的禁止项
2. 按严重程度排序（致命错误>风格问题）
3. 添加后果描述

输出文件：workspace/master_prompt/{work_id}/v{n}_part3.md（追加到part2末尾）
"""
)
```

---

### 变更3：完备性校验逻辑

**修改前（v1）**：检查维度是否都分配到Part
```
✅ 已分配（{已分配数}/{已扫描数}）：
  Part 1: wittgenstein_analysis_v1, style_dimension_v4, instinct_dimension_v1
  Part 2: rhythm_dimension_v4, narrative_dimension_v3, power_dimension_v3
  Part 3: neural_dimension_v6, emotion_dimension_v1, ...
```

**修改后（v2）**：检查维度是否都有三层结构
```
✅ 已分配（{已扫描数}个维度 × 3层 = {已分配数}个内容块）：
  Part 1（Layer 3机制）: 从 {已扫描数} 个维度提取 Layer 3
  Part 2（Layer 2实现）: 从 {已扫描数} 个维度提取 Layer 2
  Part 3（Layer 1禁止）: 从 {已扫描数} 个维度提取 Layer 3

⚠️ 缺少层级的维度（需要重构）：
  {维度名} 缺少 Layer {N}

❌ 未采用三层架构的维度（需要重构）：
  {维度名}（版本 v{n}）
```

---

## 使用说明

### 对于主会话（Claude Code）

当用户说"整合主提示词"时：

1. **Step 1-2 不变**：自动获取 work_id 和版本号，扫描维度报告
2. **Step 3 使用新逻辑**：按层级分配（不再按维度分配）
3. **Step 3.5 使用新校验**：检查三层结构完整性
4. **Step 4 生成计划文件**：Task 调用使用新的 prompt 模板（见上文）
5. **Step 5-7 不变**：预估规模、用户选择、执行

### 对于执行计划的会话

读取计划文件后，按 Task 1/2/3 顺序执行：
- Task 1：调用 meta-integrator v15 生成 Part 1（核心机制）
- Task 2：调用 meta-integrator v15 生成 Part 2（实现参考）
- Task 3：调用 meta-integrator v15 生成 Part 3（禁止清单）
- Task 4：拼接最终文件（cat part1 part2 part3 > final）
- Task 5：清理临时文件

---

## 兼容性说明

### 向后兼容

- 如果某维度报告未采用三层架构（旧版本），使用 fallback：
  - 读取完整内容
  - 归入 Part 3
  - 标记为 WARN，提示用户后续重构

### 向前兼容

- 新增维度时无需修改映射表（自动按层级提取）
- 确保新维度采用三层架构（Layer 3/2/1）

---

## 测试检查清单

- [ ] Step 3 映射表已更新为按层级分配
- [ ] Step 3.5 完备性校验已更新为检查三层结构
- [ ] Task 1/2/3 的 prompt 已更新为提取 Layer 3/2/1
- [ ] 计划文件模板已更新（包含新的校验结果格式）
- [ ] 与 meta-integrator v15 的接口匹配

---

## 预期效果

- 主提示词采用三层结构（Part 1机制+Part 2实现+Part 3禁止）
- chapter-generator v10 能读取三层主提示词
- 解决v21反馈暴露的问题（生成层"抄特征"而非"用机制"）

---

**文件路径**：`.claude/skills/integrating-master-prompt/V2_CHANGES.md`
**对应 SKILL.md**：`.claude/skills/integrating-master-prompt/SKILL.md`（需手动应用变更）
**变更日期**：2026-03-04
