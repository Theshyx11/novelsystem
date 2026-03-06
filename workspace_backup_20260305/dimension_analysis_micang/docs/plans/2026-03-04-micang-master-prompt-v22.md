# micang 主提示词整合执行计划 v22

## 元数据

- **work_id**: micang
- **work_name**: 我们的迷藏
- **目标版本**: v22
- **创建日期**: 2026-03-04
- **维度数量**: 11个
- **总行数**: 9047行
- **执行模式**: 新会话执行（推荐）

---

## 维度报告清单

| 维度 | 文件路径 | 行数 | 校验状态 |
|:---|:---|---:|:---|
| 神经维度 | `neural_dimension_v10_20260304.md` | 789 | ✅ PASS |
| 叙事维度 | `narrative_dimension_v6_20260304.md` | 677 | ✅ PASS |
| 风格维度 | `style_dimension_v8_20260304.md` | 799 | ✅ PASS |
| 节奏维度 | `rhythm_dimension_v6_20260304.md` | 733 | ✅ PASS |
| 情感维度 | `emotion_dimension_v3_20260304.md` | 701 | ✅ PASS |
| 身份维度 | `identity_dimension_v3_20260304.md` | 651 | ✅ PASS |
| 戏剧维度 | `drama_dimension_v3_20260304.md` | 631 | ✅ PASS |
| 承认维度 | `recognition_dimension_v3_20260304.md` | 1298 | ✅ PASS |
| 欲望维度 | `desire_dimension_v3_20260304.md` | 647 | ✅ PASS |
| 权力维度 | `power_dimension_v5_20260304.md` | 1325 | ✅ PASS |
| 本能维度 | `instinct_dimension_v3_20260304.md` | 796 | ✅ PASS |

**总计**: 9047行

---

## Part分配方案

### Part 1: 核心机制清单（Layer 3）
**预估行数**: ~2714行

**包含内容**:
- 所有11个维度的Layer 3（哲学机制层）
- 理论依据、机制公式、验证方法
- "为什么有效"和"为什么失败"的分析

**输出文件**: `workspace/master_prompt/micang/micang_master_prompt_v22_part1.md`

### Part 2: 实现参考库（Layer 2）
**预估行数**: ~3619行

**包含内容**:
- 所有11个维度的Layer 2（实现模式层）
- 对标案例、高强度替代方案、失败案例
- 使用建议和场景适配

**输出文件**: `workspace/master_prompt/micang/micang_master_prompt_v22_part2.md`

### Part 3: 禁止清单（Layer 1）
**预估行数**: ~2714行

**包含内容**:
- 所有11个维度的Layer 1（表层禁止层）
- 禁止复制的具体元素
- 可复用的深层机制

**输出文件**: `workspace/master_prompt/micang/micang_master_prompt_v22_part3.md`

---

## 完备性校验结果

✅ **全部通过** (11/11)

所有维度报告均包含完整的三层结构（Layer 3/2/1）。

---

## 执行步骤

### Task 1: 生成Part 1（核心机制清单）

**执行命令**:
```
Task(
  subagent_type="general-purpose",
  description="整合micang主提示词Part1",
  prompt="读取以下11个维度报告的Layer 3部分，整合为Part 1（核心机制清单）：

维度报告路径（workspace/dimension_analysis/micang/）：
1. neural_dimension_v10_20260304.md (789行)
2. narrative_dimension_v6_20260304.md (677行)
3. style_dimension_v8_20260304.md (799行)
4. rhythm_dimension_v6_20260304.md (733行)
5. emotion_dimension_v3_20260304.md (701行)
6. identity_dimension_v3_20260304.md (651行)
7. drama_dimension_v3_20260304.md (631行)
8. recognition_dimension_v3_20260304.md (1298行)
9. desire_dimension_v3_20260304.md (647行)
10. power_dimension_v5_20260304.md (1325行)
11. instinct_dimension_v3_20260304.md (796行)

任务：
1. 从每个文件中提取Layer 3（哲学机制层）的内容
2. 按维度分类整合
3. 解决机制冲突（如有）
4. 生成融合后的机制清单
5. 保存到 workspace/master_prompt/micang/micang_master_prompt_v22_part1.md

输出格式：
- 按维度分组
- 每个机制包含：理论依据、机制公式、验证方法、为什么有效、为什么失败
- 标注机制优先级和适用场景"
)
```

**预估时间**: 5-8分钟

---

### Task 2: 生成Part 2（实现参考库）

