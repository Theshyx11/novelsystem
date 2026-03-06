#!/usr/bin/env python3
"""
批量为维度分析师添加 tools 和 model 字段
使用 UTF-8 编码，避免 Windows GBK 编码问题
"""

import os
import sys
import io

# 强制使用 UTF-8 编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

AGENTS_DIR = r"E:\novelprintmoney\.claude\agents"

# 需要处理的维度分析师
DIMENSION_AGENTS = [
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
    """为 agent 文件添加 tools 和 model 字段"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"  [ERROR] 读取失败: {e}")
        return False

    # 查找第二个 --- 的位置
    yaml_end_index = -1
    dash_count = 0
    for i, line in enumerate(lines):
        if line.strip() == '---':
            dash_count += 1
            if dash_count == 2:
                yaml_end_index = i
                break

    if yaml_end_index == -1:
        print(f"  [ERROR] 未找到 YAML frontmatter 结束标记")
        return False

    # 检查是否已有 tools 字段
    yaml_section = ''.join(lines[:yaml_end_index])
    if 'tools:' in yaml_section:
        print(f"  [SKIP] 已有 tools 字段")
        return False

    # 在第二个 --- 之前插入 tools 和 model 字段
    lines.insert(yaml_end_index, 'tools: Read, Grep, Glob\n')
    lines.insert(yaml_end_index + 1, 'model: opus\n')

    # 写回文件
    try:
        with open(filepath, 'w', encoding='utf-8', newline='\n') as f:
            f.writelines(lines)
        print(f"  [OK] 已添加 tools 和 model 字段")
        return True
    except Exception as e:
        print(f"  [ERROR] 写入失败: {e}")
        return False

def main():
    print("开始批量添加 tools 字段...\n")

    success_count = 0
    skip_count = 0
    error_count = 0

    for agent_file in DIMENSION_AGENTS:
        filepath = os.path.join(AGENTS_DIR, agent_file)
        print(f"处理: {agent_file}")

        if not os.path.exists(filepath):
            print(f"  [ERROR] 文件不存在")
            error_count += 1
            continue

        try:
            result = add_tools_field(filepath)
            if result:
                success_count += 1
            else:
                skip_count += 1
        except Exception as e:
            print(f"  [ERROR] 处理失败: {e}")
            error_count += 1

    print(f"\n批量处理完成！")
    print(f"  成功: {success_count}")
    print(f"  跳过: {skip_count}")
    print(f"  失败: {error_count}")

if __name__ == "__main__":
    main()
