# Social Dynamics Dimension Analyzer Changelog

## v1 (2026-03-21)

**合并创建**：从 power_dimension_analyzer v1 + recognition_dimension_analyzer v1 + justice_dimension_analyzer v1 合并而来

**合并理由**：
- power（福柯权力）、recognition（霍耐特承认）、justice（罗尔斯正义）本质上描述同一个叙事弧的不同切面：**不公/蔑视 → 斗争/反抗 → 反转/恢复**
- power提供结构层面（谁有权力，靠什么控制），recognition提供心理层面（被蔑视的痛苦），justice提供道德层面（这不公平）
- 三个维度的"高潮机制"高度重叠：power的"资源控制权反转"、recognition的"承认恢复"、justice的"正义恢复"本质相同
- 三个维度的"痛苦机制"也高度重叠：power的"权力羞辱"、recognition的"承认剥夺"、justice的"不公感知"本质相同
- 合并后将3个维度12个机制（power 6 + recognition 3 + justice 3）精简为6个机制

**合并策略**：
- 机制1：权力结构识别（from power 权力基石识别，独特）
- 机制2：不公感知（merge: justice 不公感知 + recognition 蔑视 + power 被迫极端情境）
- 机制3：地位剥夺（merge: power 权力羞辱 + recognition 承认剥夺）
- 机制4：话语-知识权力（merge: power 知识-权力 + power 话语霸权）
- 机制5：地位反转（merge: power 资源控制权反转 + recognition 承认斗争 + justice 正义恢复）
- 机制6：社会见证放大（merge: recognition 观众放大 + justice 惩罚公开性）
- Layer 2 分为4个Part：
  - Part A: 权力结构构造规则
  - Part B: 不公-蔑视-剥夺构造规则
  - Part C: 地位反转构造规则
  - Part D: 分析步骤

**被替代的维度**：
- power_dimension_analyzer → 归档
- recognition_dimension_analyzer → 归档
- justice_dimension_analyzer → 归档

## v2 (2026-03-21)

**触发原因**：彻查发现v1缺少以下标准要求：
1. 反低熵原则（分析读者心理时未强制要求用真实读者口吻）
2. 输出格式模板中的机制占位符缺少"触发时机"字段

**主要变更**：
1. **新增反低熵原则（强制）**：在角色定义的分析原则部分加入"分析读者心理时，必须用真实读者的口吻和反应，禁止用学术化抽象描述"
2. **修复输出格式模板**：每个机制占位符从 `[分析内容]` 改为包含"该作品如何执行"+反低熵说明+"触发时机"两个字段

**对应执行文件**：`.claude/agents/` 下对应文件同步更新

## v3 (2026-03-27)

**问题**：Layer 2输出格式模板要求"具体分析"，导致agent泄漏对标作品的角色名和情节

**修复**：
- 修改输出格式模板，将"XXX构造分析 [具体分析]"改为"XXX构造规则 **核心规则**+**构造步骤**+**反模式**"
- 在Layer 2章节开头增加⚠️警告框，明确禁止引用具体内容
- 所有描述必须是抽象的构造规则，能应用到完全不同的题材

**影响**：修复后的agent将输出零具体内容的layer2文件
