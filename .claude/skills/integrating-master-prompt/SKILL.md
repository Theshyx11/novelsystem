# Skill: 整合主提示词 v7.0

**触发词**: `整合主提示词`

**版本**: v7.0（废弃位置编排表，新增情绪净流入校验）

**重大变更**:
- v4.0: 从"重组分析报告"改为"提取生成规则"
- v5.0: 适配维度分析新规范v3.0（删除Layer 1支持）
- v6.0: 新增 position_map 输入支持（已废弃）
- v7.0: 废弃 position_map/位置编排表（触发时机回归维度分析师layer3）；新增"情绪净流入"校验

**整合器版本**:
- v1.0: 四阶段生成流程（重组分析报告，8416行）（已废弃）
- v2.0: 生成规则提取（提取精华规则，1500行）✨ 推荐

---

## 核心原则

⚠️ **提取生成规则，而非重组分析报告**

**v2.0核心改进**:
- 从维度分析中提取可执行的生成规则
- 严格控制长度在1500行以内
- 核心设定（性别、角色、关系）必须在最前面
- 保留哲学原理（为什么）+ 翻译为可执行规则（怎么做）——禁止只保留结论、丢弃原理

**v5.0核心改进**:
- 适配维度分析新规范v3.0（Layer 1已删除）
- 只读取layer3.md和layer2.md
- 输出结构只包含Layer 3和Layer 2

**v7.0核心改进**:
- 废弃position_map/位置编排表（position-orchestrator已归档）
- 触发时机由维度分析师layer3自带（每个机制含"在哪个位置使用/为什么/缺失后果"）
- 整合器提取规则时一并提取触发时机
- 检查清单新增"情绪净流入"校验

**输出结构**:
```
主提示词文件（1200行以内）:
  第0部分：语言游戏声明（20行）- 类型/核心张力/情绪主轴/禁忌维度
  第1部分：生成规则（1000行）- 必须/如何（含触发时机）

检查清单文件（300行以内，单独输出）:
  {work_id}_checklist_v{n}.md - 机制检查 + 情绪净流入校验
  供 quality-checker agent 生成后调用，不写入主提示词

总长度控制在1500行以内
```

⚠️ **禁止复制旧版本**: 每次整合必须从维度报告重新生成

⚠️ **禁止在主会话读取维度报告**: 所有维度报告的读取必须在subagent中进行

---

## 前置条件

`workspace/dimension_analysis/{work_id}/extracted/` 下有维度报告的层级结构缓存

---

## 维度到阶段的映射表

| 维度 | 第一阶段 | 第二阶段 | 第三阶段 | 第四阶段 |
|:---|:---|:---|:---|:---|
| character（含在narrative中） | ✅ 主要 | - | - | - |
| performance_identity | ✅ 主要 | - | ✅ 次要 | - |
| social_dynamics | ✅ 主要 | ✅ 主要 | - | - |
| desire_instinct | ✅ 次要 | ✅ 主要 | ✅ 主要 | - |
| narrative | - | ✅ 主要 | - | - |
| reader_psychology | - | ✅ 主要 | - | ✅ 次要 |
| rhythm | - | ✅ 主要 | - | ✅ 主要 |
| emotion | - | ✅ 主要 | ✅ 主要 | ✅ 主要 |
| archetypal_resonance | - | ✅ 次要 | - | - |
| style | - | - | ✅ 主要 | ✅ 主要 |

**说明**:
- ✅ 主要：该维度的核心内容属于这个阶段
- ✅ 次要：该维度的部分内容属于这个阶段
- 一个维度可以贡献多个阶段

---

## 操作步骤

### Step 0: 获取基本信息

1. 自动获取 work_id（从上下文推断）
2. 自动获取新版本号 v{n}（扫描现有主提示词，+1）
3. 检查 extracted/ 目录是否存在

### Step 1: 选择整合器版本

**推荐使用v2.0**（生成规则提取）

#### 方案A：使用v2.0整合器（推荐）

