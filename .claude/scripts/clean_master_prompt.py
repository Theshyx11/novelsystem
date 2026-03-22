#!/usr/bin/env python3
"""清理主提示词中的对标案例分析部分"""

import sys
import re

def clean_master_prompt(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. 删除"对标案例分析"部分
    pattern1 = r'\*\*对标案例分析\*\*[：:][^\n]*\n(.*?)\n\*\*为什么有效\*\*'
    cleaned = re.sub(pattern1, '\n**为什么有效**', content, flags=re.DOTALL)

    pattern2 = r'\*\*对标案例分析\*\*[：:][^\n]*\n(.*?)(?=\n##)'
    cleaned = re.sub(pattern2, '\n', cleaned, flags=re.DOTALL)

    pattern3 = r'  对标案例分析:[^\n]*\n(.*?)(?=\n  为什么有效|## )'
    cleaned = re.sub(pattern3, '\n', cleaned, flags=re.DOTALL)

    # 2. 删除"删除测试分析"及其内容
    pattern4 = r'\*\*删除测试分析\*\*[：:][^\n]*\n(.*?)(?=\n\*\*为什么有效|## )'
    cleaned = re.sub(pattern4, '\n', cleaned, flags=re.DOTALL)

    # 3. 删除所有代码块（包含对标作品文本）
    pattern5 = r'```[^\n]*\n(.*?)```'
    cleaned = re.sub(pattern5, '', cleaned, flags=re.DOTALL)

    # 4. 删除"高密度段落示例"
    pattern6 = r'\*\*高密度段落示例.*?\*\*[：:][^\n]*\n(.*?)(?=\n\*\*删除测试结果|## )'
    cleaned = re.sub(pattern6, '\n', cleaned, flags=re.DOTALL)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(cleaned)

    print(f"[OK] Cleaned successfully")
    print(f"Input: {input_file}")
    print(f"Output: {output_file}")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("用法: python clean_master_prompt.py <输入文件> <输出文件>")
        sys.exit(1)

    clean_master_prompt(sys.argv[1], sys.argv[2])
