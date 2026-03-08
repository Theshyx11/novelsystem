"""
LLM接口技能库
封装与大模型交互的通用接口
"""

from typing import List, Dict, Any, Optional

# 模拟 LLM 调用，实际项目中应替换为真实的 API 调用 (如 OpenAI, Anthropic)
def call_llm(
    system_prompt: str, 
    user_prompt: str, 
    model: str = "claude-3-5-sonnet",
    temperature: float = 0.7
) -> str:
    """
    调用 LLM 生成文本
    
    Args:
        system_prompt: 系统提示词
        user_prompt: 用户输入
        model: 模型名称
        temperature: 温度参数
        
    Returns:
        str: 生成的文本
    """
    print(f"--- Calling LLM ({model}) ---")
    print(f"System: {system_prompt[:50]}...")
    print(f"User: {user_prompt[:50]}...")
    
    # 这里只是一个占位符，实际运行时需要接入 API
    return "LLM Response Placeholder"

def generate_chapter(
    master_prompt: str, 
    chapter_number: int, 
    prev_chapter_summary: Optional[str] = None
) -> str:
    """
    专门用于生成章节的函数
    
    Args:
        master_prompt: 主生成提示词
        chapter_number: 章节号
        prev_chapter_summary: 前情提要
        
    Returns:
        str: 章节内容
    """
    user_input = f"请生成第 {chapter_number} 章。"
    if prev_chapter_summary:
        user_input += f"\n\n前情提要：\n{prev_chapter_summary}"
        
    return call_llm(
        system_prompt=master_prompt,
        user_prompt=user_input,
        temperature=0.8 # 创作需要较高的创造性
    )
