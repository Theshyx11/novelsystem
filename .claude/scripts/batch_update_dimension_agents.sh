#!/bin/bash

# 批量修改19个维度分析agent的脚本
# 为每个维度添加"输出要求"章节

# 19个维度列表（neural已手动完成，这里处理剩余18个）
dimensions=(
  "narrative" "style" "rhythm" "emotion"
  "power" "recognition" "identity" "justice" "drama"
  "desire" "archetype" "ritual" "instinct"
  "space" "time" "body" "game" "myth"
)

# 输出要求模板（通用版本，{dimension}会被替换）
read -r -d '' OUTPUT_REQUIREMENTS << 'EOF'
---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：`workspace/dimension_analysis/{work_id}/DIMENSION_dimension_v{n}_{date}.md`

### 2. 自动提取Layer（层级结构）

**创建目录**：
```bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/DIMENSION/v{n}/
```

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 `layer3.md`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 `layer2.md`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 `layer1.md`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

### 3. 验证输出

确认以下文件都已生成：
- `workspace/dimension_analysis/{work_id}/extracted/DIMENSION/v{n}/layer3.md`
- `workspace/dimension_analysis/{work_id}/extracted/DIMENSION/v{n}/layer2.md`
- `workspace/dimension_analysis/{work_id}/extracted/DIMENSION/v{n}/layer1.md`

如果任何文件缺失，报告错误并停止。

### 4. 输出结构示例

```
workspace/dimension_analysis/micang/
├── DIMENSION_dimension_v{n}_{date}.md  # 完整报告
└── extracted/
    └── DIMENSION/
        └── v{n}/
            ├── layer3.md  # Layer 3: 哲学机制层
            ├── layer2.md  # Layer 2: 实现模式层
            └── layer1.md  # Layer 1: 禁止清单层
```

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- `## Layer 3: 哲学机制层`
- `## Layer 2: 实现模式层`
- `## Layer 1: 禁止清单层`

如果标题格式不同，提取将失败。

---

## 元数据
EOF

echo "开始批量修改维度agent..."
echo "总计：${#dimensions[@]} 个维度"
echo ""

success_count=0
fail_count=0

for dim in "${dimensions[@]}"; do
  echo "处理维度：$dim"

  # 替换模板中的DIMENSION占位符
  content="${OUTPUT_REQUIREMENTS//DIMENSION/$dim}"

  # 1. 修改subagent版本文件
  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  if [ -d "$subagent_dir" ]; then
    # 找到最新版本
    latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
    if [ -n "$latest_version" ]; then
      echo "  修改：$latest_version"

      # 检查是否已经包含"输出要求"章节
      if grep -q "## 输出要求（新增）" "$latest_version"; then
        echo "  ⚠️  已存在输出要求章节，跳过"
      else
        # 在"## 元数据"之前插入
        # 使用临时文件
        temp_file=$(mktemp)
        awk -v content="$content" '
          /^## 元数据/ {
            print content
          }
          { print }
        ' "$latest_version" > "$temp_file"

        # 替换原文件
        mv "$temp_file" "$latest_version"
        echo "  ✓ subagent版本文件已更新"
      fi
    else
      echo "  ✗ 未找到版本文件"
      ((fail_count++))
      continue
    fi
  else
    echo "  ✗ 目录不存在：$subagent_dir"
    ((fail_count++))
    continue
  fi

  # 2. 修改.claude/agents/配置文件
  agent_file=".claude/agents/${dim}-dimension.md"
  if [ -f "$agent_file" ]; then
    echo "  修改：$agent_file"

    # 检查是否已经包含"输出要求"章节
    if grep -q "## 输出要求（新增）" "$agent_file"; then
      echo "  ⚠️  已存在输出要求章节，跳过"
    else
      # 在"## 元数据"之前插入
      temp_file=$(mktemp)
      awk -v content="$content" '
        /^## 元数据/ {
          print content
        }
        { print }
      ' "$agent_file" > "$temp_file"

      # 替换原文件
      mv "$temp_file" "$agent_file"
      echo "  ✓ agent配置文件已更新"
    fi
  else
    echo "  ✗ 文件不存在：$agent_file"
    ((fail_count++))
    continue
  fi

  ((success_count++))
  echo "  ✓ $dim 维度修改完成"
  echo ""
done

echo "========================================="
echo "批量修改完成！"
echo "成功：$success_count 个维度"
echo "失败：$fail_count 个维度"
echo "========================================="

# 验证
echo ""
echo "验证修改结果..."
for dim in "${dimensions[@]}"; do
  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
  agent_file=".claude/agents/${dim}-dimension.md"

  if [ -n "$latest_version" ] && grep -q "## 输出要求（新增）" "$latest_version"; then
    echo "✓ $dim subagent"
  else
    echo "✗ $dim subagent"
  fi

  if [ -f "$agent_file" ] && grep -q "## 输出要求（新增）" "$agent_file"; then
    echo "✓ $dim agent"
  else
    echo "✗ $dim agent"
  fi
done
