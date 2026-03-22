# 主提示词整合重构与character维度定位

**日期**: 2026-03-18
**类型**: 架构重构
**关键词**: 主提示词整合、四阶段生成流程、character维度、奥卡姆剃刀

---

## 背景

在扫描所有维度时，发现character维度虽然新增后效果好，但其内容理论上被其他维度覆盖（identity/power/emotion等）。这引发了一个关键问题：**为什么character维度有效？**

## 核心发现

### 问题诊断

**character维度为什么有效？**
- ❌ 不是因为它提供了独特分析
- ✅ 而是因为它在主提示词最前面，给了生成器完整的"角色设计"指令
- 其他维度的角色相关内容分散在6728行中，被稀释了

**真正的问题**：
- 当前整合方式：按"分析维度"顺序拼接（19个维度依次排列）
- 应该的方式：按"生成流程"组织（创作的自然顺序）

### 当前整合方式的三大缺陷

1. **信息分散**：同一个维度的内容被拆成3个部分（Layer 3/2/1），相隔几千行
2. **优先级错误**：character因为在最前面获得最高优先级（这就是为什么它有效）
3. **组织逻辑错误**：按"分析视角"组织，而非"生成流程"组织

## 解决方案

### 新的整合方式：四阶段生成流程

```
第一阶段：核心设定（WHO + WHY）
├─ 角色设计（character/identity/power）
├─ 关系设计（power/recognition/drama）
└─ 冲突设计（narrative/justice/desire）

第二阶段：叙事结构（WHAT + WHEN）
├─ 开局设计（narrative/neural/instinct）
├─ 冲突升级（narrative/rhythm/emotion）
└─ 转折高潮（narrative/recognition/justice）

第三阶段：场景构造（HOW）
├─ 对话设计（style/drama/emotion）
├─ 动作设计（instinct/rhythm/neural）
└─ 心理刻画（emotion/identity/desire）

第四阶段：语言打磨（STYLE）
├─ 风格控制（style/neural）
├─ 节奏控制（rhythm/emotion）
└─ 情感调动（emotion/neural）
```

每个阶段保持三层结构：
- Layer 3：为什么有效（机制）
- Layer 2：如何实现（方法）
- Layer 1：不能做什么（禁止）

### character维度的新定位

- **保留**，作为"第一阶段：核心设定"的主要来源
- 它不是独立维度，而是"角色主题的整合器"
- 其他维度的角色相关内容也会被整合到第一阶段

## 实施步骤

### 1. 创建新工具

**iterate-dimension skill**：
- 维度迭代方法论
- 通过苏格拉底式对话，将维度从"现象记录"升级为"第一性原理分析"
- 四层剥离框架：表象→功能→机制→原理

**master-prompt-integrator agent**：
- 专门的四阶段整合器
- 从19个维度中提取内容并按生成流程重组
- 避免重复和冗余

### 2. 更新整合流程

**旧流程**：
```
维度1 Layer 3 + 维度2 Layer 3 + ... + 维度19 Layer 3
+ 维度1 Layer 2 + 维度2 Layer 2 + ... + 维度19 Layer 2
+ 维度1 Layer 1 + 维度2 Layer 1 + ... + 维度19 Layer 1
```

**新流程**：
```
第一阶段（核心设定）：
  Layer 3: 从character/identity/power/recognition/drama提取
  Layer 2: 从character/identity/power/recognition/drama提取
  Layer 1: 整合所有相关维度的禁止清单

第二阶段（叙事结构）：
  Layer 3: 从narrative/neural/instinct/rhythm/emotion提取
  Layer 2: 从narrative/neural/instinct/rhythm/emotion提取
  Layer 1: 整合所有相关维度的禁止清单

第三阶段（场景构造）：
  Layer 3: 从style/drama/emotion/desire提取
  Layer 2: 从style/drama/emotion/desire提取
  Layer 1: 整合所有相关维度的禁止清单

第四阶段（语言打磨）：
  Layer 3: 从style/rhythm/emotion/neural提取
  Layer 2: 从style/rhythm/emotion/neural提取
  Layer 1: 整合所有相关维度的禁止清单
```

### 3. 清理agent槽位

- 归档 `test-custom-agent.md`
- 移走 `ITERATION_LAYER_V5_V3_CHANGES.md`（文档，不是agent）
- 当前22个agent（在24上限内）

## 测试结果

### siyang项目测试

**主提示词v15**：
- 文件大小：309KB，8416行
- 整合方法：四阶段生成流程
- 整合维度：15个

**生成效果（v17初稿）**：
- 导语：约280字
- 第一章：约1450字
- 第二章：约1480字
- 第三章：约1420字
- 总计：约4630字

**核心改进**：
1. 角色设计更清晰：买卖关系+契约控制+权力博弈
2. 机制应用更系统：双胞胎对比+性本能克制化
3. 反AI味更彻底：口语化+具体动作+对话多样化

## 关键洞察

### 1. 维度设计 vs 主提示词整合

- 维度分析是"分析视角"（从不同角度看同一个作品）
- 主提示词是"生成指令"（告诉生成器如何创作）
- 两者的组织逻辑不同

### 2. character维度的真正价值

- 不是提供独特的分析视角
- 而是提供"角色设定"的完整图景
- 它是一个"整合器"，而不是"分析器"

### 3. 奥卡姆剃刀的正确应用

- 不是简单地删除"重复"的维度
- 而是优化信息的组织方式
- character维度保留，但重新定位为"整合器"

## 后续工作

### 短期

1. 用v15主提示词生成更多初稿，验证效果
2. 对比v14和v15的生成质量
3. 根据反馈调整四阶段映射表

### 中期

1. 迭代其他需要升级的维度（archetype/drama/identity等）
2. 优化维度到阶段的映射关系
3. 开发自动化整合脚本

### 长期

1. 探索是否需要其他"主题整合器"（如narrative-integrator）
2. 研究生成器对不同组织方式的响应差异
3. 建立整合方式的评估标准

## 相关文件

- `.claude/skills/integrating-master-prompt/SKILL.md` - v3.0整合流程
- `.claude/agents/master-prompt-integrator.md` - 四阶段整合器
- `.claude/skills/iterate-dimension/SKILL.md` - 维度迭代方法论
- `workspace/master_prompt/siyang/siyang_master_prompt_v15.md` - 测试结果
- `workspace/drafts/siyang/siyang_draft_v17_20260318.md` - 生成效果

## 经验教训

1. **不要被表象迷惑**：character维度有效不是因为它独特，而是因为整合方式有问题
2. **从第一性原理出发**：生成器需要的是"生成指令"，而不是"分析报告"
3. **组织方式比内容更重要**：同样的内容，不同的组织方式，效果天差地别
4. **保持批判性思考**：当发现"多余"的维度时，先问"为什么它有效"，而不是直接删除
