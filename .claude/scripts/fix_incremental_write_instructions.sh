#!/bin/bash

# 修正所有 dimension analyzer agents 的增量写入指令

AGENTS_DIR="/e/novelprintmoney/.claude/agents"

# 需要修正的 agents 列表
AGENTS=(
  "neural-dimension"
  "rhythm-dimension"
  "instinct-dimension"
  "style-dimension"
  "narrative-dimension"
  "emotion-dimension"
  "recognition-dimension"
  "identity-dimension"
  "justice-dimension"
  "drama-dimension"
  "desire-dimension"
  "archetype-dimension"
  "ritual-dimension"
)

# 正确的增量写入指令
CORRECT_INSTRUCTION='   b. 使用 Edit 工具追加剩余内容（可以多次调用）：
   ```
   Edit(
     file_path="workspace/dimension_analysis/{work_id}/{dimension}_v{version}_{date}.md",
     old_string="文件当前的最后一行完整内容",
     new_string="文件当前的最后一行完整内容\\n\\n新增的内容（可以是多行）"
   )
   ```

   **关键点**：
   - old_string 用于定位文件末尾（必须是文件中已存在的唯一内容）
   - new_string 必须包含 old_string 的内容 + 新增内容
   - 这样 Edit 工具会将 old_string 替换为 new_string，实现追加效果'

echo "开始修正 dimension analyzer agents 的增量写入指令..."

for agent in "${AGENTS[@]}"; do
  agent_file="$AGENTS_DIR/${agent}.md"

  if [ -f "$agent_file" ]; then
    echo "处理: $agent_file"

    # 使用 sed 替换错误的指令
    # 注意：这里需要手动编辑，因为 sed 处理多行替换比较复杂
    echo "  -> 需要手动编辑此文件"
  else
    echo "警告: $agent_file 不存在"
  fi
done

echo "完成！请手动检查并编辑每个文件。"
