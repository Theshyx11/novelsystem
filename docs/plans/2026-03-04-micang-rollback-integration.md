# 回滚整合执行计划（基于v13维度报告）

**work_id**: micang
**版本**: v_rollback
**创建时间**: 2026-03-04
**说明**: 使用v13主提示词时期的维度报告版本，验证问题是否出在维度分析层

---

## 文件清单（v13版本）

### Part 1（规则层）
- style_dimension_v4_20260214.md
- instinct_dimension_v1_20260213.md

### Part 2（参数层）
- rhythm_dimension_v2_20260214.md
- narrative_dimension_v2_20260215.md
- power_dimension_v3_20260213.md

### Part 3（蓝图层）
- neural_dimension_v5_20260214.md
- emotion_dimension_v1_20260210.md
- desire_dimension_v1_20260210.md
- drama_dimension_v1_20260210.md
- identity_dimension_v1_20260210.md
- justice_dimension_v1_20260210.md
- recognition_dimension_v1_20260210.md

---

## 执行步骤

### Task 1: 生成Part 1（规则层）

调用general-purpose agent整合Part 1。

**输入**:
- workspace/dimension_analysis/micang/style_dimension_v4_20260214.md
- workspace/dimension_analysis/micang/instinct_dimension_v1_20260213.md

**输出**: workspace/master_prompt/micang/micang_master_prompt_v_rollback_part1.md

---

### Task 2: 生成Part 2（参数层）

**输入**:
- workspace/dimension_analysis/micang/rhythm_dimension_v2_20260214.md
- workspace/dimension_analysis/micang/narrative_dimension_v2_20260215.md
- workspace/dimension_analysis/micang/power_dimension_v3_20260213.md

**输出**: workspace/master_prompt/micang/micang_master_prompt_v_rollback_part2.md

---

### Task 3: 生成Part 3（蓝图层）

**输入**:
- workspace/dimension_analysis/micang/neural_dimension_v5_20260214.md
- workspace/dimension_analysis/micang/emotion_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/identity_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md

**输出**: workspace/master_prompt/micang/micang_master_prompt_v_rollback_part3.md

---

### Task 4: 拼接最终文件

```bash
cat workspace/master_prompt/micang/micang_master_prompt_v_rollback_part1.md \
    workspace/master_prompt/micang/micang_master_prompt_v_rollback_part2.md \
    workspace/master_prompt/micang/micang_master_prompt_v_rollback_part3.md \
    > workspace/master_prompt/micang/micang_master_prompt_v_rollback.md
```

---

### Task 5: 清理临时文件

```bash
rm workspace/master_prompt/micang/micang_master_prompt_v_rollback_part*.md
```

---

### Task 6: 生成草稿

调用chapter-generator生成草稿。

**输入**: workspace/master_prompt/micang/micang_master_prompt_v_rollback.md

**输出**: workspace/drafts/micang/micang_draft_v_rollback.md