```
Task(
  subagent_type="general-purpose",
  max_turns=99,
  description="提取生成规则整合主提示词",
  prompt="你的角色定义在 .claude/agents/master-prompt-integrator-v2.md，请先读取该文件作为你的系统提示词。

然后执行以下任务：

work_id: {work_id}
新版本号: v{n}

核心任务：从维度分析报告中提取生成规则，而不是重组分析报告。

执行步骤：
1. 读取 workspace/dimension_analysis/{work_id}/extracted/ 下所有维度的 layer3.md, layer2.md（注意：v3.0规范已删除layer1.md）
2. 提取第0部分：核心设定（200行）- 必须明确性别、角色、关系、冲突
3. 提取第1部分：生成规则（1000行）- 从Layer 3/2提取必须/如何
4. 单独提取检查清单（300行）- 机制检查，输出为独立文件，不写入主提示词
5. 去重合并，严格控制主提示词总长度在1200行以内
6. 生成主提示词文件：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md
7. 生成检查清单文件：workspace/master_prompt/{work_id}/{work_id}_checklist_v{n}.md（单独文件，不写入主提示词）
8. 生成元数据文件：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}_meta.json

关键要求：
- 第0部分必须在最前面，明确列出性别、角色、关系
- 【机制翻译完整性要求】每条规则必须包含两层：原理层（为什么）+ 规则层（怎么做）。禁止只写规则结论、丢弃哲学原理。示例：不能只写"每章150-300字"，必须写"每章是一个Zeigarnik单元，截点触发未完成感是阅读驱动力，因此上限300字——超过则Zeigarnik效应衰减（原理）；每章字数不超过300字（规则）"
- 严格去重，多个维度提到同一机制只保留一次
- 主提示词总长度必须控制在1200行以内，检查清单单独输出不计入主提示词
- v3.0规范：不再有Layer 1（禁止清单层），只有Layer 3和Layer 2
"
)
```

#### 方案B：使用v1.0整合器（四阶段重组）

```
Task(
  subagent_type="general-purpose",
  max_turns=99,
  description="四阶段整合主提示词",
  prompt="你的角色定义在 .claude/agents/master-prompt-integrator.md，请先读取该文件作为你的系统提示词。

work_id: {work_id}
新版本号: v{n}

按照四阶段生成流程整合主提示词（v1.0方式）。

注意：v3.0规范已删除Layer 1，只读取layer3.md和layer2.md。
"
)
```

### Step 2: 验证输出

检查生成的文件：
1. 主提示词文件是否存在（预期800-1200行）
2. 检查清单文件是否存在（预期100-300行）
3. 元数据文件是否存在

### Step 3: 报告完成

输出整合结果：
```
✅ 主提示词整合完成

版本: v{n}
文件: workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md
行数: {行数}
整合方法: 四阶段生成流程

阶段分布：
- 第一阶段（核心设定）: {行数}行
- 第二阶段（叙事结构）: {行数}行
- 第三阶段（场景构造）: {行数}行
- 第四阶段（语言打磨）: {行数}行
```

---

## 整合规则详解

### 第一阶段：核心设定（WHO + WHY）

**目标**: 让生成器理解"要创作什么样的角色和关系"

**主要来源维度**:
- character（含在narrative中）: 角色设计的完整框架
- performance_identity: 双重自我+欲望辩证+符号秩序+面子/表演崩溃机制
- social_dynamics: 权力关系+承认斗争+正义机制

**次要来源维度**:
- desire_instinct: 欲望流动+禁忌逾越（作为冲突来源）

**提取原则**:
- 从narrative维度的角色部分提取完整的角色设计框架
- 从其他维度提取"角色相关"的机制（如表演-认同、社会动力学）
- 整合成完整的"核心设定"指令

**输出结构**:
```markdown
# 第一阶段：核心设定（WHO + WHY）

## Layer 3: 哲学机制层
### 角色设计机制
[从character/identity提取]

### 关系设计机制
[从performance_identity/social_dynamics提取]

### 冲突设计机制
[从social_dynamics/desire_instinct提取]

## Layer 2: 实现模式层
### 角色设计方法
[从character/performance_identity提取]

### 关系设计方法
[从performance_identity/social_dynamics提取]

### 冲突设计方法
[从social_dynamics/desire_instinct提取]
```

### 第二阶段：叙事结构（WHAT + WHEN）

**目标**: 让生成器理解"要讲什么样的故事"

**主要来源维度**:
- narrative: 叙事结构的完整框架
- reader_psychology: 注意力捕获与神经奖励机制（开局抓取注意力）
- desire_instinct: 欲望流动+本能激活机制（开局抓取注意力）
- rhythm: 节奏控制机制（冲突升级）
- emotion: 情感调动机制（冲突升级）

