# 质检师 版本变更记录

## v1 (2026-03-27)

### 初始版本
从 `.claude/agents/quality-checker.md` 同步，补建 subagents 设计文档。

### 核心功能
- 定点修复，不重新生成整段
- 读取检查清单文件，逐项验证生成内容
- 输出验证报告（通过数/总条数 + 修复说明）
- chapter-generator 生成完成后自动调用
