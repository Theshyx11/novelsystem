#!/bin/bash
# 冲突检测脚本 v2.0 - 增强版
# 功能：检测维度之间的参数冲突、语义冲突、数值冲突

set -e

WORK_ID=$1
if [ -z "$WORK_ID" ]; then
    echo "用法: $0 <work_id>"
    exit 1
fi

BASE_DIR="workspace/dimension_analysis/$WORK_ID/extracted"

if [ ! -d "$BASE_DIR" ]; then
    echo "错误: 目录不存在 $BASE_DIR"
    exit 1
fi

echo "=== 冲突检测报告 ==="
echo "作品: $WORK_ID"
echo "检测时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""

# 定义冲突关键词对（扩展版）
declare -A conflicts=(
    ["快节奏"]="慢节奏"
    ["高唤醒"]="低唤醒"
    ["直接"]="含蓄"
    ["强烈"]="克制"
    ["密集"]="稀疏"
    ["集中"]="分散"
    ["显性"]="隐性"
    ["激进"]="保守"
    ["爆发"]="持续"
    ["压缩"]="留白"
)

found_conflicts=0
declare -a conflict_details

# 检测所有layer（不只是layer3）
for layer in layer3 layer2 layer1; do
    files=$(find "$BASE_DIR"/*/v*/$layer.md 2>/dev/null || true)

    if [ -z "$files" ]; then
        continue
    fi

    for key1 in "${!conflicts[@]}"; do
        key2="${conflicts[$key1]}"

        # 搜索包含关键词的文件
        files1=$(grep -l "$key1" $files 2>/dev/null || true)
        files2=$(grep -l "$key2" $files 2>/dev/null || true)

        if [ -n "$files1" ] && [ -n "$files2" ]; then
            # 提取维度名称
            dims1=$(echo "$files1" | sed 's|.*/extracted/||' | sed 's|/v.*||' | sort -u)
            dims2=$(echo "$files2" | sed 's|.*/extracted/||' | sed 's|/v.*||' | sort -u)

            # 检查是否是同一维度内部的冲突（可能是伪冲突）
            common_dims=$(comm -12 <(echo "$dims1" | sort) <(echo "$dims2" | sort))

            if [ -n "$common_dims" ]; then
                echo "⚠️  潜在伪冲突: $key1 vs $key2 (同一维度内部)"
                echo "   维度: $common_dims"
                echo "   层级: $layer"
                echo "   建议: 人工审核，可能是不同层面的描述"
                echo ""
            else
                # 真冲突
                echo "🔴 发现冲突: $key1 vs $key2"
                echo "   层级: $layer"
                echo "   维度A ($key1):"
                echo "$dims1" | sed 's/^/     - /'
                echo "   维度B ($key2):"
                echo "$dims2" | sed 's/^/     - /'
                echo ""

                found_conflicts=$((found_conflicts + 1))
                conflict_details+=("$key1:$key2:$layer:$dims1:$dims2")
            fi
        fi
    done
done

# 检测数值冲突
echo "--- 数值冲突检测 ---"
echo ""

# 提取所有机制公式中的数值约束
for file in $(find "$BASE_DIR"/*/v*/layer3.md 2>/dev/null); do
    dim=$(echo "$file" | sed 's|.*/extracted/||' | sed 's|/v.*||')

    # 提取包含数值比较的行
    numeric_constraints=$(grep -E "≥|≤|>|<|=" "$file" | grep -E "[0-9]+" || true)

    if [ -n "$numeric_constraints" ]; then
        echo "维度: $dim"
        echo "$numeric_constraints" | head -3 | sed 's/^/  /'
        echo ""
    fi
done

echo "--- 检测总结 ---"
echo ""

if [ $found_conflicts -eq 0 ]; then
    echo "✅ 未发现明显冲突，可以直接拼接"
    exit 0
else
    echo "⚠️  发现 $found_conflicts 组冲突"
    echo ""
    echo "建议处理方式:"
    echo "1. 简单冲突（优先级差距≥3）: 使用方案A1（高优先级覆盖）"
    echo "2. 中等冲突（优先级差距<3）: 使用方案A2（加权平均）"
    echo "3. 复杂冲突（核心维度冲突）: 使用方案B（调用meta-lite）"
    echo ""

    # 保存冲突详情到JSON
    conflict_json="workspace/master_prompt/$WORK_ID/conflicts_detected.json"
    mkdir -p "workspace/master_prompt/$WORK_ID"

    echo "{" > "$conflict_json"
    echo "  \"detected_at\": \"$(date -Iseconds)\"," >> "$conflict_json"
    echo "  \"total_conflicts\": $found_conflicts," >> "$conflict_json"
    echo "  \"conflicts\": [" >> "$conflict_json"

    first=true
    for detail in "${conflict_details[@]}"; do
        if [ "$first" = false ]; then
            echo "    ," >> "$conflict_json"
        fi
        first=false

        IFS=':' read -r key1 key2 layer dims1 dims2 <<< "$detail"
        echo "    {" >> "$conflict_json"
        echo "      \"type\": \"keyword\"," >> "$conflict_json"
        echo "      \"keyword_a\": \"$key1\"," >> "$conflict_json"
        echo "      \"keyword_b\": \"$key2\"," >> "$conflict_json"
        echo "      \"layer\": \"$layer\"," >> "$conflict_json"
        echo "      \"dimensions_a\": [$(echo "$dims1" | sed 's/\(.*\)/"\1"/' | tr '\n' ',' | sed 's/,$//')], " >> "$conflict_json"
        echo "      \"dimensions_b\": [$(echo "$dims2" | sed 's/\(.*\)/"\1"/' | tr '\n' ',' | sed 's/,$//')] " >> "$conflict_json"
        echo -n "    }" >> "$conflict_json"
    done

    echo "" >> "$conflict_json"
    echo "  ]" >> "$conflict_json"
    echo "}" >> "$conflict_json"

    echo "冲突详情已保存到: $conflict_json"
    exit 1
fi
