#!/usr/bin/env python3
"""
批量删除维度分析器的Layer 1，升级到v3.0规范
适用于已经采用构造模式的维度（如neural v17）
"""

import re
from pathlib import Path
from datetime import datetime

# 需要处理的维度（Tier 1优先）
DIMENSIONS = [
    # Tier 1
    ("character", 2),
    ("narrative", 14),
    ("style", 17),
    ("rhythm", 9),
    ("emotion", 7),
    # Tier 2
    ("recognition", 5),
    ("identity", 4),
    ("justice", 5),
    ("drama", 6),
    ("desire", 4),
    ("archetype", 4),
    ("ritual", 5),
    # Tier 2.5
    ("instinct", 12),
]

def remove_layer1(content: str) -> tuple[str, bool]:
    """删除Layer 1部分，返回(新内容, 是否成功)"""
    # 查找Layer 1的开始位置
    layer1_start = re.search(r'\n## Layer 1:.*?\n', content)
    if not layer1_start:
        return content, False

    # 查找Layer 1的结束位置（下一个##标题或工作流程）
    layer1_end = re.search(r'\n## (工作流程|元数据|输出格式)', content[layer1_start.end():])

    if layer1_end:
        # 删除Layer 1部分
        new_content = content[:layer1_start.start()] + '\n---\n' + content[layer1_start.end() + layer1_end.start():]
        return new_content, True
    else:
        # 如果找不到结束位置，删除到文件末尾
        new_content = content[:layer1_start.start()] + '\n---\n'
        return new_content, True

def update_header(content: str, dim_name: str, new_version: int) -> str:
    """更新header中的版本号和描述"""
    # 更新description
    content = re.sub(
        r'description: (.*?)(?:，v\d+.*?)?$',
        f'description: \\1，v{new_version}遵循新规范v3.0（删除Layer1）',
        content,
        flags=re.MULTILINE
    )

    # 更新标题
    content = re.sub(
        r'# .*? v\d+',
        f'# {dim_name.title()}维度分析师 v{new_version}',
        content
    )

    return content

def process_dimension(dim_name: str, current_version: int) -> bool:
    """处理单个维度"""
    base_path = Path(f"E:/novelprintmoney/subagents/dimension_analysis_layer/{dim_name}_dimension_analyzer")
    old_file = base_path / f"v{current_version}.md"
    new_version = current_version + 1
    new_file = base_path / f"v{new_version}.md"

    if not old_file.exists():
        print(f"❌ {dim_name}: v{current_version}.md 不存在")
        return False

    # 读取旧版本
    content = old_file.read_text(encoding='utf-8')

    # 检查是否有Layer 1
    if 'Layer 1:' not in content:
        print(f"⚠️  {dim_name}: v{current_version} 已无Layer 1，跳过")
        return False

    # 删除Layer 1
    new_content, success = remove_layer1(content)
    if not success:
        print(f"❌ {dim_name}: 删除Layer 1失败")
        return False

    # 更新header
    new_content = update_header(new_content, dim_name, new_version)

    # 写入新文件
    new_file.write_text(new_content, encoding='utf-8')
    print(f"✅ {dim_name}: v{new_version} 已创建（已删除Layer 1）")

    return True

def main():
    print("开始批量删除Layer 1...\n")

    success_count = 0
    skip_count = 0

    for dim_name, current_version in DIMENSIONS:
        result = process_dimension(dim_name, current_version)
        if result:
            success_count += 1
        elif result is False and "跳过" in str(result):
            skip_count += 1

    print(f"\n完成！")
    print(f"- 成功创建: {success_count} 个")
    print(f"- 跳过: {skip_count} 个")
    print(f"- 失败: {len(DIMENSIONS) - success_count - skip_count} 个")
    print("\n⚠️  注意：需要手动更新changelog和同步到.claude/agents/")

if __name__ == "__main__":
    main()
