"""
文件IO技能库
处理工作区文件的读写、归档和版本管理
"""

import os
import json
import shutil
from datetime import datetime
from typing import Dict, Any, Optional

WORKSPACE_ROOT = "/home/ubuntu/webnovel_agent_system/workspace"

def save_dna_report(agent_name: str, content: str, version: str, reference_work: str) -> str:
    """
    保存DNA分析报告
    
    Args:
        agent_name: Agent名称 (如 style_dna)
        content: 报告内容
        version: Agent版本号
        reference_work: 对标作品名
        
    Returns:
        str: 保存的文件路径
    """
    date_str = datetime.now().strftime("%Y%m%d")
    filename = f"{agent_name}_{version}_{date_str}.md"
    path = os.path.join(WORKSPACE_ROOT, "dna_analysis", filename)
    
    # 添加元数据头
    header = f"""---
generated_by: {agent_name}
subagent_version: {version}
generated_at: {datetime.now().isoformat()}
reference_work: {reference_work}
---

"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(header + content)
        
    return path

def load_latest_dna_reports() -> Dict[str, str]:
    """
    加载最新的六维DNA报告
    
    Returns:
        Dict: {agent_name: report_content}
    """
    dna_dir = os.path.join(WORKSPACE_ROOT, "dna_analysis")
    reports = {}
    
    # 定义六个维度的前缀
    prefixes = [
        "style_dna", "plot_dna", "opening_dna", 
        "character_dna", "rhythm_dna", "highlight_dna"
    ]
    
    for prefix in prefixes:
        # 找到该前缀的所有文件
        files = [f for f in os.listdir(dna_dir) if f.startswith(prefix) and f.endswith(".md")]
        if not files:
            continue
            
        # 按文件名排序（假设文件名包含日期，排序后最后一个是最新的）
        latest_file = sorted(files)[-1]
        with open(os.path.join(dna_dir, latest_file), "r", encoding="utf-8") as f:
            reports[prefix] = f.read()
            
    return reports

def archive_project(novel_type: str, project_name: str) -> str:
    """
    归档当前项目配置
    
    Args:
        novel_type: 小说类型
        project_name: 项目名称
        
    Returns:
        str: 归档目录路径
    """
    archive_dir = os.path.join(WORKSPACE_ROOT, "archive", novel_type, project_name)
    os.makedirs(archive_dir, exist_ok=True)
    
    # 复制 Subagents
    subagents_src = "/home/ubuntu/webnovel_agent_system/subagents"
    shutil.copytree(subagents_src, os.path.join(archive_dir, "subagents"), dirs_exist_ok=True)
    
    # 复制 Master Prompt
    master_prompt_src = os.path.join(WORKSPACE_ROOT, "master_prompt")
    shutil.copytree(master_prompt_src, os.path.join(archive_dir, "master_prompt"), dirs_exist_ok=True)
    
    # 复制 Golden Rules
    shutil.copy2(
        os.path.join(WORKSPACE_ROOT, "golden_rules.md"),
        os.path.join(archive_dir, "golden_rules.md")
    )
    
    return archive_dir
