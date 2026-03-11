#!/bin/bash
# 增量更新主提示词 v1→v2（更新instinct v5 + narrative v8）

WORK_ID="micang"
OLD_VERSION="v1"
NEW_VERSION="v2"
DATE=$(date +%Y%m%d)

# 创建临时目录
mkdir -p temp_v2

# 读取旧版本的Part 1/2/3结构，只替换instinct和narrative部分
# 由于涉及冲突，这里简化处理：直接重新拼接所有维度

# Part 1: 拼接所有维度的layer3
cat ../../dimension_analysis/${WORK_ID}/extracted/neural/v11/layer3.md > temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/narrative/v8/layer3.md >> temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/style/v9/layer3.md >> temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/rhythm/v7/layer3.md >> temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/emotion/v4/layer3.md >> temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/instinct/v5/layer3.md >> temp_v2/part1.md
cat ../../dimension_analysis/${WORK_ID}/extracted/power/v6/layer3.md >> temp_v2/part1.md

# Part 2: 拼接所有维度的layer2
cat ../../dimension_analysis/${WORK_ID}/extracted/neural/v11/layer2.md > temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/narrative/v8/layer2.md >> temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/style/v9/layer2.md >> temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/rhythm/v7/layer2.md >> temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/emotion/v4/layer2.md >> temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/instinct/v5/layer2.md >> temp_v2/part2.md
cat ../../dimension_analysis/${WORK_ID}/extracted/power/v6/layer2.md >> temp_v2/part2.md

# Part 3: 拼接所有维度的layer1
cat ../../dimension_analysis/${WORK_ID}/extracted/neural/v11/layer1.md > temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/narrative/v8/layer1.md >> temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/style/v9/layer1.md >> temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/rhythm/v7/layer1.md >> temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/emotion/v4/layer1.md >> temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/instinct/v5/layer1.md >> temp_v2/part3.md
cat ../../dimension_analysis/${WORK_ID}/extracted/power/v6/layer1.md >> temp_v2/part3.md

# 拼接最终文件
cat > ${WORK_ID}_master_prompt_${NEW_VERSION}.md << 'HEADER'
---
work_id: micang
version: v2
created_at: 2026-03-06
based_on: v1
updated_dimensions: instinct(v4→v5), narrative(v7→v8)
generation_method: incremental_update_with_conflicts
---

# 《我们的迷藏》主生成提示词 v2

HEADER

echo -e "\n## Part 1: 核心机制清单（Layer 3）\n" >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md
cat temp_v2/part1.md >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md

echo -e "\n## Part 2: 实现参考库（Layer 2）\n" >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md
cat temp_v2/part2.md >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md

echo -e "\n## Part 3: 禁止清单（Layer 1）\n" >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md
cat temp_v2/part3.md >> ${WORK_ID}_master_prompt_${NEW_VERSION}.md

# 清理临时文件
rm -rf temp_v2

echo "主提示词v2已生成：${WORK_ID}_master_prompt_${NEW_VERSION}.md"
