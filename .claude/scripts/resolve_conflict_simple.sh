#!/bin/bash
# 简单冲突融合脚本 v1.0
# 功能：自动处理简单冲突（方案A1/A2）

set -e

WORK_ID=$1
CONFLICT_JSON="workspace/master_prompt/$WORK_ID/conflicts_detected.json"

if [ ! -f "$CONFLICT_JSON" ]; then
    echo "错误: 冲突文件不存在 $CONFLICT_JSON"
    exit 1
fi

# 维度优先级表
declare -A priorities=(
    ["neural"]=10
    ["narrative"]=9
    ["style"]=8
    ["rhythm"]=7
    ["emotion"]=6
    ["power"]=5
    ["recognition"]=5
    ["identity"]=5
    ["justice"]=5
    ["drama"]=4
    ["desire"]=4
    ["archetype"]=4
    ["ritual"]=4
    ["instinct"]=8
)

echo "=== 简单冲突融合 ==="
echo "作品: $WORK_ID"
echo ""

# 读取冲突数量
total_conflicts=$(jq -r '.total_conflicts' "$CONFLICT_JSON")
echo "检测到 $total_conflicts 组冲突"
echo ""

# 生成融合说明文件
OUTPUT_FILE="workspace/master_prompt/$WORK_ID/conflict_resolution_simple.md"

cat > "$OUTPUT_FILE" << 'HEADER'
# 冲突融合说明

本主提示词在整合过程中检测到冲突，已按以下规则处理：

HEADER

# 处理每组冲突
for i in $(seq 0 $((total_conflicts - 1))); do
    # 提取冲突信息
    dim_a=$(jq -r ".conflicts[$i].dimensions_a[0]" "$CONFLICT_JSON")
    dim_b=$(jq -r ".conflicts[$i].dimensions_b[0]" "$CONFLICT_JSON")
    keyword_a=$(jq -r ".conflicts[$i].keyword_a" "$CONFLICT_JSON")
    keyword_b=$(jq -r ".conflicts[$i].keyword_b" "$CONFLICT_JSON")
    layer=$(jq -r ".conflicts[$i].layer" "$CONFLICT_JSON")

    # 跳过空维度
    if [ -z "$dim_a" ] || [ -z "$dim_b" ] || [ "$dim_a" = "null" ] || [ "$dim_b" = "null" ]; then
        continue
    fi

    # 获取优先级
    priority_a=${priorities[$dim_a]:-0}
    priority_b=${priorities[$dim_b]:-0}
    priority_diff=$((priority_a - priority_b))

    echo "处理冲突 $((i+1)): $dim_a($priority_a) vs $dim_b($priority_b)"
    echo "  关键词: $keyword_a vs $keyword_b"
    echo "  优先级差距: $priority_diff"

    # 判断处理方式
    if [ $priority_diff -ge 3 ] || [ $priority_diff -le -3 ]; then
        # 方案A1: 高优先级覆盖
        if [ $priority_a -gt $priority_b ]; then
            dominant=$dim_a
            auxiliary=$dim_b
        else
            dominant=$dim_b
            auxiliary=$dim_a
        fi

        echo "  处理方式: 方案A1（高优先级覆盖）"
        echo "  主导维度: $dominant"
        echo ""

        cat >> "$OUTPUT_FILE" << EOF

## 冲突$((i+1)): $keyword_a vs $keyword_b
- **维度**: $dim_a($priority_a) vs $dim_b($priority_b)
- **冲突描述**: $dim_a要求"$keyword_a"，$dim_b要求"$keyword_b"
- **处理方式**: 方案A1（高优先级覆盖）
- **融合规则**: 以$dominant的机制为主导，$auxiliary的机制为辅助。当两者冲突时，优先执行$dominant的机制。

EOF

    else
        # 方案A2: 加权平均/场景分离
        weight_a=$((priority_a * 100 / (priority_a + priority_b)))
        weight_b=$((100 - weight_a))

        echo "  处理方式: 方案A2（加权平均）"
        echo "  权重: $dim_a($weight_a%) vs $dim_b($weight_b%)"
        echo ""

        cat >> "$OUTPUT_FILE" << EOF

## 冲突$((i+1)): $keyword_a vs $keyword_b
- **维度**: $dim_a($priority_a) vs $dim_b($priority_b)
- **冲突描述**: $dim_a要求"$keyword_a"，$dim_b要求"$keyword_b"
- **处理方式**: 方案A2（加权平均）
- **融合规则**:
  - 主导机制（$weight_a%）: $dim_a的"$keyword_a"机制
  - 辅助机制（$weight_b%）: $dim_b的"$keyword_b"机制
  - 协调方案: 在不同场景使用不同机制，保持平衡

EOF

    fi
done

# 添加使用建议
cat >> "$OUTPUT_FILE" << 'FOOTER'

---

## 使用建议

chapter-generator在生成时应注意：
1. 优先执行高优先级维度的机制
2. 在不同场景灵活使用不同机制
3. 保持机制之间的平衡，避免极端化

FOOTER

echo "✅ 融合说明已生成: $OUTPUT_FILE"
wc -l "$OUTPUT_FILE"
