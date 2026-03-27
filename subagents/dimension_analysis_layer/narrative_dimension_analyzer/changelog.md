# 叙事-角色维度分析师 版本变更记录

## v3 (2026-03-27)

### 同步说明
从 `.claude/agents/narrative-dimension.md` 同步，补建 active subagents 设计文档。

### 核心变更（相对旧命名体系 archive/v12）
- 合并原 narrative + character 两个维度为一个 agent
- 新增 Part B 角色设计机制（机制7-10）
- 新增机制11：章节间省略驱动机制（热奈特省略理论 + Loewenstein信息缺口理论）
- 为全部11个机制补充触发时机字段（位置/原理/缺失后果）
- 每个 Layer 2 机制新增"读者触发验证"字段
- 完全符合 v3.0 规范（两层架构，无 Layer 1）

### 版本说明
- v3.0 对应旧命名体系的 v12+（新命名体系从 v3 开始，与旧 archive 版本号不连续）
