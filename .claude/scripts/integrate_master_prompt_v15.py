#!/usr/bin/env python3
"""主提示词整合脚本 v15 - 按四阶段流程整合"""
import os
import json
from pathlib import Path

WORK_ID = "siyang"
VERSION = "v15"
BASE_DIR = Path("E:/novelprintmoney")
EXTRACTED_DIR = BASE_DIR / "workspace/dimension_analysis" / WORK_ID / "extracted"
OUTPUT_DIR = BASE_DIR / "workspace/master_prompt" / WORK_ID

# 维度版本映射
DIMENSION_VERSIONS = {
    "character": "v2", "identity": "v4", "power": "v10", "recognition": "v5",
    "drama": "v6", "justice": "v5", "desire": "v4", "neural": "v17",
    "narrative": "v9", "instinct": "v12", "rhythm": "v9", "emotion": "v7",
    "style": "v17", "archetype": "v3", "ritual": "v5"
}

# 四阶段映射
STAGE_MAPPING = {
    "stage1": {  # 核心设定（WHO + WHY）
        "primary": ["character", "identity", "power", "recognition", "drama"],
        "secondary": ["justice", "desire"]
    },
    "stage2": {  # 叙事结构（WHAT + WHEN）
        "primary": ["narrative", "neural", "instinct", "rhythm", "emotion"],
        "secondary": ["power", "recognition", "justice", "archetype", "ritual"]
    },
    "stage3": {  # 场景构造（HOW）
        "primary": ["style", "emotion", "desire"],
        "secondary": ["drama", "instinct", "rhythm", "identity"]
    },
    "stage4": {  # 语言打磨（STYLE）
        "primary": ["style", "rhythm", "emotion"],
        "secondary": ["neural"]
    }
}

def read_layer(dim, version, layer):
    """读取指定维度的layer文件"""
    path = EXTRACTED_DIR / dim / version / f"layer{layer}.md"
    if path.exists():
        return path.read_text(encoding='utf-8')
    return ""

def generate_master_prompt():
    """生成主提示词"""
    output = []

    # 元数据
    output.append(f"# 《如何饲养一只听话魅魔》主生成提示词 {VERSION}\n")
    output.append("## 元数据")
    output.append(f"- 作品ID: {WORK_ID}")
    output.append("- 对标作品: 《如何饲养一只听话魅魔》")
    output.append("- 生成日期: 2026-03-18")
    output.append("- 整合方法: 四阶段生成流程\n")

    # 第一阶段：核心设定
    output.append("\n---\n\n# 第一阶段：核心设定（WHO + WHY）\n")
    output.append("## Layer 3: 哲学机制层\n")
    for dim in STAGE_MAPPING["stage1"]["primary"] + STAGE_MAPPING["stage1"]["secondary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 3)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 2: 实现模式层\n")
    for dim in STAGE_MAPPING["stage1"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 2)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 1: 禁止清单层\n")
    for dim in STAGE_MAPPING["stage1"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 1)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    # 第二阶段：叙事结构
    output.append("\n---\n\n# 第二阶段：叙事结构（WHAT + WHEN）\n")
    output.append("## Layer 3: 哲学机制层\n")
    for dim in STAGE_MAPPING["stage2"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 3)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 2: 实现模式层\n")
    for dim in STAGE_MAPPING["stage2"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 2)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 1: 禁止清单层\n")
    for dim in STAGE_MAPPING["stage2"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 1)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    # 第三阶段：场景构造
    output.append("\n---\n\n# 第三阶段：场景构造（HOW）\n")
    output.append("## Layer 3: 哲学机制层\n")
    for dim in STAGE_MAPPING["stage3"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 3)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 2: 实现模式层\n")
    for dim in STAGE_MAPPING["stage3"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 2)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 1: 禁止清单层\n")
    for dim in STAGE_MAPPING["stage3"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 1)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    # 第四阶段：语言打磨
    output.append("\n---\n\n# 第四阶段：语言打磨（STYLE）\n")
    output.append("## Layer 3: 哲学机制层\n")
    for dim in STAGE_MAPPING["stage4"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 3)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 2: 实现模式层\n")
    for dim in STAGE_MAPPING["stage4"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 2)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    output.append("\n## Layer 1: 禁止清单层\n")
    for dim in STAGE_MAPPING["stage4"]["primary"]:
        if dim in DIMENSION_VERSIONS:
            content = read_layer(dim, DIMENSION_VERSIONS[dim], 1)
            if content:
                output.append(f"### {dim.upper()} 维度\n")
                output.append(content + "\n")

    return "\n".join(output)

def generate_metadata():
    """生成元数据文件"""
    meta = {
        "version": VERSION,
        "work_id": WORK_ID,
        "created_at": "2026-03-18",
        "integration_method": "four_stage_generation_flow",
        "dimensions": {dim: {"version": ver, "path": f"extracted/{dim}/{ver}/"}
                      for dim, ver in DIMENSION_VERSIONS.items()}
    }
    return json.dumps(meta, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 生成主提示词
    master_prompt = generate_master_prompt()
    output_file = OUTPUT_DIR / f"{WORK_ID}_master_prompt_{VERSION}.md"
    output_file.write_text(master_prompt, encoding='utf-8')
    print(f"[OK] Generated master prompt: {output_file}")

    # 生成元数据
    metadata = generate_metadata()
    meta_file = OUTPUT_DIR / f"{WORK_ID}_master_prompt_{VERSION}_meta.json"
    meta_file.write_text(metadata, encoding='utf-8')
    print(f"[OK] Generated metadata: {meta_file}")

    print(f"\nDone! Length: {len(master_prompt)} chars")