**执行命令**:
```
Task(
  subagent_type="general-purpose",
  description="整合micang主提示词Part2",
  prompt="读取以下11个维度报告的Layer 2部分，整合为Part 2（实现参考库）：

维度报告路径（workspace/dimension_analysis/micang/）：
1. neural_dimension_v10_20260304.md
2. narrative_dimension_v6_20260304.md
3. style_dimension_v8_20260304.md
4. rhythm_dimension_v6_20260304.md
5. emotion_dimension_v3_20260304.md
6. identity_dimension_v3_20260304.md
7. drama_dimension_v3_20260304.md
8. recognition_dimension_v3_20260304.md
9. desire_dimension_v3_20260304.md
10. power_dimension_v5_20260304.md
11. instinct_dimension_v3_20260304.md

任务：
1. 从每个文件中提取Layer 2（实现模式层）的内容
2. 按场景/载体/情节类型分类整合
3. 合并相似的替代方案
4. 标注每个方案的适用条件和强度评分
5. 保存到 workspace/master_prompt/micang/micang_master_prompt_v22_part2.md

输出格式：
- 按实现类型分组（载体实现、场景实现、情节实现等）
- 每个方案包含：对标案例、替代方案、失败案例、使用建议
- 标注强度评分和适用场景"
)
```

**预估时间**: 5-8分钟

---

### Task 3: 生成Part 3（禁止清单）

**执行命令**:
```
Task(
  subagent_type="general-purpose",
  description="整合micang主提示词Part3",
  prompt="读取以下11个维度报告的Layer 1部分，整合为Part 3（禁止清单）：

维度报告路径（workspace/dimension_analysis/micang/）：
1. neural_dimension_v10_20260304.md
2. narrative_dimension_v6_20260304.md
3. style_dimension_v8_20260304.md
4. rhythm_dimension_v6_20260304.md
5. emotion_dimension_v3_20260304.md
6. identity_dimension_v3_20260304.md
7. drama_dimension_v3_20260304.md
8. recognition_dimension_v3_20260304.md
9. desire_dimension_v3_20260304.md
10. power_dimension_v5_20260304.md
11. instinct_dimension_v3_20260304.md

任务：
1. 从每个文件中提取Layer 1（表层禁止层）的内容
2. 去重合并相同的禁止元素
3. 按严重程度分类（致命禁止、严重禁止、一般禁止）
4. 标注每个禁止项的来源维度
5. 保存到 workspace/master_prompt/micang/micang_master_prompt_v22_part3.md

输出格式：
- 按严重程度分组
- 每个禁止项包含：具体元素、禁止原因、来源维度
- 明确标注哪些机制可以复用（不算抄袭）"
)
```

**预估时间**: 5-8分钟

---

### Task 4: 拼接最终文件

**执行命令**:
```bash
cd workspace/master_prompt/micang && \
cat micang_master_prompt_v22_part1.md \
    micang_master_prompt_v22_part2.md \
    micang_master_prompt_v22_part3.md \
    > micang_master_prompt_v22.md
```

**预估时间**: <1分钟

---

### Task 5: 清理临时文件

**执行命令**:
```bash
cd workspace/master_prompt/micang && \
rm -f micang_master_prompt_v22_part1.md \
      micang_master_prompt_v22_part2.md \
      micang_master_prompt_v22_part3.md
```

**预估时间**: <1分钟

---

## 执行方式推荐

### 方式1: 新会话执行（推荐）⭐

**原因**: 总行数9047行 > 6000行，新会话可见进度，便于监控

**操作步骤**:
1. 在新会话中输入：`执行计划 docs/plans/2026-03-04-micang-master-prompt-v22.md`
2. 系统按Task 1→2→3→4→5顺序执行
3. 每个Task完成后报告进度
4. 全部完成后生成最终文件

**预估总时间**: 15-25分钟

---

### 方式2: 当前会话subagent后台执行

**原因**: 如果不想切换会话，可以在当前会话后台执行

**操作步骤**:
1. 并行启动3个后台Task（Task 1/2/3）
2. 等待全部完成
3. 执行Task 4拼接
4. 执行Task 5清理

**预估总时间**: 8-12分钟（并行执行）

**注意**: 后台执行无法实时看到进度，需要等待完成通知

---

### 方式3: 当前会话直接执行（不推荐）

**原因**: 9047行内容会占用大量上下文，可能导致后续操作受限

**操作步骤**:
1. 在当前会话串行执行Task 1→2→3→4→5
2. 每个Task完成后报告进度

**预估总时间**: 15-25分钟

**风险**: 上下文消耗过大，可能影响后续操作

---

## 断点续传支持

如果执行中断，可以从已完成的Part继续：

- **part1存在** → 从Task 2继续
- **part1+part2存在** → 从Task 3继续
- **part1+part2+part3存在** → 执行Task 4（拼接）→ Task 5（清理）

---

## 完成标志

✅ 文件生成成功：`workspace/master_prompt/micang/micang_master_prompt_v22.md`
✅ 临时文件已清理
✅ 文件大小约8000-9000行
✅ 包含完整的Part 1/2/3结构

---

## 下一步

主提示词整合完成后，执行：**生成初稿**

```
生成初稿
```

系统将基于v22主提示词生成micang的导语+前三章。
