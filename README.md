# 网文创作迭代工程 Agent 团队系统

一个基于 Claude Code 的模块化、可迭代、可追溯的网文创作AI辅助系统。

## 特点

- **六维DNA分析**：从文风、情节、开篇、角色、节奏、爽点六个维度深度解析对标作品
- **逆向工程提示词**：将分析结果转化为可执行的创作DNA
- **闭环迭代机制**：通过人类反馈+AI对比，精准定位问题并迭代优化
- **版本追溯**：所有产出物都记录生成它的Agent版本，形成完整追溯链

## 系统架构

系统由三层 Agent 组成：

### DNA分析层（6个Agent）
- 文风DNA分析师
- 情节DNA分析师
- 开篇DNA分析师
- 角色DNA分析师
- 节奏DNA分析师
- 情绪DNA分析师

### 生成层（3个Agent）
- 提示词整合师
- 章节生成师
- 完整小说生成师

### 迭代层（3个Agent）
- 对比分析师
- 定责分析师
- 迭代优化师

## 快速开始

1. 克隆本仓库
2. 确保已安装 [Claude Code](https://github.com/anthropics/claude-code)
3. 阅读 [CLAUDE.md](CLAUDE.md) 了解详细的使用说明
4. 执行 `初始化项目` 开始创作

## 文档

- [CLAUDE.md](CLAUDE.md) - 完整的项目说明书和使用指南
- [subagents/](subagents/) - 所有 Agent 的版本化系统提示词
- [.claude/agents/](.claude/agents/) - Claude Code 运行时配置

## 工作流程

1. **初始化项目** - 添加对标作品
2. **执行DNA分析** - 六维度深度分析
3. **整合主提示词** - 生成创作指令
4. **生成初稿** - 创作导语+前三章
5. **对比分析** - AI反馈+人类反馈
6. **迭代优化** - 精准定位问题并优化Agent
7. **归档配置** - 保存成功配置供后续复用

## 技术栈

- Claude Code - AI 辅助工具
- Claude Agent SDK - Agent 框架
- Markdown - 文档格式

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
