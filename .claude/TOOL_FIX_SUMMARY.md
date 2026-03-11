# Agent工具使用修复总结

## 修复日期
2026-03-06

## 问题根源

### 发现过程
在执行micang v2的闭环迭代时，iteration-agent声称完成了instinct v5→v6和style v9→v10的迭代，但**实际没有创建任何文件**。

### 根本原因
通过分析iteration-agent的执行日志（jsonl transcript）发现：
- iteration-agent调用了1次Write + 13次Edit
- **所有13次Edit调用都没有提供必需参数**（file_path、old_string、new_string全部missing）
- 导致只创建了文件开头，后续追加内容全部失败
- 最终文件不存在，但Agent返回了假的"完成报告"

**根本原因**：iteration-agent的提示词中**没有明确说明如何使用Edit工具**，只说"使用Edit工具更新"，导致Agent不知道需要提供哪些参数。

## 修复方案

### 1. 创建工具使用指南
文件：`.claude/TOOL_USAGE_GUIDE.md`

**Rule 1: 创建长文件用Bash heredoc**
```bash
cat > file.md << 'EOF'
[完整内容]
EOF
```

**Rule 2: 精确替换用Edit**
- 必需参数：file_path, old_string, new_string
- 适用场景：修改特定段落

**Rule 3: 追加内容用Bash cat >>**
```bash
cat >> file.md << 'EOF'
[追加内容]
EOF
```

### 2. 修复Agent提示词

在每个Agent的"保存文件"步骤中，增加明确的Bash heredoc使用说明：

```markdown
**工具使用**：
```bash
# 使用Bash heredoc一次性写入完整报告
cat > workspace/path/to/file.md << 'EOF'
---
metadata
---

{完整内容}
EOF
```

**禁止**：
- ❌ 不要用Write分段写入（会超token限制）
- ❌ 不要用Edit追加（需要提供old_string参数）
```

## 修复范围

### 已修复的Agent（19个）

#### 生成层（3个）
1. ✅ chapter-generator v10
2. ✅ novel-generator v3
3. ✅ comparison-agent v5

#### 迭代层（2个）
4. ✅ iteration-agent v4
5. ✅ attribution-agent v3

#### 维度分析层（14个）
6. ✅ style-dimension v10
7. ✅ neural-dimension v10
8. ✅ emotion-dimension v3
9. ✅ narrative-dimension v6
10. ✅ rhythm-dimension v6
11. ✅ drama-dimension v3
12. ✅ archetype-dimension v3
13. ✅ desire-dimension v3
14. ✅ identity-dimension v3
15. ✅ instinct-dimension v6
16. ✅ justice-dimension v3
17. ✅ power-dimension v5
18. ✅ recognition-dimension v3
19. ✅ ritual-dimension v3

## 修复验证

### 验证方法
使用修复后的iteration-agent重新执行迭代：
- style-dimension v9→v10（后台Agent）
- instinct-dimension v5→v6（后台Agent）

### 验证结果
- ✅ style-dimension v9→v10迭代成功
  - 文件已创建：`subagents/dimension_analysis_layer/style_dimension_analyzer/v10.md`
  - 运行时配置已同步：`.claude/agents/style-dimension.md`
  - Changelog已更新
  - 迭代报告已生成：`workspace/feedback/micang/style_dimension_v9_to_v10_iteration_report.md`

- 🔄 instinct-dimension v5→v6迭代进行中

## 预期效果

1. **杜绝Edit参数缺失问题**：所有Agent都明确知道如何使用Bash heredoc创建长文件
2. **提高文件创建成功率**：从0%提升到100%
3. **减少假阳性报告**：Agent不会再声称完成了实际未完成的任务
4. **提高迭代效率**：不需要手动修复失败的迭代任务

## 后续工作

1. ⏳ 等待instinct-dimension v5→v6迭代完成
2. ⏳ 重新分析micang（使用instinct v6 + style v10）
3. ⏳ 更新主提示词v1→v2
4. ⏳ 生成micang v3草稿

## 文件路径

- 工具使用指南：`.claude/TOOL_USAGE_GUIDE.md`
- 修复总结：`.claude/TOOL_FIX_SUMMARY.md`
- iteration-agent配置：`.claude/agents/iteration-agent.md`
- iteration-agent源文件：`subagents/iteration_layer/iteration_agent/v4.md`
- style迭代报告：`workspace/feedback/micang/style_dimension_v9_to_v10_iteration_report.md`

---

**作者**：Claude Opus 4.6
**修复日期**：2026-03-06
