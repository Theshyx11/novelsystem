# 迭代层Agent重构变更说明（v5/v3系列）

## 概述

本文档说明迭代层3个agent的重构变更，配合哲学机制架构重构计划。

---

## 1. comparison-agent v4→v5

### 版本信息
- 版本：v5
- 创建日期：2026-03-04
- 基于版本：v4
- 变更类型：功能增强

### 核心变更

#### 变更1：增加机制执行度对比

**修改前（v4）**：对比生成内容与对标作品的表层特征
**修改后（v5）**：对比生成内容的机制执行度

**新增内容**：
```yaml
机制执行度对比:
  1. 压缩爆炸机制执行度
     - 生成内容的压缩比：{N}%
     - 对标作品的压缩比：{N}%
     - 执行度：{通过/失败}

  2. 载体因果链机制执行度
     - 生成内容的唯一性：{N}%
     - 对标作品的唯一性：{N}%
     - 执行度：{通过/失败}

  3. 场景时间维度机制执行度
     - 生成内容的适配性：{N}分
     - 对标作品的适配性：{N}分
     - 执行度：{通过/失败}

  4. 其他核心机制执行度
     - {机制名称}：{执行度}
```

**理由**：从"对比表层特征"升级为"对比机制执行度"，精准定位问题

#### 变更2：增加机制失效诊断

**新增内容**：
```yaml
机制失效诊断:
  如果机制执行度 < 80%:
    - 失效原因：{具体原因}
    - 失效位置：{文件位置}
    - 预期效果：{应该是什么}
    - 实际效果：{实际是什么}
    - 修复建议：{从Part 2选择替代方案}
```

### 使用方式

```python
Task(
  subagent_type="comparison-agent",
  description="对比分析{work_id}机制执行度",
  prompt="""
对比 {work_id} 的草稿与对标作品，重点对比机制执行度。

输入文件:
- 草稿：workspace/drafts/{work_id}/{work_id}_draft_v{n}.md
- 对标作品：workspace/reference_works/{对标作品文件}
- 主提示词：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md

对比内容:
1. 读取主提示词的 Part 1（核心机制清单）
2. 对比草稿与对标作品的机制执行度
3. 识别机制失效的位置和原因
4. 生成机制执行度对比报告

输出文件：workspace/feedback/{work_id}/{work_id}_draft_v{n}_comparison_v5.md
"""
)
```

---

## 2. attribution-agent v2.3→v3

### 版本信息
- 版本：v3
- 创建日期：2026-03-04
- 基于版本：v2.3
- 变更类型：简化+功能增强

### 核心变更

#### 变更1：简化分析步骤

**修改前（v2.3）**：分析步骤过多（Step 1→1.5→1.8→2.0→2→3→4→5），导致agent把所有turns花在分析上，没有剩余turns执行Write操作

**修改后（v3）**：简化为4步
```yaml
Step 1: 读取反馈和对比报告
Step 2: 识别机制失效（从comparison-agent v5的报告中提取）
Step 3: 定责分析（基于机制执行度）
Step 4: 输出定责报告
```

**理由**：解决v2.3的"声称已保存但实际没有调用Write工具"问题

#### 变更2：增加机制定责逻辑

**新增内容**：
```yaml
机制定责逻辑:
  如果机制执行度 < 80%:
    判断问题类型:
      - 理解错误：Agent理解了机制但理解错了
        → 责任：维度分析师（Layer 3机制说明不清晰）
        → 改进方向：增强机制说明

      - 选择错误：Agent理解了机制但选择了错误的实现
        → 责任：chapter-generator（未执行自检或自检失败）
        → 改进方向：增强自检机制

      - 方案缺失：Agent理解了机制但没有合适的实现方案
        → 责任：维度分析师（Layer 2替代方案不足）
        → 改进方向：增加替代方案

      - 案例不足：Agent不知道某方案会失败
        → 责任：维度分析师（Layer 2失败案例不足）
        → 改进方向：增加失败案例
```

**理由**：从"基于反馈定责"升级为"基于机制执行度定责"

#### 变更3：输出格式简化

**修改前（v2.3）**：复杂的18维度哲学分析
**修改后（v3）**：简化为机制定责表

```yaml
定责报告格式:
  ## 机制失效汇总
  | 机制名称 | 执行度 | 失效原因 | 责任Agent | 责任比例 |
  |:---|:---|:---|:---|:---|
  | 压缩爆炸机制 | 40% | 载体选择错误 | chapter-generator | 70% |
  | 载体因果链机制 | 45% | 唯一性不足 | instinct-dimension | 30% |

  ## 迭代建议
  1. 优先级P0：迭代 chapter-generator v10→v11
     - 改进方向：增强自检机制
     - 具体修改：{具体建议}

  2. 优先级P1：迭代 instinct-dimension v3→v4
     - 改进方向：增加替代方案
     - 具体修改：{具体建议}
```

### 使用方式

