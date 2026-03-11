#!/bin/bash

# 归档旧版本的 agent 系统提示词
# 保留最近3个版本，其余移到 subagents_archive/

echo "=== 开始归档旧版本 ==="
echo ""

archived_count=0

# 遍历所有 agent 目录
for agent_dir in subagents/*/*; do
  if [ ! -d "$agent_dir" ]; then
    continue
  fi

  agent_name=$(basename "$agent_dir")
  layer=$(basename $(dirname "$agent_dir"))

  # 获取所有版本文件（按时间倒序，最新的在前）
  versions=$(ls -t "$agent_dir"/v*.md 2>/dev/null | grep -v "upgrade\|incremental\|changes")
  version_count=$(echo "$versions" | grep -v "^$" | wc -l)

  if [ $version_count -le 3 ]; then
    echo "✓ $agent_name: $version_count 个版本，无需归档"
    continue
  fi

  # 保留前3个，归档其余
  to_archive=$(echo "$versions" | tail -n +4)
  archive_count=$(echo "$to_archive" | grep -v "^$" | wc -l)

  if [ $archive_count -gt 0 ]; then
    echo "📦 $agent_name: 归档 $archive_count 个旧版本（保留最新3个）"

    # 创建归档目录
    mkdir -p "subagents_archive/$layer/$agent_name"

    # 移动旧版本
    echo "$to_archive" | while read file; do
      if [ -f "$file" ]; then
        mv "$file" "subagents_archive/$layer/$agent_name/"
        ((archived_count++))
      fi
    done
  fi
done

echo ""
echo "=== 归档完成 ==="
echo "共归档 $archived_count 个版本文件"
