# micang v21整合计划（meta_v14验证）

**目标**：用v13时期维度报告 + meta_v14重新整合，验证v14是否解决"禁止复制"规则丢失问题

**维度报告**（v13时期）：
- neural_dimension_v5_20260214.md
- style_dimension_v4_20260214.md
- rhythm_dimension_v2_20260214.md
- narrative_dimension_v2_20260215.md
- power_dimension_v3_20260213.md
- emotion_dimension_v1_20260210.md
- desire_dimension_v1_20260210.md
- drama_dimension_v1_20260210.md
- identity_dimension_v1_20260210.md
- justice_dimension_v1_20260210.md
- recognition_dimension_v1_20260210.md

**输出文件**：workspace/master_prompt/micang/micang_master_prompt_v21.md

---

## Task 1: 生成Part 1（规则层）

调用meta-integrator v14生成Part 1。

**输入文件**：
- workspace/dimension_analysis/micang/style_dimension_v4_20260214.md
- workspace/dimension_analysis/micang/instinct_dimension_v1_20260213.md（如果存在）

**输出文件**：workspace/master_prompt/micang/v21_part1.md

---

## Task 2: 生成Part 2（参数层）

**输入文件**：
- workspace/dimension_analysis/micang/rhythm_dimension_v2_20260214.md
- workspace/dimension_analysis/micang/narrative_dimension_v2_20260215.md
- workspace/dimension_analysis/micang/power_dimension_v3_20260213.md

**输出文件**：workspace/master_prompt/micang/v21_part2.md

---

## Task 3: 生成Part 3（蓝图层）

**输入文件**：
- workspace/dimension_analysis/micang/neural_dimension_v5_20260214.md
- workspace/dimension_analysis/micang/emotion_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/identity_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md
- workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md

**输出文件**：workspace/master_prompt/micang/v21_part3.md

---

## Task 4: 拼接最终文件

```bash
cat workspace/master_prompt/micang/v21_part1.md \
    workspace/master_prompt/micang/v21_part2.md \
    workspace/master_prompt/micang/v21_part3.md \
    > workspace/master_prompt/micang/micang_master_prompt_v21.md
```

---

## Task 5: 清理临时文件

```bash
rm workspace/master_prompt/micang/v21_part*.md
```

---

## 验证重点

生成的v21主提示词应该包含：
- ✅ "禁止复制清单"章节（v14新增）
- ✅ 明确列出对标作品的场景、职业、物件
- ✅ "必须创新"的硬性约束