```python
Task(
  subagent_type="attribution-agent",
  description="定责分析{work_id}",
  prompt="""
根据机制执行度对比报告，定位责任Agent。

输入文件:
- 对比报告：workspace/feedback/{work_id}/{work_id}_draft_v{n}_comparison_v5.md
- 人类反馈：workspace/feedback/{work_id}/{work_id}_draft_v{n}_feedback.md

分析逻辑:
1. 读取对比报告中的机制失效信息
2. 判断问题类型（理解错误/选择错误/方案缺失/案例不足）
3. 定位责任Agent和责任比例
4. 生成迭代建议

输出文件：workspace/feedback/{work_id}/{work_id}_v{n}_attribution_v3.md
"""
)
```

---

## 3. iteration-agent v2→v3

### 版本信息
- 版本：v3
- 创建日期：2026-03-04
- 基于版本：v2
- 变更类型：功能增强

### 核心变更

#### 变更1：增加机制迭代模式

**修改前（v2）**：基于反馈修改Agent提示词（增加规则、调整参数）

**修改后（v3）**：基于机制执行度修改Agent提示词

**新增内容**：
```yaml
机制迭代模式:
  如果问题类型 == "理解错误":
    → 增强 Layer 3 机制说明
    → 增加机制公式的详细解释
    → 增加"为什么有效/失败"的案例

  如果问题类型 == "选择错误":
    → 增强自检机制
    → 增加验证失败处理逻辑
    → 增加重试机制

  如果问题类型 == "方案缺失":
    → 增加 Layer 2 替代方案
    → 提供更多实现选择
    → 覆盖更多场景

  如果问题类型 == "案例不足":
    → 增加 Layer 2 失败案例
    → 标注"为什么失败"
    → 提供避免陷阱的建议
```

**理由**：从"盲目修改"升级为"针对性迭代"

#### 变更2：保留80%原则

**新增约束**：
```yaml
迭代约束:
  - 保留80%现有内容（理论基础、分析框架、验证方法）
  - 只修改20%问题部分（输出格式、验证逻辑、替代方案）
  - 不删除任何理论内容
  - 版本号递增（如v3→v4）
```

**理由**：避免破坏性变更，保持理论完整性

#### 变更3：双重同步机制

**强制要求**：
```yaml
迭代完成后必须执行:
  1. 创建新版本：subagents/{layer}/{agent_name}/v{n}.md
  2. 同步到运行时：cp subagents/{layer}/{agent_name}/v{n}.md .claude/agents/{agent_name}.md
  3. 更新changelog：subagents/{layer}/{agent_name}/changelog.md
```

**理由**：确保设计文档和可执行Agent保持同步

### 使用方式

```python
Task(
  subagent_type="iteration-agent",
  description="迭代优化{agent_name}",
  prompt="""
根据定责报告优化 {agent_name}。

输入文件:
- 定责报告：workspace/feedback/{work_id}/{work_id}_v{n}_attribution_v3.md
- 原Agent提示词：subagents/{layer}/{agent_name}/v{current}.md

迭代逻辑:
1. 读取定责报告中的问题类型和改进方向
2. 根据问题类型选择迭代模式（理解错误/选择错误/方案缺失/案例不足）
3. 保留80%现有内容，只修改20%问题部分
4. 生成新版本提示词
5. 双重同步（subagents/ + .claude/agents/）
6. 更新changelog

输出文件:
- subagents/{layer}/{agent_name}/v{new}.md
- .claude/agents/{agent_name}.md（同步）
- subagents/{layer}/{agent_name}/changelog.md（更新）
"""
)
```

---

## 实施说明

### 文件更新

由于这3个agent的变更相对简单（主要是增加机制相关的逻辑），建议：

1. **comparison-agent v5**：
   - 在现有v4基础上增加"机制执行度对比"章节
   - 在对比逻辑中增加"读取Part 1机制清单"步骤
   - 在输出格式中增加"机制执行度表"

2. **attribution-agent v3**：
   - 简化分析步骤（从8步简化为4步）
   - 增加"机制定责逻辑"章节
   - 简化输出格式（从18维度简化为机制定责表）

3. **iteration-agent v3**：
   - 增加"机制迭代模式"章节
   - 增加"80/20原则"约束
   - 强化"双重同步机制"要求

### 测试验证

迭代层重构完成后，建议测试完整迭代流程：

```
生成草稿（chapter-generator v10）
  ↓
对比分析（comparison-agent v5）→ 机制执行度对比报告
  ↓
定责分析（attribution-agent v3）→ 机制定责报告
  ↓
迭代优化（iteration-agent v3）→ 新版本Agent提示词
  ↓
重新生成（使用新版本Agent）
```

---

## 预期效果

**迭代层重构后**：
- 对比分析：从"表层特征对比"升级为"机制执行度对比"
- 定责分析：从"基于反馈定责"升级为"基于机制执行度定责"
- 迭代优化：从"盲目修改"升级为"针对性迭代"

**整体效果**：
- 迭代精准度：从"猜测问题"升级为"精准定位"
- 迭代效率：从"多次试错"升级为"一次命中"
- 迭代质量：从"局部修补"升级为"系统优化"

---

**文件路径**：`.claude/agents/ITERATION_LAYER_V5_V3_CHANGES.md`
**创建日期**：2026-03-04
**适用版本**：comparison-agent v5, attribution-agent v3, iteration-agent v3
