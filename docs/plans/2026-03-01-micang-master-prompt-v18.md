# micang 主提示词 v18 整合计划

> **执行指令**：新会话中输入"执行计划 docs/plans/2026-03-01-micang-master-prompt-v18.md"

**目标**：整合全部 13 份维度报告，生成主提示词 v18

**维度报告统计**：
- 总文件数：13
- 总行数：10600
- 预估主提示词：1000-1200 行
- **完备性校验**：PASS
  - 已分配：13 个维度
  - Fallback：无

---

## Task 1: 生成 Part 1（规则层）

**读取文件**：
- `subagents/generation_layer/meta_integrator/v12.md`（整合器提示词，先读）
- `workspace/dimension_analysis/micang/wittgenstein_analysis_v1_20260210.md`（464行）
- `workspace/dimension_analysis/micang/style_dimension_v6_20260301.md`（2082行）
- `workspace/dimension_analysis/micang/instinct_dimension_v1_20260213.md`（1355行）

**输出文件**：`workspace/master_prompt/micang/v18_part1.md`

**生成内容**：
1. 元数据（work_id: micang, version: v18, date: 2026-03-01, 整合器版本: meta_integrator v12, 维度数量: 13）
2. 创作原则声明（深层规则 vs 表层模板）
3. 禁止行为清单
4. 必须行为清单
5. 场景认知适配约束
6. 载体认知门槛约束
7. ⚠️ 角色职业与生活形式约束（从 style_dimension v6 的"目标读者生活形式映射"提取）
8. 深层规则vs表层模板对照表
9. 场景选择约束、质变递进约束、show-not-tell约束、确认句机制
10. 压缩爆炸因果链约束、可否认性平衡机制
11. 导语信息密度量化规则、原创性约束、对话格式规则

**验证命令**：
```bash
wc -l workspace/master_prompt/micang/v18_part1.md
# 预期：>300 行
```

**验证检查项**：
- [ ] 包含"角色职业与生活形式约束"章节
- [ ] 有具体的可代入职业池（非空）
- [ ] 有禁用职业清单（非空）
- [ ] 维度报告版本列表包含全部 13 份

---

## Task 2: 生成 Part 2（参数层）

**读取文件**：
- `subagents/generation_layer/meta_integrator/v12.md`（整合器提示词，先读）
- `workspace/dimension_analysis/micang/rhythm_dimension_v4_20260226.md`（952行）
- `workspace/dimension_analysis/micang/narrative_dimension_v3_20260226.md`（886行）
- `workspace/dimension_analysis/micang/power_dimension_v3_20260213.md`（708行）

**输出文件**：`workspace/master_prompt/micang/v18_part2.md`

**生成内容**：
1. 整合参数摘要表格（核心参数+来源维度）
2. 场景参数矩阵
3. 递进模式参数表
4. 悬念管理参数表
5. 冲突解决记录
6. 规则传达完整性检查结果

**验证命令**：
```bash
wc -l workspace/master_prompt/micang/v18_part2.md
# 预期：>200 行
```

---

## Task 3: 生成 Part 3（蓝图层）

**读取文件**：
- `subagents/generation_layer/meta_integrator/v12.md`（整合器提示词，先读）
- `workspace/dimension_analysis/micang/neural_dimension_v6_20260226.md`（444行）
- `workspace/dimension_analysis/micang/emotion_dimension_v1_20260210.md`（678行）
- `workspace/dimension_analysis/micang/recognition_dimension_v1_20260210.md`（676行）
- `workspace/dimension_analysis/micang/justice_dimension_v1_20260210.md`（600行）
- `workspace/dimension_analysis/micang/drama_dimension_v1_20260210.md`（658行）
- `workspace/dimension_analysis/micang/desire_dimension_v1_20260210.md`（679行）
- `workspace/dimension_analysis/micang/identity_dimension_v2_20260301.md`（418行）

**输出文件**：`workspace/master_prompt/micang/v18_part3.md`

**生成内容**：
1. 导语蓝图（6字段结构：叙事引擎/剧情模式/情感曲线/对标实现/创新约束/关联规则）
2. 第一章蓝图（10拍）
3. 第二章蓝图（10拍）
4. 第三章蓝图（10拍）
5. 高潮蓝图（4拍）
6. 结尾蓝图（4拍）
7. 蓝图过拟合自检清单

**验证命令**：
```bash
wc -l workspace/master_prompt/micang/v18_part3.md
# 预期：>300 行
```

---

## Task 4: 拼接最终文件

**命令**：
```bash
cd workspace/master_prompt/micang
cat v18_part1.md v18_part2.md v18_part3.md > micang_master_prompt_v18.md
wc -l micang_master_prompt_v18.md
```

**验证**：最终文件行数 ≈ part1 + part2 + part3

---

## Task 5: 清理临时文件（可选）

```bash
rm workspace/master_prompt/micang/v18_part1.md
rm workspace/master_prompt/micang/v18_part2.md
rm workspace/master_prompt/micang/v18_part3.md
```

---

## 断点续传

如果执行中断，检查哪些 part 文件已存在：

```bash
ls workspace/master_prompt/micang/v18_part*.md
```

- part1 存在 → 从 Task 2 继续
- part1 + part2 存在 → 从 Task 3 继续
- 三个都存在 → 执行 Task 4（拼接）
