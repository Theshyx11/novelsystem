# 分批整合方案设计

**日期**: 2026-02-28
**问题**: meta-integrator 读取12份维度报告（共9088行）导致上下文溢出
**方案**: 分批读取 + 增量整合（方案B）

## 问题分析

### 根因
- 12份维度报告总计 9088 行
- subagent 上下文限制约 100k tokens
- 报告 + meta_integrator 提示词 + 输出空间 > 上下文限制
- 导致 "Prompt is too long" 错误

### 报告行数统计

| 报告 | 行数 |
|:---|:---|
| style_dimension_v4 | 1421 |
| instinct_dimension_v1 | 1355 |
| rhythm_dimension_v4 | 952 |
| narrative_dimension_v3 | 886 |
| power_dimension_v3 | 708 |
| desire_dimension_v1 | 679 |
| emotion_dimension_v1 | 678 |
| recognition_dimension_v1 | 676 |
| drama_dimension_v1 | 658 |
| justice_dimension_v1 | 600 |
| neural_dimension_v6 | 444 |
| identity_dimension_v1 | 31 |
| **总计** | **9088** |

## 方案设计

### 分批策略

将12份报告分成3批，每批约3000行：

| 批次 | 报告 | 行数 | 内容重点 |
|:---|:---|:---|:---|
| Batch 1 | style_v4 + instinct_v1 | ~2776 | 风格规则 + 本能激活 |
| Batch 2 | rhythm_v4 + narrative_v3 + power_v3 | ~2546 | 节奏控制 + 叙事结构 + 权力关系 |
| Batch 3 | emotion_v1 + recognition_v1 + drama_v1 + desire_v1 + justice_v1 + neural_v6 + identity_v1 | ~3766 | 情感/承认/戏剧/欲望/正义/神经/身份 |

### 整合流程

```
Step 1: Batch 1 → 中间产物1（规则摘要）
Step 2: Batch 2 → 中间产物2（规则摘要）
Step 3: Batch 3 → 中间产物3（规则摘要）
Step 4: 最终整合（读取3份中间产物 → 冲突解决 → 主提示词）
```

### 中间产物格式

每批输出一份精简的"规则摘要"，只包含：

```markdown
# 维度规则摘要 - Batch N

## 禁止行为
- ...

## 必须行为
- ...

## 量化参数
| 参数 | 值 | 来源 |
|:---|:---|:---|

## 蓝图素材
### 导语蓝图素材
- ...

### 章节蓝图素材
- ...
```

### 预期效果

- 每份中间产物：500-700 行
- 3份中间产物总计：1500-2100 行
- 最终整合时上下文：中间产物 + meta_integrator 提示词 ≈ 2500 行
- 不会溢出

## 实现细节

### Step 1-3: 批次提取

使用 `general-purpose` agent，prompt 模板：

```
读取以下维度报告：
- workspace/dimension_analysis/micang/{报告1}
- workspace/dimension_analysis/micang/{报告2}
...

提取以下内容：
1. 禁止行为（所有"禁止"/"不能"/"不要"类规则）
2. 必须行为（所有"必须"/"应该"/"要"类规则）
3. 量化参数（所有数值型参数，如密度、比例、字数限制）
4. 蓝图素材（用于生成结构蓝图的素材，如节拍、峰值、转折点）

输出到：workspace/dimension_analysis/micang/batch{N}_summary.md
```

### Step 4: 最终整合

使用 `general-purpose` agent + meta_integrator v11.2 提示词：

```
读取 subagents/generation_layer/meta_integrator/v11.2.md 作为系统提示词。

读取以下中间产物：
- workspace/dimension_analysis/micang/batch1_summary.md
- workspace/dimension_analysis/micang/batch2_summary.md
- workspace/dimension_analysis/micang/batch3_summary.md

执行冲突解决，生成主提示词 Part 1/2/3。
```

## 后续优化

如果方案B验证成功，可考虑：
1. 将分批逻辑固化到 CLAUDE.md Skill 3
2. 或实现方案D（精简维度报告输出格式），从源头解决问题
