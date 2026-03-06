#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 清理临时文件并重命名最终文件

import os
import shutil

base_dir = "E:/novelprintmoney/workspace/dimension_analysis/micang"

# 重命名最终文件
final_file = os.path.join(base_dir, "desire_dimension_v4_20260305_final.md")
target_file = os.path.join(base_dir, "desire_dimension_v4_20260305.md")

if os.path.exists(final_file):
    # 如果目标文件已存在，先删除
    if os.path.exists(target_file):
        os.remove(target_file)
    # 重命名
    shutil.move(final_file, target_file)
    print(f"重命名完成：{target_file}")

# 清理临时文件
temp_files = [
    "desire_dimension_v4_part2.tmp",
    "desire_dimension_v4_part3.tmp",
    "desire_dimension_v4_part4.tmp",
    "merge_desire_v4.py",
    "extract_layers_v4.py"
]

for temp_file in temp_files:
    temp_path = os.path.join(base_dir, temp_file)
    if os.path.exists(temp_path):
        os.remove(temp_path)
        print(f"删除临时文件：{temp_file}")

print("清理完成！")
