#!/bin/bash

# narrative-dimension v12 文件同步脚本

echo "开始同步 narrative-dimension v12 文件..."

# 1. 复制 v12 到 subagents 目录
echo "1. 复制 v12 到 subagents 目录..."
cp "e:/novelprintmoney/.claude/agents/narrative-dimension.md" "e:/novelprintmoney/subagents/dimension_analysis_layer/narrative_dimension_analyzer/v12.md"
echo "   ✓ v12.md 已创建"

# 2. 创建 extracted 目录
echo "2. 创建 extracted 目录..."
mkdir -p "e:/novelprintmoney/workspace/dimension_analysis/micang/extracted/narrative/v12"
echo "   ✓ 目录已创建"

# 3. 复制 layer2.md 和 layer1.md（无变化）
echo "3. 复制 layer2.md 和 layer1.md..."
cp "e:/novelprintmoney/workspace/dimension_analysis/micang/extracted/narrative/v11/layer2.md" "e:/novelprintmoney/workspace/dimension_analysis/micang/extracted/narrative/v12/"
cp "e:/novelprintmoney/workspace/dimension_analysis/micang/extracted/narrative/v11/layer1.md" "e:/novelprintmoney/workspace/dimension_analysis/micang/extracted/narrative/v12/"
echo "   ✓ layer2.md 和 layer1.md 已复制"

# 4. 提示需要手动创建 layer3.md
echo "4. 需要手动创建 layer3.md..."
echo "   ⚠️  请从 v12.md 中提取机制7的更新内容到 layer3.md"
echo "   ⚠️  关键变更：增加时间统一性约束、验证方法 Q0.3.1-Q0.3.3、失败案例2"

echo ""
echo "同步完成！"
echo ""
echo "已完成："
echo "  ✓ subagents/dimension_analysis_layer/narrative_dimension_analyzer/v12.md"
echo "  ✓ workspace/dimension_analysis/micang/extracted/narrative/v12/layer2.md"
echo "  ✓ workspace/dimension_analysis/micang/extracted/narrative/v12/layer1.md"
echo ""
echo "待完成："
echo "  ⚠️  workspace/dimension_analysis/micang/extracted/narrative/v12/layer3.md"
echo ""
