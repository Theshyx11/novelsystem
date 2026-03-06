#!/bin/bash

# 批量修正 dimension analyzer agents 的增量写入指令
# 使用 Python 的多行字符串替换

cd /e/novelprintmoney/.claude/agents

for agent in rhythm-dimension style-dimension instinct-dimension emotion-dimension recognition-dimension identity-dimension justice-dimension drama-dimension desire-dimension archetype-dimension ritual-dimension; do
  echo "Processing: $agent.md"

  python3 << 'PYTHON_SCRIPT'
import sys
import re

agent_file = sys.argv[1]

with open(agent_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 定义要替换的模式（从 "b. 使用 Edit 工具追加剩余内容" 到 "### 注意事项" 之前）
old_pattern = r'''(   b\. 使用 Edit 工具追加剩余内容.*?)(### 注意事项)'''

new_text = '''   b. 使用 Edit 工具追加剩余内容（可以多次调用）：
   ```
   Edit(
     file_path="workspace/dimension_analysis/{work_id}/{dimension}_v{version}_{date}.md",
     old_string="文件当前的最后一行完整内容",
     new_string="文件当前的最后一行完整内容\\n\\n新增的内容（可以是多行）"
   )
   ```

   **关键理解**：
   - `old_string` 用于**定位**文件末尾（必须是文件中已存在的唯一内容）
   - `new_string` 必须**包含** `old_string` 的内容 + 新增内容
   - Edit 工具会将 `old_string` 替换为 `new_string`，从而实现追加效果
   - **不是**创建新文件，而是在**同一个文件**中追加内容

   **完整示例**：
   ```
   # 第一步：Write 工具写入前50行
   Write(
     file_path="workspace/dimension_analysis/micang/{dimension}_dimension_v{version}_20260303.md",
     content="# 维度分析报告\\n\\n## 元数据\\n...\\n\\n## 第一章\\n\\n### 1.1 小节标题"
   )

   # 第二步：Edit 工具追加第51-100行
   Edit(
     file_path="workspace/dimension_analysis/micang/{dimension}_dimension_v{version}_20260303.md",
     old_string="### 1.1 小节标题",
     new_string="### 1.1 小节标题\\n\\n小节内容...\\n\\n### 1.2 下一小节"
   )

   # 第三步：Edit 工具继续追加第101-150行
   Edit(
     file_path="workspace/dimension_analysis/micang/{dimension}_dimension_v{version}_20260303.md",
     old_string="### 1.2 下一小节",
     new_string="### 1.2 下一小节\\n\\n内容...\\n\\n## 第二章"
   )

   # 继续追加，直到报告完成...
   ```

### 注意事项

- 必须先执行步骤1（创建目录），再执行步骤2（保存报告）
- 不要假设目录已存在，每次都执行 `mkdir -p` 确保目录存在
- 使用 `mkdir -p` 而非 `mkdir`，避免目录已存在时报错
- **绝对不要一次性写入超过50行的内容**，必须使用增量写入
- **绝对不要创建 part1, part2, part3 等分片文件**，所有内容写入同一个文件
- 每次 Edit 追加时，`old_string` 应该是文件末尾的唯一标识（如最后一个章节标题）
- 如果报告非常长（超过200行），可以多次调用 Edit 工具追加，每次追加50-100行

'''

# 执行替换
new_content = re.sub(old_pattern, new_text + r'\2', content, flags=re.DOTALL)

# 写回文件
with open(agent_file, 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Fixed: {agent_file}")

PYTHON_SCRIPT
  python3 - "$agent.md"
done

echo "All done!"