**次要来源维度**:
- social_dynamics: 权力反转+承认恢复+正义恢复（作为转折/高潮）
- archetypal_resonance: 原型共鸣+阈限转化（作为结构）

**提取原则**:
- 从narrative维度提取完整的叙事结构框架
- 从reader_psychology提取"开局设计"的注意力捕获机制
- 从desire_instinct提取"欲望流动"和"本能激活"机制
- 从rhythm/emotion提取"冲突升级"的机制
- 从social_dynamics提取"转折高潮"的机制

**输出结构**:
```markdown
# 第二阶段：叙事结构（WHAT + WHEN）

## Layer 3: 哲学机制层
### 开局设计机制
[从narrative/reader_psychology/desire_instinct提取]

### 冲突升级机制
[从narrative/rhythm/emotion提取]

### 转折高潮机制
[从narrative/social_dynamics提取]

## Layer 2: 实现模式层
### 开局设计方法
[从narrative/reader_psychology/desire_instinct提取]

### 冲突升级方法
[从narrative/rhythm/emotion提取]

### 转折高潮方法
[从narrative/social_dynamics提取]
```

### 第三阶段：场景构造（HOW）

**目标**: 让生成器理解"如何写具体场景"

**主要来源维度**:
- style: 对话设计（语言游戏）
- emotion: 心理刻画（情感认知）
- desire_instinct: 心理刻画（欲望流动+感官呈现+本能激活）

**次要来源维度**:
- performance_identity: 对话设计（前后台表演）+ 心理刻画（身份认同+欲望辩证）
- rhythm: 动作设计（节奏控制）

**提取原则**:
- 从style/performance_identity提取"对话设计"的机制
- 从desire_instinct/rhythm提取"动作设计"的机制
- 从emotion/desire_instinct/performance_identity提取"心理刻画"的机制

**输出结构**:
```markdown
# 第三阶段：场景构造（HOW）

## Layer 3: 哲学机制层
### 对话设计机制
[从style/performance_identity提取]

### 动作设计机制
[从desire_instinct/rhythm提取]

### 心理刻画机制
[从emotion/desire_instinct/performance_identity提取]

## Layer 2: 实现模式层
### 对话设计方法
[从style/performance_identity提取]

### 动作设计方法
[从desire_instinct/rhythm提取]

### 心理刻画方法
[从emotion/desire_instinct/performance_identity提取]
```

### 第四阶段：语言打磨（STYLE）

**目标**: 让生成器理解"如何打磨语言"

**主要来源维度**:
- style: 风格控制（语言游戏）
- rhythm: 节奏控制（时间体验）
- emotion: 情感调动（情感认知）

**次要来源维度**:
- reader_psychology: 神经奖励（注意力与多巴胺机制）

**提取原则**:
- 从style提取"风格控制"的机制
- 从rhythm提取"节奏控制"的机制
- 从emotion提取"情感调动"的机制
- 从reader_psychology提取"神经奖励"的机制

**输出结构**:
```markdown
# 第四阶段：语言打磨（STYLE）

## Layer 3: 哲学机制层
### 风格控制机制
[从style/reader_psychology提取]

### 节奏控制机制
[从rhythm提取]

### 情感调动机制
[从emotion提取]

## Layer 2: 实现模式层
### 风格控制方法
[从style/reader_psychology提取]

### 节奏控制方法
[从rhythm提取]

### 情感调动方法
[从emotion提取]
```

---

## 注意事项

1. **避免重复**: 如果多个维度提到同一个机制，只保留一次（在最相关的阶段）
2. **保持完整**: 不要丢失任何维度的核心内容
3. **主题聚焦**: 每个阶段的内容要高度相关，不要混入无关内容
4. **层级清晰**: 每个阶段都要有完整的Layer 3/2结构（v3.0规范已删除Layer 1）

---

## character维度的定位

在新方案下，character维度：
- 保留，作为"第一阶段：核心设定"的主要来源
- 它不是独立维度，而是"角色主题的整合器"
- 其他维度的角色相关内容也会被整合到第一阶段

---

## 预期效果

- 主提示词长度：800-1200行
- 检查清单：100-300行（独立文件，供 quality-checker 调用）
- 信息密度：更高（每个阶段都是高度相关的内容）
- 生成质量：更好（生成器生成时只读主提示词，不被检查清单干扰）
