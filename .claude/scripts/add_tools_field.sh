#!/bin/bash
# 批量为 Agent 添加 tools 字段的脚本

AGENTS_DIR="/e/novelprintmoney/.claude/agents"

# 维度分析师列表（需要添加 Read, Grep, Glob）
DIMENSION_AGENTS=(
  "archetype-dimension.md"
  "desire-dimension.md"
  "drama-dimension.md"
  "emotion-dimension.md"
  "identity-dimension.md"
  "instinct-dimension.md"
  "justice-dimension.md"
  "narrative-dimension.md"
  "neural-dimension.md"
  "power-dimension.md"
  "recognition-dimension.md"
  "rhythm-dimension.md"
  "ritual-dimension.md"
  "style-dimension.md"
)

# 元分析层和整合层（需要特殊配置）
META_AGENTS=(
  "wittgenstein-dimension-selector.md:Read, Grep, Glob"
  "meta-integrator.md:Read, Write, Grep, Glob"
)

echo "开始批量添加 tools 字段..."

# 处理维度分析师
for agent in "${DIMENSION_AGENTS[@]}"; do
  file="$AGENTS_DIR/$agent"
  if [ -f "$file" ]; then
    # 检查是否已有 tools 字段
    if ! grep -q "^tools:" "$file"; then
      echo "处理: $agent"
      # 在 YAML frontmatter 中添加 tools 字段（在 --- 之前）
      # 使用 sed 在第一个 --- 后面插入
      sed -i '/^---$/a\
tools: Read, Grep, Glob\
model: opus' "$file"
      echo "  ✅ 已添加 tools 字段"
    else
      echo "  ⏭️  跳过（已有 tools 字段）: $agent"
    fi
  else
    echo "  ❌ 文件不存在: $agent"
  fi
done

# 处理元分析层和整合层
for entry in "${META_AGENTS[@]}"; do
  agent="${entry%%:*}"
  tools="${entry##*:}"
  file="$AGENTS_DIR/$agent"

  if [ -f "$file" ]; then
    if ! grep -q "^tools:" "$file"; then
      echo "处理: $agent"
      sed -i "/^---$/a\
tools: $tools\
model: opus" "$file"
      echo "  ✅ 已添加 tools 字段: $tools"
    else
      echo "  ⏭️  跳过（已有 tools 字段）: $agent"
    fi
  else
    echo "  ❌ 文件不存在: $agent"
  fi
done

echo ""
echo "批量处理完成！"
echo ""
echo "验证结果："
for file in "$AGENTS_DIR"/*-dimension.md "$AGENTS_DIR"/wittgenstein-dimension-selector.md "$AGENTS_DIR"/meta-integrator.md; do
  if [ -f "$file" ]; then
    basename=$(basename "$file")
    if grep -q "^tools:" "$file"; then
      tools=$(grep "^tools:" "$file" | cut -d: -f2-)
      echo "  ✅ $basename: $tools"
    else
      echo "  ❌ $basename: 缺少 tools 字段"
    fi
  fi
done
