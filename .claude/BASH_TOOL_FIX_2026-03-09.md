# Bash 工具调用格式修复

**日期**: 2026-03-09
**问题**: Agent 配置中的 Bash 工具调用示例格式错误
**影响**: 导致 agents 在执行时工具调用失败

## 问题根源

在部分 agent 配置文件中，示例代码使用了错误的格式：

**错误格式**：
```bash
bash cat >> file.md << 'EOF'
content
EOF
```

**正确格式**：
```
Bash(
  command="cat >> file.md << 'EOF'\ncontent\nEOF",
  description="Append content to file"
)
```

## 修复的文件

| Agent | 文件路径 | 修复内容 |
|:---|:---|:---|
| comparison-agent | `.claude/agents/comparison-agent.md` | 修复 line 507-533 的 Bash 工具调用示例 |
| novel-generator | `.claude/agents/novel-generator.md` | 修复 line 379-382 的 Bash 工具调用示例 |
| attribution-agent | `.claude/agents/attribution-agent.md` | 修复 line 534-547 的 Bash 工具调用示例 |

## 同步更新

所有修复已同步到 `subagents/` 目录：
- `subagents/iteration_layer/comparison_agent/v5.md`
- `subagents/generation_layer/novel_generator/v4.md`
- `subagents/iteration_layer/attribution_agent/v5.md`

## 验证

修复后，agents 应该能够正确调用 Bash 工具进行文件追加操作。

## 相关文档

- `.claude/TOOL_USAGE_GUIDE.md` - 工具使用指南（正确格式参考）
