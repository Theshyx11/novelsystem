# micang 主提示词 v1 整合计划

> **执行指令**：新会话中输入"执行计划 docs/plans/2026-03-05-micang-master-prompt-v1.md"

**目标**：整合维度报告，生成主提示词 v1

**维度报告统计**：
- 总文件数：13个维度
- 总行数：10107行（有效报告）
- 预估主提示词：1500行
- **完备性校验**：PASS
  - 已分配：13个维度 × 3层 = 39个内容块
  - 三层架构完整：13/13
  - Fallback：无

**维度列表**（按dimension_order排序）：

| 维度 | 版本 | 路径 |
|:---|:---|:---|
| neural | v11 | extracted/neural/v11/ |
| narrative | v7 | extracted/narrative/v7/ |
| style | v9 | extracted/style/v9/ |
| rhythm | v7 | extracted/rhythm/v7/ |
| emotion | v4 | extracted/emotion/v4/ |
| power | v6 | extracted/power/v6/ |
| recognition | v4 | extracted/recognition/v4/ |
| identity | v4 | extracted/identity/v4/ |
| justice | v4 | extracted/justice/v4/ |
| drama | v4 | extracted/drama/v4/ |
| desire | v4 | extracted/desire/v4/ |
| ritual | v4 | extracted/ritual/v4/ |
| instinct | v4 | extracted/instinct/v4/ |

---

## ⚠️ 执行约束（强制遵守）

### 工具使用规则

1. **追加内容到文件**：
   - ✅ **必须使用** Bash heredoc 语法：
     ```bash
     cat >> "path/to/file.md" << 'EOF'
     [内容，可以几千行]
     EOF
     ```
   - ❌ **禁止使用** Edit 工具追加（需要精确匹配 old_string，容易出错）

2. **拼接多个文件**：
   - ✅ **必须使用** cat 命令：
     ```bash
     cat "file1.md" "file2.md" "file3.md" > "final.md"
     ```
   - ❌ **禁止** 分别读取再 Write（容易超出上下文限制）

3. **工具调用检查清单**（每次调用前必须检查）：
   - [ ] 所有必需参数都已填写
   - [ ] 参数值不是占位符（如 `[content]`、`TODO`）
   - [ ] 文件路径正确
   - [ ] 如果是 Bash 命令，`command` 参数已填写完整

### 进度显示要求

- **每完成一个 Task，立即告知用户**
- **显示文件行数等可量化指标**

格式示例：
```
✅ Task 1 完成：Part 1 已生成（280行）
⏳ Task 2 进行中：正在生成 Part 2...
```

### 错误处理规则

- **如果连续失败 3 次，停下来分析原因**，不要盲目重试
- **每次失败后，检查是否违反了上述工具使用规则**

---

## Task 1: 生成 Part 1（核心机制）

**执行方式**：使用 Agent 工具调用 `meta-integrator` subagent

**调用示例**：
```
Agent(
  subagent_type="meta-integrator",
  description="生成v1 Part1核心机制",
  prompt="""你是元整合器v15。任务：生成Part 1（核心机制清单）。

输入路径（优先级）：
1. 优先：workspace/dimension_analysis/micang/extracted/{dimension}/v{n}/layer3.md
2. 兼容：workspace/dimension_analysis/micang/{dimension}_dimension_v{n}_20260305.md（提取Layer 3章节）

拼接顺序：严格按照 workspace/project_config.json 的 dimension_order 字段顺序拼接
- 顺序：neural → narrative → style → rhythm → emotion → power → recognition → identity → justice → drama → desire → ritual → instinct

提取内容：
1. 机制公式（如：压缩比 = 完整叙事长度 / 实际文本长度）
2. 验证方法（如：压缩比≥60%，解码成本≤3/10）
3. 触发条件（如：载体描述出现时）
4. 失效标志（如：读者无法解码载体含义）

整合逻辑：
1. 识别冲突机制（如"快节奏"vs"慢节奏"）
2. 按优先级排序（核心机制>辅助机制）
3. 生成融合公式（如"快节奏主导，局部慢节奏调节"）

输出文件：workspace/master_prompt/micang/v1_part1.md
"""
)
```

**subagent 会自动**：
1. 读取所有维度报告
2. 提取每个报告的 Layer 3（哲学机制层）
3. 识别机制冲突并生成融合公式
4. 生成 Part 1 内容（机制公式+验证方法+触发条件+失效标志+冲突解决）
5. 使用 Write 工具创建文件（如果 >50 行，先 Write 前50行，再用 Bash heredoc 追加）
6. 验证行数并显示进度

**预期输出**：
```
✅ Task 1 完成：Part 1 已生成（XXX行）
```

---

## Task 2: 生成 Part 2（实现参考）

**执行方式**：使用 Agent 工具调用 `meta-integrator` subagent

