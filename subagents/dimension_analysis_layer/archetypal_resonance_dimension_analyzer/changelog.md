# Archetypal Resonance Dimension Analyzer Changelog

## v1 (2026-03-21)

**合并创建**：从 archetype_dimension_analyzer v1 + myth_dimension_analyzer v1 + ritual_dimension_analyzer v1 合并而来

**合并理由**：
- archetype（荣格原型）、myth（埃利亚德神圣+坎贝尔英雄之旅）、ritual（特纳仪式过程）本质上都是"如何激活读者集体无意识中的原型记忆"
- 三者的哲学基础高度互补：荣格提供原型理论，坎贝尔提供叙事结构，特纳提供转化过程，埃利亚德提供神圣体验
- 合并后从13个分析维度精简为5个机制，减少冗余

**合并策略**：
- Layer 3 从13个分析维度→5个机制：
  - 机制1：原型激活（from archetype 原型识别+集体共鸣+原型吸引力）
  - 机制2：阴影整合（from archetype 阴影分析+个性化过程）
  - 机制3：英雄旅程（from archetype 英雄原型 + myth 英雄之旅+永恒回归）
  - 机制4：阈限转化（from ritual 阈限机制+仪式转化 + myth 神圣时刻+超越性体验）
  - 机制5：社会剧（from ritual 社会剧+交融 + myth 神话功能）
- Layer 2 分为3个Part：
  - Part A: 原型构造规则（原型选择/阴影塑造/旅程压缩）
  - Part B: 仪式转化构造规则（阈限空间/社会剧/交融体验）
  - Part C: 分析步骤

**被替代的维度**：
- archetype_dimension_analyzer → 归档
- myth_dimension_analyzer → 归档
- ritual_dimension_analyzer → 归档

## v2 (2026-03-21)

**触发原因**：彻查发现v1缺少以下标准要求：
1. 反低熵原则（分析读者心理时未强制要求用真实读者口吻）
2. 输出格式模板中的机制占位符缺少"触发时机"字段

**主要变更**：
1. **新增反低熵原则（强制）**：在角色定义的分析原则部分加入"分析读者心理时，必须用真实读者的口吻和反应，禁止用学术化抽象描述"
2. **修复输出格式模板**：每个机制占位符从 `[分析内容]` 改为包含"该作品如何执行"+反低熵说明+"触发时机"两个字段

**对应执行文件**：`.claude/agents/` 下对应文件同步更新
