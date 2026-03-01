# Changelog - 维特根斯坦语言游戏分析师 & 维度选择器

## v1 (2026-03-01)

- **初始版本**：由 `wittgenstein-analyzer v1` + `dimension-selector v1` 合并而来
- **合并原因**：减少 agent 槽位占用（2→1），消除两个 agent 之间的 YAML 接口传递开销
- **变更内容**：
  - 角色定义合并为"元分析师兼智能路由器"
  - 工作流程改为两阶段一步完成：语言游戏识别 → 维度选择
  - 去掉了 dimension-selector 解析 wittgenstein-analyzer YAML 输出的接口定义
  - 输出格式合并为单个文件：哲学分析报告 + YAML参数（含语言游戏分析 + 维度选择结果）
  - 输出文件名从两个（`wittgenstein_analysis_v{n}_{date}.md` + `dimension_selection_v{n}_{date}.md`）合并为一个（`wittgenstein_dimension_selection_v{n}_{date}.md`）
  - 精简重复内容，总行数从 931 行（462+469）降至 420 行
- **来源文件**：
  - `subagents/meta_analysis_layer/wittgenstein_analyzer/v1.md`
  - `subagents/meta_analysis_layer/dimension_selector/v1.md`
