#!/bin/bash

# 批量修复维度Agent的工具使用说明
# 目标：在"步骤4：保存分析报告"中增加Bash heredoc使用说明

AGENTS=(
  "neural-dimension"
  "drama-dimension"
  "archetype-dimension"
  "desire-dimension"
  "emotion-dimension"
  "identity-dimension"
  "instinct-dimension"
  "justice-dimension"
  "narrative-dimension"
  "power-dimension"
  "recognition-dimension"
  "rhythm-dimension"
  "ritual-dimension"
)

for agent in "${AGENTS[@]}"; do
  file=".claude/agents/${agent}.md"

  if [ ! -f "$file" ]; then
    echo "❌ 文件不存在: $file"
    continue
  fi

  # 检查是否已经包含heredoc说明
  if grep -q "cat > workspace/dimension_analysis" "$file"; then
    echo "✅ 已修复: $agent"
    continue
  fi

  # 查找"步骤4：保存分析报告"的位置
  if ! grep -q "步骤4：保存分析报告" "$file"; then
    echo "⚠️  未找到'步骤4：保存分析报告': $agent"
    continue
  fi

  echo "🔧 修复中: $agent"

  # 使用sed替换（需要手动验证）
  # 这里只是标记需要修复的文件
  echo "  需要手动修复: $file"
done

echo ""
echo "修复完成。请手动验证以下文件："
echo "- 查找'步骤4：保存分析报告'"
echo "- 替换为包含Bash heredoc的完整说明"
