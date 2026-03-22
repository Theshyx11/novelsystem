#!/usr/bin/env python3
"""
批量更新维度分析器到v3.0规范
- Layer 3: 保持不变
- Layer 2: 转换为抽象规则（删除具体案例）
- Layer 1: 完全删除
"""

import re
from pathlib import Path
from datetime import datetime

# 需要更新的维度列表（Tier 1优先）
DIMENSIONS = [
    # Tier 1 通用维度
    ("character", 2),
    ("neural", 17),
    ("narrative", 14),
    ("style", 17),
    ("rhythm", 9),
    ("emotion", 7),
    # Tier 2 游戏特定维度
    ("recognition", 5),
    ("identity", 4),
    ("justice", 5),
    ("drama", 6),
    ("desire", 4),
    ("archetype", 4),
    ("ritual", 5),
    # Tier 2.5 本能维度
    ("instinct", 12),
]

def extract_layer3(content: str) -> str:
    """提取Layer 3内容"""
    match = re.search(r'## Layer 3:.*?(?=## Layer 2:|---\n\n## 工作流程|$)', content, re.DOTALL)
    if match:
        return match.group(0).strip()
    return ""

def extract_metadata_section(content: str) -> str:
    """提取元数据部分"""
    match = re.search(r'## 元数据\n\n```yaml.*?```', content, re.DOTALL)
    if match:
        return match.group(0)
    return ""

def create_abstract_layer2_template() -> str:
    """创建Layer 2抽象规则模板"""
    return """## Layer 2: 抽象规则层

### 规则说明

本层提供抽象实现规则，不包含具体案例。每个规则包含：
- 抽象规则：建立方式、核心机制
- 实现要素：必须要素、可选要素、验证方法
- 替代方案：多种实现路径（抽象描述）

**抽象化标准**：
- ✅ "用X机制建立Y效果"（抽象）
- ❌ "角色A对角色B说'具体台词'"（具体）

### 规则提取

[需要根据Layer 3的机制，手动提取对应的抽象规则]
"""

def update_dimension(dim_name: str, current_version: int):
    """更新单个维度"""
    base_path = Path(f"E:/novelprintmoney/subagents/dimension_analysis_layer/{dim_name}_dimension_analyzer")
    old_file = base_path / f"v{current_version}.md"
    new_version = current_version + 1
    new_file = base_path / f"v{new_version}.md"

    if not old_file.exists():
        print(f"❌ {dim_name}: v{current_version}.md 不存在")
        return False

    # 读取旧版本
    content = old_file.read_text(encoding='utf-8')

    # 提取Layer 3
    layer3 = extract_layer3(content)
    if not layer3:
        print(f"⚠️  {dim_name}: 无法提取Layer 3")
        return False

    # 提取header（前面的元数据和角色定义）
    header_match = re.search(r'^---.*?---\n\n.*?(?=## Layer 3:)', content, re.DOTALL)
    header = header_match.group(0) if header_match else ""

    # 更新header中的版本号和描述
    header = re.sub(r'description: .*', f'description: {dim_name.title()}维度分析师，v{new_version}遵循新规范v3.0（Layer2抽象化+删除Layer1）', header)

    # 创建新文件内容
    new_content = f"""{header}

{layer3}

---

{create_abstract_layer2_template()}

---

## 工作流程

### 步骤1: 读取对标作品
### 步骤2: 识别核心机制
### 步骤3: 分析机制运作
### 步骤4: 提取抽象规则
### 步骤5: 生成分析报告

**输出格式**：
```markdown
# {dim_name.title()}维度分析报告 v{new_version}

## Layer 3: 哲学机制层
[输出识别到的机制，包含理论基础]

## Layer 2: 抽象规则层
[输出抽象实现规则，不包含具体案例]
```

---

## 元数据

```yaml
---
generated_by: {dim_name}-dimension v{new_version}
based_on_work: {{work_id}}
analysis_date: {{YYYY-MM-DD}}
tier: [根据维度填写]
priority: [根据维度填写]
specification: v3.0（Layer2抽象化+删除Layer1）
key_change:
  - Layer 3保持不变（哲学机制层）
  - Layer 2改为纯抽象规则（删除所有具体案例）
  - 删除Layer 1（禁止清单层）
---
```
"""

    # 写入新文件
    new_file.write_text(new_content, encoding='utf-8')
    print(f"✅ {dim_name}: v{new_version} 已创建（需手动补充Layer 2抽象规则）")
    return True

def main():
    print("开始批量更新维度分析器到v3.0规范...\n")

    success_count = 0
    for dim_name, current_version in DIMENSIONS:
        if update_dimension(dim_name, current_version):
            success_count += 1

    print(f"\n完成！成功创建 {success_count}/{len(DIMENSIONS)} 个新版本")
    print("\n⚠️  注意：新版本文件只包含Layer 3和Layer 2模板")
    print("需要手动根据Layer 3的机制补充Layer 2的抽象规则")

if __name__ == "__main__":
    main()
