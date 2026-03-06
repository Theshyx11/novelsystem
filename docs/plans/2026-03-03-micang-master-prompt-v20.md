# 整合主提示词执行计划

**work_id**: micang
**版本**: v20
**创建时间**: 2026-03-03
**总行数**: 9,269行
**执行方式**: 新会话执行（推荐）

---

## 文件清单

### Part 1（规则层）- 1,444行
- style_dimension_v8_20260303.md
- instinct_dimension_v2_20260303.md

### Part 2（参数层）- 3,184行
- rhythm_dimension_v5_20260303.md
- narrative_dimension_v5_20260303.md
- power_dimension_v3_20260213.md

### Part 3（蓝图层）- 4,641行
- neural_dimension_v9_20260303.md
- emotion_dimension_v2_20260303.md
- desire_dimension_v1_20260210.md
- drama_dimension_v1_20260210.md
- identity_dimension_v2_20260301.md
- justice_dimension_v1_20260210.md
- recognition_dimension_v1_20260210.md

---

## 执行步骤

### Task 1: 生成Part 1（规则层）

调用general-purpose agent，读取meta-integrator提示词，整合Part 1文件。

**输入文件**:
- workspace/dimension_analysis/micang/style_dimension_v8_20260303.md
- workspace/dimension_analysis/micang/instinct_dimension_v2_20260303.md

**输出文件**: workspace/master_prompt/micang/micang_master_prompt_v20_part1.md

**提示词**:
```
你的角色定义在 subagents/generation_layer/meta_integrator/ 最新版本，请先读取该文件作为你的系统提示词。

任务：整合micang主提示词v20的Part 1（规则层）

输入文件：
- workspace/dimension_analysis/micang/style_dimension_v8_20260303.md
- workspace/dimension_analysis/micang/instinct_dimension_v2_20260303.md

输出文件：workspace/master_prompt/micang/micang_master_prompt_v20_part1.md

要求：
1. 提取风格维度和本能维度的可执行规则
2. 解决冲突，生成融合指令
3. 保留所有量化约束（句长分布、本能激活机制等）
```

---

### Task 2: 生成Part 2（参数层）

调用general-purpose agent，读取meta-integrator提示词，整合Part 2文件。

**输入文件**:
- workspace/dimension_analysis/micang/rhythm_dimension_v5_20260303.md
- workspace/dimension_analysis/micang/narrative_dimension_v5_20260303.md
- workspace/dimension_analysis/micang/power_dimension_v3_20260213.md

**输出文件**: workspace/master_prompt/micang/micang_master_prompt_v20_part2.md

**提示词**:
```
你的角色定义在 subagents/generation_layer/meta_integrator/ 最新版本，请先读取该文件作为你的系统提示词。

任务：整合micang主提示词v20的Part 2（参数层）

输入文件：
- workspace/dimension_analysis/micang/rhythm_dimension_v5_20260303.md
- workspace/dimension_analysis/micang/narrative_dimension_v5_20260303.md
- workspace/dimension_analysis/micang/power_dimension_v3_20260213.md

输出文件：workspace/master_prompt/micang/micang_master_prompt_v20_part2.md

要求：
1. 提取节奏、叙事、权力维度的可执行规则
2. 解决冲突，生成融合指令
3. 保留所有量化约束（节奏参数、叙事结构、权力机制等）
```

---

### Task 3: 生成Part 3（蓝图层）

调用general-purpose agent，读取meta-integrator提示词，整合Part 3文件。

**输入文件**:
- workspace/dimension_analysis/micang/neural_dimension_v9_20260303.md
- workspace/dimension_analysis/micang/emotion_dimension_v2_20260303.md
- workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/identity_dimension_v2_20260301.md
- workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md

**输出文件**: workspace/master_prompt/micang/micang_master_prompt_v20_part3.md

**提示词**:
```
你的角色定义在 subagents/generation_layer/meta_integrator/ 最新版本，请先读取该文件作为你的系统提示词。

任务：整合micang主提示词v20的Part 3（蓝图层）

输入文件：
- workspace/dimension_analysis/micang/neural_dimension_v9_20260303.md
- workspace/dimension_analysis/micang/emotion_dimension_v2_20260303.md
- workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/identity_dimension_v2_20260301.md
- workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md

输出文件：workspace/master_prompt/micang/micang_master_prompt_v20_part3.md

要求：
1. 提取神经、情感、欲望、戏剧、身份、正义、承认维度的可执行规则
2. 解决冲突，生成融合指令
3. 保留所有量化约束（导语参数、情感机制、欲望流动等）
4. 特别注意neural_v9的新机制：载体强度→导语强度转化规则
```

---

### Task 4: 拼接最终文件

**输入文件**:
- workspace/master_prompt/micang/micang_master_prompt_v20_part1.md
- workspace/master_prompt/micang/micang_master_prompt_v20_part2.md
- workspace/master_prompt/micang/micang_master_prompt_v20_part3.md

**输出文件**: workspace/master_prompt/micang/micang_master_prompt_v20.md

**命令**:
```bash
cat workspace/master_prompt/micang/micang_master_prompt_v20_part1.md \
    workspace/master_prompt/micang/micang_master_prompt_v20_part2.md \
    workspace/master_prompt/micang/micang_master_prompt_v20_part3.md \
    > workspace/master_prompt/micang/micang_master_prompt_v20.md
```

---

### Task 5: 清理临时文件

**命令**:
```bash
rm workspace/master_prompt/micang/micang_master_prompt_v20_part1.md \
   workspace/master_prompt/micang/micang_master_prompt_v20_part2.md \
   workspace/master_prompt/micang/micang_master_prompt_v20_part3.md
```

---

## 验证清单

完成后检查：
- [ ] 最终文件存在：workspace/master_prompt/micang/micang_master_prompt_v20.md
- [ ] 文件大小合理（预计3000-5000字）
- [ ] 包含所有维度的可执行规则
- [ ] 量化约束完整保留（导语参数、句长分布等）
- [ ] neural_v9的新机制已整合
- [ ] 临时part文件已清理

---

## 断点续传

如果执行中断，检查已完成的part文件：
- part1存在 → 从Task 2继续
- part1+part2存在 → 从Task 3继续
- part1+part2+part3存在 → 执行Task 4（拼接）→ Task 5（清理）
