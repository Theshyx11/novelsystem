#!/usr/bin/env python3
"""
批量为维度分析师添加 tools 字段
"""

import os
import re

AGENTS_DIR = r"E:\novelprintmoney\.claude\agents"

# 需要处理的维度分析师
DIMENSION_AGENTS = [
    "emotion-dimension.md",
    "instinct-dimension.md",
    "narrative-dimension.md",
    "style-dimension.md",
    "neural-dimension.md",
    "rhythm-dimension.md",
    "power-dimension.md",
    "recognition-dimension.md",
    "identity-dimension.md",
    "justice-dimension.md",
    "drama-dimension.md",
    "desire-dimension.md",
    "archetype-dimension.md",
    "ritual-dimension.md",
]

def add_tools_field(filepath):
    """为 agent 文件添加 tools 字段"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 检查是否已有 tools 字段
    if re.search(r'^tools:', content, re.MULTILINE):
        print(f"  ⏭️  跳过（已有 tools 字段）: {os.path.basename(filepath)}")
        return False

    # 查找 YAML frontmatter
    match = re.match(r'(---\n.*?\n)(---\n)', content, re.DOTALL)
    if not match:
        print(f"  ❌ 未找到 YAML frontmatter: {os.path.basename(filepath)}")
        return False

    # 在第二个 --- 之前插入 tools 和 model 字段
    yaml_content = match.group(1)
    yaml_end = match.group(2)
    rest_content = content[match.end():]

    # 添加 tools 和 model 字段
    new_yaml = yaml_content + "tools: Read, Grep, Glob\nmodel: opus\n"
    new_content = new_yaml + yaml_end + rest_content

    # 写回文件
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"  ✅ 已添加 tools 字段: {os.path.basename(filepath)}")
    return True

def main():
    print("开始批量添加 tools 字段...\n")

    success_count = 0
    skip_count = 0
    error_count = 0

    for agent_file in DIMENSION_AGENTS:
        filepath = os.path.join(AGENTS_DIR, agent_file)
        print(f"处理: {agent_file}")

        if not os.path.exists(filepath):
            print(f"  ❌ 文件不存在")
            error_count += 1
            continue

        try:
            if add_tools_field(filepath):
                success_count += 1
            else:
                skip_count += 1
        except Exception as e:
            print(f"  ❌ 处理失败: {e}")
            error_count += 1

    print(f"\n批量处理完成！")
    print(f"  成功: {success_count}")
    print(f"  跳过: {skip_count}")
    print(f"  失败: {error_count}")

if __name__ == "__main__":
    main()
