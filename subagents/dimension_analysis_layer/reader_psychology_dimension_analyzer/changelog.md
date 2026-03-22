# Reader Psychology Dimension Analyzer Changelog

## v1 (2026-03-21)

**合并创建**：从 attention_flow_dimension_analyzer v1 + neural_dimension_analyzer v1 合并而来

**合并理由**：
- attention_flow（宏观注意力架构）和 neural（微观神经刺激构造）本质上都是"如何控制读者的注意力资源和神经奖励系统"
- 从"情绪净流入始终为正"的核心假说出发，两者是同一问题的两个层面
- 合并后减少维度数量，降低系统复杂度

**合并策略**：
- Layer 3 保持7个机制（与attention_flow相同数量）
  - 机制1：attention_flow M1（注意力捕获）+ neural M3（载体强度）+ neural M4（语义强度）→ 合并为"注意力捕获与刺激投放"
  - 机制2-4：保持attention_flow M2-M4不变
  - 机制5：attention_flow M5（注意力转移）+ neural M5（差异化维持）→ 合并为"注意力转移与差异化维持"
  - 机制6-7：保持attention_flow M6-M7不变
- Layer 2 新增Part B（神经刺激构造规则）
  - B1: 叙事压缩构造规则（原neural M1）
  - B2: 情感压缩构造规则（原neural M2，身体感知映射词）
  - B3: 语义载体构造规则（原neural Layer 2）
  - B4: 语义强度评分规则（原neural M4的评分框架）
- 新增"情绪净流入校验"约束

**被替代的维度**：
- attention_flow_dimension_analyzer → 归档
- neural_dimension_analyzer → 归档

## v2 (2026-03-21)

**触发原因**：彻查发现v1缺少以下标准要求：
1. 反低熵原则（分析读者心理时未强制要求用真实读者口吻）
2. 输出格式模板中的机制占位符缺少"触发时机"字段

**主要变更**：
1. **新增反低熵原则（强制）**：在角色定义的分析原则部分加入"分析读者心理时，必须用真实读者的口吻和反应，禁止用学术化抽象描述"
2. **修复输出格式模板**：每个机制占位符从 `[分析内容]` 改为包含"该作品如何执行"+反低熵说明+"触发时机"两个字段

**对应执行文件**：`.claude/agents/` 下对应文件同步更新
