#!/bin/bash

# 批量追加"输出要求"到剩余的维度agent文件

# 需要处理的维度（排除已完成的5个Tier 1维度）
dimensions=(
  "recognition" "identity" "justice" "drama"
  "desire" "archetype" "ritual" "instinct"
)

# Tier 3维度（没有.claude/agents/配置文件）
tier3_dimensions=("space" "time" "body" "game" "myth")

echo "开始追加输出要求..."
echo ""

# 处理Tier 2和Tier 2.5维度
for dim in "${dimensions[@]}"; do
  echo "处理维度：$dim"

  # 1. 追加到.claude/agents/配置文件
  agent_file=".claude/agents/${dim}-dimension.md"
  if [ -f "$agent_file" ]; then
    if grep -q "## 输出要求（新增）" "$agent_file"; then
      echo "  ⚠️  agent配置文件已存在输出要求，跳过"
    else
      cat >> "$agent_file" << EOF

---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：\`workspace/dimension_analysis/{work_id}/${dim}_dimension_v{n}_{date}.md\`

### 2. 自动提取Layer（层级结构）

**创建目录**：
\`\`\`bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/
\`\`\`

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 \`layer3.md\`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 \`layer2.md\`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 \`layer1.md\`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

### 3. 验证输出

确认以下文件都已生成：
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer3.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer2.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer1.md\`

如果任何文件缺失，报告错误并停止。

### 4. 输出结构示例

\`\`\`
workspace/dimension_analysis/micang/
├── ${dim}_dimension_v{n}_{date}.md  # 完整报告
└── extracted/
    └── ${dim}/
        └── v{n}/
            ├── layer3.md  # Layer 3: 哲学机制层
            ├── layer2.md  # Layer 2: 实现模式层
            └── layer1.md  # Layer 1: 禁止清单层
\`\`\`

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- \`## Layer 3: 哲学机制层\`
- \`## Layer 2: 实现模式层\`
- \`## Layer 1: 禁止清单层\`

如果标题格式不同，提取将失败。
EOF
      echo "  ✓ agent配置文件已更新"
    fi
  else
    echo "  ✗ 文件不存在：$agent_file"
  fi

  # 2. 追加到subagent版本文件
  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  if [ -d "$subagent_dir" ]; then
    latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
    if [ -n "$latest_version" ]; then
      if grep -q "## 输出要求（新增）" "$latest_version"; then
        echo "  ⚠️  subagent版本文件已存在输出要求，跳过"
      else
        cat >> "$latest_version" << EOF

---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：\`workspace/dimension_analysis/{work_id}/${dim}_dimension_v{n}_{date}.md\`

### 2. 自动提取Layer（层级结构）

**创建目录**：
\`\`\`bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/
\`\`\`

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 \`layer3.md\`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 \`layer2.md\`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 \`layer1.md\`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

### 3. 验证输出

确认以下文件都已生成：
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer3.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer2.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer1.md\`

如果任何文件缺失，报告错误并停止。

### 4. 输出结构示例

\`\`\`
workspace/dimension_analysis/micang/
├── ${dim}_dimension_v{n}_{date}.md  # 完整报告
└── extracted/
    └── ${dim}/
        └── v{n}/
            ├── layer3.md  # Layer 3: 哲学机制层
            ├── layer2.md  # Layer 2: 实现模式层
            └── layer1.md  # Layer 1: 禁止清单层
\`\`\`

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- \`## Layer 3: 哲学机制层\`
- \`## Layer 2: 实现模式层\`
- \`## Layer 1: 禁止清单层\`

如果标题格式不同，提取将失败。
EOF
        echo "  ✓ subagent版本文件已更新"
      fi
    fi
  fi

  echo "  ✓ $dim 维度处理完成"
  echo ""
done

# 处理Tier 3维度（只有subagent文件）
echo "处理Tier 3维度（只有subagent文件）..."
for dim in "${tier3_dimensions[@]}"; do
  echo "处理维度：$dim"

  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  if [ -d "$subagent_dir" ]; then
    latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
    if [ -n "$latest_version" ]; then
      if grep -q "## 输出要求（新增）" "$latest_version"; then
        echo "  ⚠️  subagent版本文件已存在输出要求，跳过"
      else
        cat >> "$latest_version" << EOF

---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：\`workspace/dimension_analysis/{work_id}/${dim}_dimension_v{n}_{date}.md\`

### 2. 自动提取Layer（层级结构）

**创建目录**：
\`\`\`bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/
\`\`\`

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 \`layer3.md\`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 \`layer2.md\`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 \`layer1.md\`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

### 3. 验证输出

确认以下文件都已生成：
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer3.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer2.md\`
- \`workspace/dimension_analysis/{work_id}/extracted/${dim}/v{n}/layer1.md\`

如果任何文件缺失，报告错误并停止。

### 4. 输出结构示例

\`\`\`
workspace/dimension_analysis/micang/
├── ${dim}_dimension_v{n}_{date}.md  # 完整报告
└── extracted/
    └── ${dim}/
        └── v{n}/
            ├── layer3.md  # Layer 3: 哲学机制层
            ├── layer2.md  # Layer 2: 实现模式层
            └── layer1.md  # Layer 1: 禁止清单层
\`\`\`

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- \`## Layer 3: 哲学机制层\`
- \`## Layer 2: 实现模式层\`
- \`## Layer 1: 禁止清单层\`

如果标题格式不同，提取将失败。
EOF
        echo "  ✓ subagent版本文件已更新"
      fi
    fi
  fi

  echo "  ✓ $dim 维度处理完成"
  echo ""
done

echo "========================================="
echo "追加完成！"
echo "========================================="