**调用示例**：
```
Agent(
  subagent_type="meta-integrator",
  description="生成v1 Part2实现参考",
  prompt="""你是元整合器v15。任务：生成Part 2（实现参考库）。

输入路径（优先级）：
1. 优先：workspace/dimension_analysis/micang/extracted/{dimension}/v{n}/layer2.md
2. 兼容：workspace/dimension_analysis/micang/{dimension}_dimension_v{n}_20260305.md（提取Layer 2章节）

拼接顺序：严格按照 workspace/project_config.json 的 dimension_order 字段顺序拼接

提取内容：
1. 实现模式（implementation patterns）
2. 场景模板（scene templates）
3. 正例反例（positive/negative examples）
4. 失败案例（failure cases）
5. 替代方案（alternative solutions）

整合逻辑：
1. 按场景类型分组（开篇/冲突/高潮/结尾）
2. 提供多方案选择（Plan A/B/C）
3. 标注失败案例（避免陷阱）

输出文件：workspace/master_prompt/micang/v1_part2.md
"""
)
```

**subagent 会自动**：
1. 读取所有维度报告
2. 提取每个报告的 Layer 2（实现模式层）
3. 按场景类型分组并提供多方案选择
4. 生成 Part 2 内容（实现模式+场景模板+正例反例+失败案例+替代方案）
5. 使用 Write 工具创建文件（如果 >50 行，先 Write 前50行，再用 Bash heredoc 追加）
6. 验证行数并显示进度

**预期输出**：
```
✅ Task 2 完成：Part 2 已生成（XXX行）
```

---

## Task 3: 生成 Part 3（禁止清单）

**执行方式**：使用 Agent 工具调用 `meta-integrator` subagent

**调用示例**：
```
Agent(
  subagent_type="meta-integrator",
  description="生成v1 Part3禁止清单",
  prompt="""你是元整合器v15。任务：生成Part 3（禁止清单）。

输入路径（优先级）：
1. 优先：workspace/dimension_analysis/micang/extracted/{dimension}/v{n}/layer1.md
2. 兼容：workspace/dimension_analysis/micang/{dimension}_dimension_v{n}_20260305.md（提取Layer 1章节）

拼接顺序：严格按照 workspace/project_config.json 的 dimension_order 字段顺序拼接

提取内容：
1. 禁止行为（prohibited behaviors）
2. 违反后果（violation consequences）
3. 检测方法（detection methods）

整合逻辑：
1. 去重重复的禁止项
2. 按严重程度排序（致命错误>风格问题）
3. 添加后果描述

输出文件：workspace/master_prompt/micang/v1_part3.md
"""
)
```

**subagent 会自动**：
1. 读取所有维度报告
2. 提取每个报告的 Layer 1（表层禁止层）
3. 去重并按严重程度排序
4. 生成 Part 3 内容（禁止行为+违反后果+检测方法）
5. 使用 Write 工具创建文件（如果 >50 行，先 Write 前50行，再用 Bash heredoc 追加）
6. 验证行数并显示进度

**预期输出**：
```
✅ Task 3 完成：Part 3 已生成（XXX行）
```

---

## Task 4: 拼接最终文件

**命令**：
```bash
cd workspace/master_prompt/micang
cat v1_part1.md v1_part2.md v1_part3.md > micang_master_prompt_v1.md
wc -l micang_master_prompt_v1.md
```

**验证**：最终文件行数 ≈ part1 + part2 + part3

---

## Task 5: 清理临时文件

**命令**：
```bash
rm workspace/master_prompt/micang/v1_part1.md
rm workspace/master_prompt/micang/v1_part2.md
rm workspace/master_prompt/micang/v1_part3.md
```

**说明**：清理临时 Part 文件，保持目录整洁。

**预期输出**：
```
✅ Task 5 完成：临时文件已清理
```

---

## Task 6: 生成元数据文件

**目的**：记录版本信息、维度配置、冲突关系，支持智能增量更新。

**命令**：
```bash
cat > workspace/master_prompt/micang/micang_master_prompt_v1_meta.json << 'EOF'
{
  "version": "v1",
  "work_id": "micang",
  "created_at": "2026-03-05",
  "dimensions": {
    "neural": {"version": "v11", "path": "extracted/neural/v11/"},
    "narrative": {"version": "v7", "path": "extracted/narrative/v7/"},
    "style": {"version": "v9", "path": "extracted/style/v9/"},
    "rhythm": {"version": "v7", "path": "extracted/rhythm/v7/"},
    "emotion": {"version": "v4", "path": "extracted/emotion/v4/"},
    "power": {"version": "v6", "path": "extracted/power/v6/"},
    "recognition": {"version": "v4", "path": "extracted/recognition/v4/"},
    "identity": {"version": "v4", "path": "extracted/identity/v4/"},
    "justice": {"version": "v4", "path": "extracted/justice/v4/"},
    "drama": {"version": "v4", "path": "extracted/drama/v4/"},
    "desire": {"version": "v4", "path": "extracted/desire/v4/"},
    "ritual": {"version": "v4", "path": "extracted/ritual/v4/"},
    "instinct": {"version": "v4", "path": "extracted/instinct/v4/"}
  },
  "conflicts": {}
}
