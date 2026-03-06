# 主提示词整合执行计划

## 基本信息
- **作品ID**: micang
- **作品名称**: 我们的迷藏
- **目标版本**: v18
- **创建日期**: 2026-03-03
- **总行数**: 10,154 行
- **推荐执行方式**: 新会话执行（可见进度）

## 维度报告扫描结果

### Part 1 - 规则层 (2,563行)
1. `workspace/dimension_analysis/micang/style_dimension_v7_20260303.md` (1,601行)
2. `workspace/dimension_analysis/micang/instinct_dimension_v2_20260303.md` (962行)

### Part 2 - 参数层 (3,184行)
1. `workspace/dimension_analysis/micang/rhythm_dimension_v5_20260303.md` (1,435行)
2. `workspace/dimension_analysis/micang/narrative_dimension_v5_20260303.md` (1,041行)
3. `workspace/dimension_analysis/micang/power_dimension_v3_20260213.md` (708行)

### Part 3 - 蓝图层 (4,407行)
1. `workspace/dimension_analysis/micang/neural_dimension_v7_20260303.md` (515行)
2. `workspace/dimension_analysis/micang/emotion_dimension_v2_20260303.md` (861行)
3. `workspace/dimension_analysis/micang/identity_dimension_v2_20260301.md` (418行)
4. `workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md` (600行)
5. `workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md` (658行)
6. `workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md` (679行)
7. `workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md` (676行)

## 完备性校验

**扫描到的维度**: 12个
- style, instinct, rhythm, narrative, power, neural, emotion, identity, justice, drama, desire, recognition

**分配到的维度**: 12个
- Part 1: style, instinct
- Part 2: rhythm, narrative, power
- Part 3: neural, emotion, identity, justice, drama, desire, recognition

**差异**: 0个

**校验结果**: ✅ PASS

## 执行步骤

### Task 1: 生成 Part 1 (规则层)

```
Task(
  subagent_type="general-purpose",
  description="整合Part1规则层",
  prompt="""你的任务是整合micang的主提示词Part 1（规则层）。

**输入文件**：
1. workspace/dimension_analysis/micang/style_dimension_v7_20260303.md (1,601行)
2. workspace/dimension_analysis/micang/instinct_dimension_v2_20260303.md (962行)

**输出文件**：workspace/master_prompt/micang/v18_part1.md

**整合要求**：
1. 读取上述2个维度报告
2. 提取"可执行规则清单"和"逆向工程提示词"章节
3. 按照meta-integrator的整合逻辑生成Part 1内容
4. 保存到指定输出文件

**重要**：这是Part 1/3，只处理规则层维度。"""
)
```

### Task 2: 生成 Part 2 (参数层)

```
Task(
  subagent_type="general-purpose",
  description="整合Part2参数层",
  prompt="""你的任务是整合micang的主提示词Part 2（参数层）。

**输入文件**：
1. workspace/dimension_analysis/micang/rhythm_dimension_v5_20260303.md (1,435行)
2. workspace/dimension_analysis/micang/narrative_dimension_v5_20260303.md (1,041行)
3. workspace/dimension_analysis/micang/power_dimension_v3_20260213.md (708行)

**输出文件**：workspace/master_prompt/micang/v18_part2.md

**整合要求**：
1. 读取上述3个维度报告
2. 提取"可执行规则清单"和"逆向工程提示词"章节
3. 按照meta-integrator的整合逻辑生成Part 2内容
4. 保存到指定输出文件

**重要**：这是Part 2/3，只处理参数层维度。"""
)
```

### Task 3: 生成 Part 3 (蓝图层)

```
Task(
  subagent_type="general-purpose",
  description="整合Part3蓝图层",
  prompt="""你的任务是整合micang的主提示词Part 3（蓝图层）。

**输入文件**：
1. workspace/dimension_analysis/micang/neural_dimension_v7_20260303.md (515行)
2. workspace/dimension_analysis/micang/emotion_dimension_v2_20260303.md (861行)
3. workspace/dimension_analysis/micang/identity_dimension_v2_20260301.md (418行)
4. workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md (600行)
5. workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md (658行)
6. workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md (679行)
7. workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md (676行)

**输出文件**：workspace/master_prompt/micang/v18_part3.md

**整合要求**：
1. 读取上述7个维度报告
2. 提取"可执行规则清单"和"逆向工程提示词"章节
3. 按照meta-integrator的整合逻辑生成Part 3内容
4. 保存到指定输出文件

**重要**：这是Part 3/3，只处理蓝图层维度。"""
)
```

### Task 4: 拼接最终文件

```
Task(
  subagent_type="general-purpose",
  description="拼接最终主提示词",
  prompt="""你的任务是拼接micang的最终主提示词v18。

**输入文件**：
1. workspace/master_prompt/micang/v18_part1.md
2. workspace/master_prompt/micang/v18_part2.md
3. workspace/master_prompt/micang/v18_part3.md

**输出文件**：workspace/master_prompt/micang/micang_master_prompt_v18.md

**拼接要求**：
1. 读取3个part文件
2. 按顺序拼接：Part1 + Part2 + Part3
3. 添加文件头部元数据（work_id, version, generated_at等）
4. 保存到最终文件

**重要**：这是最后的拼接步骤，生成完整的主提示词。"""
)
```

### Task 5: 清理临时文件

```bash
rm workspace/master_prompt/micang/v18_part1.md
rm workspace/master_prompt/micang/v18_part2.md
rm workspace/master_prompt/micang/v18_part3.md
```

## 断点续传支持

- 如果 v18_part1.md 存在 → 从 Task 2 继续
- 如果 v18_part1.md + v18_part2.md 存在 → 从 Task 3 继续
- 如果所有3个part存在 → 执行 Task 4（拼接）→ Task 5（清理）

## 执行建议

**总行数**: 10,154行 (>6000)
**推荐方式**: 新会话执行（可见进度）

**在新会话中输入**：
```
执行计划 docs/plans/2026-03-03-micang-master-prompt-v18.md
```

**或在当前会话使用subagent后台执行**（不可见进度）
