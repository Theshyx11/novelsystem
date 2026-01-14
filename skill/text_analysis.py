"""
文本分析技能库
提供用于分析网文文本的基础工具函数
"""

import re
from typing import Dict, List, Tuple

def calculate_sentence_length_distribution(text: str) -> Dict[str, float]:
    """
    计算文本的句长分布
    
    Args:
        text: 输入文本
        
    Returns:
        Dict: 包含平均句长、短句比例、长句比例等统计信息
    """
    # 简单的分句逻辑（按标点符号）
    sentences = re.split(r'[。！？；]', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return {"average_length": 0, "short_ratio": 0, "long_ratio": 0}
        
    lengths = [len(s) for s in sentences]
    avg_len = sum(lengths) / len(lengths)
    
    # 定义短句<10字，长句>30字
    short_sentences = [l for l in lengths if l < 10]
    long_sentences = [l for l in lengths if l > 30]
    
    return {
        "average_length": round(avg_len, 2),
        "short_ratio": round(len(short_sentences) / len(sentences), 2),
        "long_ratio": round(len(long_sentences) / len(sentences), 2),
        "total_sentences": len(sentences)
    }

def extract_dialogues(text: str) -> List[str]:
    """
    提取文本中的所有对话内容
    
    Args:
        text: 输入文本
        
    Returns:
        List[str]: 对话列表
    """
    # 匹配双引号或书名号内的内容（根据中文网文习惯，通常是双引号）
    dialogues = re.findall(r'“([^”]+)”', text)
    return dialogues

def analyze_dialogue_ratio(text: str) -> float:
    """
    计算对话内容占全文的比例
    
    Args:
        text: 输入文本
        
    Returns:
        float: 对话占比 (0.0 - 1.0)
    """
    dialogues = extract_dialogues(text)
    dialogue_len = sum(len(d) for d in dialogues)
    total_len = len(text)
    
    if total_len == 0:
        return 0.0
        
    return round(dialogue_len / total_len, 2)
