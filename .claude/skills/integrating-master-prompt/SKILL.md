---
name: integrating-master-prompt
description: Use when user says "整合主提示词" - scans dimension reports, generates execution plan file, lets user choose execution method
---

# 整合主提示词

## Overview

扫描维度报告 → 生成执行计划文件 → 用户选择执行方式。

**核心原则**：先规划后执行，计划文件是真正可执行的，不是模板。

**触发词**：`整合主提示词`

## 执行流程

当用户说"整合主提示词"时，严格按以下步骤执行：

### Step 1: 自动获取 work_id 和版本号

**不要问用户**，从上下文自动获取：

1. **work_id**：从当前对话上下文获取（刚执行完维度分析的那个作品）
2. **版本号**：自动计算

```bash
# 查找最新版本号
ls workspace/master_prompt/{work_id}/*.md | grep -oP 'v\d+' | sort -V | tail -1
# 新版本 = 最新版本 + 1
```

如果上下文中没有 work_id（用户直接说"整合主提示词"而没有先执行维度分析），才询问。

### Step 2: 动态扫描维度报告

扫描 `workspace/dimension_analysis/{work_id}/` 下所有维度报告，自动去重取最新版本。

**执行命令**：

```bash
# 列出所有 .md 文件
ls workspace/dimension_analysis/{work_id}/*.md

# 统计行数
wc -l workspace/dimension_analysis/{work_id}/*.md
```

**处理规则**：

1. **排除辅助文件**：跳过 `batch*_summary.md`、`dimension_selection_*`
2. **自动去重**：同一维度有多个版本时（如 `style_dimension_v2` 和 `style_dimension_v4`），只保留版本号最大的
3. **提取维度名**：从文件名中提取维度标识（如 `neural_dimension_v6_20260226.md` → `neural_dimension`）

**输出格式**（展示给用户）：

```
已发现维度报告（{work_id}）：

  维度                    最新版本  行数    文件
  wittgenstein_analysis   v1       XXX行   wittgenstein_analysis_v1_20260210.md
  neural_dimension        v6       XXX行   neural_dimension_v6_20260226.md
  narrative_dimension     v3       XXX行   narrative_dimension_v3_20260226.md
  ...

合计：{N} 个维度，{总行数} 行
```

### Step 3: 按映射表分配到 Part

根据 Step 2 的扫描结果，按以下映射表将维度报告分配到 3 个 Part：

**维度→Part 映射表**：

| Part | 维度 | 生成内容 |
|:---|:---|:---|
| Part 1（规则层） | `wittgenstein_analysis` + `style_dimension` + `instinct_dimension` | 元数据+创作原则+禁止必须+场景约束+职业约束 |
| Part 2（参数层） | `rhythm_dimension` + `narrative_dimension` + `power_dimension` | 整合参数+冲突解决+规则检查 |
| Part 3（蓝图层） | `neural_dimension` + `emotion_dimension` + `recognition_dimension` + `justice_dimension` + `drama_dimension` + `desire_dimension` + `identity_dimension` + `archetype_dimension` + `ritual_dimension` + `space_dimension` + `time_dimension` + `body_dimension` + `game_dimension` + `myth_dimension` | 导语+章节+高潮+结尾蓝图 |

**Fallback 规则**：扫描到但不在映射表中的维度 → 自动归入 Part 3（蓝图层最宽泛，兼容性最好）。

**维护说明**：新增维度时在映射表中加一行即可。不加也不会漏（走 fallback），只是可能不在最优的 Part 里。

**如果有 batch_summary.md**：优先使用 summary 文件，减少读取量。

### Step 3.5: 完备性校验（强制）

将 Step 2 扫描到的维度列表与 Step 3 的分配结果做交叉校验。

**输出格式**（展示给用户）：

```
完备性校验报告：

✅ 已分配（{已分配数}/{已扫描数}）：
  Part 1: wittgenstein_analysis_v1, style_dimension_v4, instinct_dimension_v1
  Part 2: rhythm_dimension_v4, narrative_dimension_v3, power_dimension_v3
  Part 3: neural_dimension_v6, emotion_dimension_v1, ...

⚠️ 未在映射表中（走 fallback → Part 3）：
  （列表或"无"）

❌ 扫描到但未分配：
  （列表或"无"——理论上不会出现，因为有 fallback）

校验结果：PASS / WARN / FAIL
```

**校验规则**：
- `已分配数 == 已扫描数` 且无 fallback → **PASS**，继续执行
- `已分配数 == 已扫描数` 但有 fallback → **WARN**，继续执行，提示用户后续更新映射表
- `已分配数 < 已扫描数` → **FAIL**，停止并报错

**校验结果写��计划文件**：在计划文件的头部统计区域追加完备性校验结果。

### Step 4: 生成执行计划文件

**必须执行**：使用 Write 工具创建计划文件。

文件路径：`docs/plans/{YYYY-MM-DD}-{work_id}-master-prompt-v{n}.md`

**计划文件内容**（用真实数据填充，不是占位符）：

```markdown
# {work_id} 主提示词 v{n} 整合计划

> **执行指令**：新会话中输入"执行计划 {此文件路径}"

**目标**：整合维度报告，生成主提示词 v{n}

**维度报告统计**：
- 总文件数：{实际数量}
- 总行数：{实际行数}
- 预估主提示词：{预估行数} 行
- **完备性校验**：{PASS/WARN/FAIL}
  - 已分配：{N} 个维度
  - Fallback：{列表或"无"}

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
- **使用 TodoWrite 更新任务状态**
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

## Task 1: 生成 Part 1（规则层）

**执行方式**：使用 Task 工具调用 `meta-integrator` subagent

**调用示例**：
```
Task(
  subagent_type="meta-integrator",
  description="Generate Part 1",
  prompt="Generate Part 1 (rule layer) for {work_id} v{n}.

  Dimension reports to read:
  {Part 1 分配到的所有维度报告文件路径列表}

  Output file: workspace/master_prompt/{work_id}/v{n}_part1.md

  Follow the Part 1 template in your instructions."
)
```

**subagent 会自动**：
1. 读取指定的维度报告
2. 读取 meta_integrator v12 详细逻辑
3. 生成 Part 1 内容（元数据、创作原则、禁止/必须行为、场景载体约束、职业约束）
4. 使用 Write 工具创建文件（如果 >50 行，先 Write 前50行，再用 Bash heredoc 追加）
5. 验证行数并显示进度

**预期输出**：
```
✅ Task 1 完成：Part 1 已生成（XXX行）
```

---

## Task 2: 生成 Part 2（参数层）

**执行方式**：使用 Task 工具调用 `meta-integrator` subagent

**调用示例**：
```
Task(
  subagent_type="meta-integrator",
  description="Generate Part 2",
  prompt="Generate Part 2 (parameter layer) for {work_id} v{n}.

  Dimension reports to read:
  {Part 2 分配到的所有维度报告文件路径列表}

  Output file: workspace/master_prompt/{work_id}/v{n}_part2.md

  Follow the Part 2 template in your instructions."
)
```

**subagent 会自动**：
1. 读取指定的维度报告
2. 生成 Part 2 内容（整合参数摘要、递进模式参数、悬念管理参数、冲突解决记录、规则传达检查）
3. 使用 Write 工具创建文件（如果 >50 行，先 Write 前50行，再用 Bash heredoc 追加）
4. 验证行数并显示进度

**预期输出**：
```
✅ Task 2 完成：Part 2 已生成（XXX行）
```

---

## Task 3: 生成 Part 3（蓝图层）

**执行方式**：使用 Task 工具调用 `meta-integrator` subagent

**调用示例**：
```
Task(
  subagent_type="meta-integrator",
  description="Generate Part 3",
  prompt="Generate Part 3 (blueprint layer) for {work_id} v{n}.

  Dimension reports to read:
  {Part 3 分配到的所有维度报告文件路径列表}

  Output file: workspace/master_prompt/{work_id}/v{n}_part3.md

  Follow the Part 3 template in your instructions."
)
```

**subagent 会自动**：
1. 读取指定的维度报告
2. 生成 Part 3 内容（导语蓝图、章节蓝图、高潮蓝图、结尾蓝图）
3. 先 Write 文件头部（约50行），然后用 Bash heredoc 追加剩余内容
4. 验证行数并显示进度

**预期输出**：
```
✅ Task 3 完成：Part 3 已生成（XXX行）
```

---

## Task 4: 拼接最终文件

**命令**：
```bash
cd workspace/master_prompt/{work_id}
cat v{n}_part1.md v{n}_part2.md v{n}_part3.md > {work_id}_master_prompt_v{n}.md
wc -l {work_id}_master_prompt_v{n}.md
```

**验证**：最终文件行数 ≈ part1 + part2 + part3

---

## Task 5: 清理临时文件

**命令**：
```bash
rm workspace/master_prompt/{work_id}/v{n}_part1.md
rm workspace/master_prompt/{work_id}/v{n}_part2.md
rm workspace/master_prompt/{work_id}/v{n}_part3.md
```

**说明**：清理临时 Part 文件，保持目录整洁。

**预期输出**：
```
✅ Task 5 完成：临时文件已清理
```

---

### Step 5: 预估规模并推荐执行方式

根据维度报告总行数：

| 维度报告总行数 | 预估主提示词 | 推荐执行方式 |
|:---|:---|:---|
| <3000行 | <400行 | 当前会话直接执行 |
| 3000-6000行 | 400-800行 | subagent 后台执行 |
| >6000行 | >800行 | **新会话执行**（能看进度） |

### Step 6: 向用户展示选择

```
计划已保存到：docs/plans/{filename}.md

维度报告：{X} 行 → 预估主提示词：{Y} 行

执行方式：

1. **当前会话 subagent**
   - 3个并行 subagent 生成 Part1/2/3
   - 后台执行，完成后通知
   - 缺点：看不到进度

2. **新会话执行**（推荐：{如果>6000行}）
   - 开新对话框，输入：执行计划 docs/plans/{filename}.md
   - 每步都能看到进度
   - 中断后可从断点继续

选哪个？
```

### Step 7A: 如果用户选"当前会话 subagent"

并行启动3个 subagent：

```python
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part1规则层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 1，生成 Part 1"
)
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part2参数层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 2，生成 Part 2"
)
Task(
  subagent_type="general-purpose",
  description="生成v{n} Part3蓝图层",
  run_in_background=True,
  prompt="读取计划文件 docs/plans/{filename}.md，执行 Task 3，生成 Part 3"
)
```

等待完成后执行 Task 4（拼接）。

### Step 7B: 如果用户选"新会话执行"

告诉用户：

```
请开一个新的 Claude Code 会话，输入：

执行计划 docs/plans/{filename}.md

新会话会读取计划，按 Task 1 → 2 → 3 → 4 顺序执行。
每完成一个 Task 会报告进度。
```

## 断点续传

如果执行中断，检查哪些 part 文件已存在：

```bash
ls workspace/master_prompt/{work_id}/v{n}_part*.md
```

- part1 存在 → 从 Task 2 继续
- part1 + part2 存在 → 从 Task 3 继续
- 三个都存在 → 执行 Task 4（拼接）

## 与 CLAUDE.md Skill 3 的关系

本 skill 替换 CLAUDE.md 中的 Skill 3（整合主提示词）：
- 旧版：直接启动 subagent，用户看不到进度
- 新版：先生成计划文件，用户选择执行方式，支持断点续传

---

## 执行计划时的技术约束与最佳实践

### 问题回顾（2026-03-01）

在执行 micang v18 整合时，遇到以下问题导致浪费 1+ 小时：

**问题现象**：
- 连续多次调用工具但未提供必需参数
- `Bash` 工具调用缺少 `command` 参数
- `Edit` 工具调用缺少 `file_path`、`old_string`、`new_string` 参数
- 导致连续失败，无法追加内容到文件

**根本原因**：
- 在思考如何追加内容时，忘记在工具调用中填写参数
- 尝试多种方法（Write、Edit、Bash）但每次都构造错误

### 最佳实践（强制执行）

#### 1. 追加大量内容到文件

**✅ 正确方法**：使用 Bash heredoc 语法

```bash
cat >> "path/to/file.md" << 'EOF'
[大量内容，可以几千行]
EOF
```

**优点**：
- 一次性追加任意长度内容
- 不需要找 old_string
- 语法简单，不易出错

**❌ 错误方法**：使用 Edit 工具追加

```python
Edit(
  file_path="...",
  old_string="文件末尾的某段文字",  # 需要精确匹配，容易出错
  new_string="文件末尾的某段文字\n[新内容]"  # 需要重复 old_string
)
```

**问题**：
- 需要精确匹配文件末尾内容
- 如果文件末尾有空行或格式问题，匹配失败
- 不适合追加大量内容

#### 2. 拼接多个文件

**✅ 正确方法**：使用 cat 直接拼接

```bash
cat "file1.md" "file2.md" "file3.md" > "final.md"
```

**优点**：
- 一条命令完成
- 不需要读取文件内容
- 速度快，不易出错

**❌ 错误方法**：分别读取再 Write

```python
# 读取 file1
content1 = Read("file1.md")
# 读取 file2
content2 = Read("file2.md")
# 读取 file3
content3 = Read("file3.md")
# 拼接后写入
Write("final.md", content1 + content2 + content3)
```

**问题**：
- 需要多次工具调用
- 如果文件很大，可能超出上下文限制
- 容易在中间步骤出错

#### 3. 工具调用检查清单

**每次调用工具前，必须检查**：

- [ ] 所有必需参数都已填写
- [ ] 参数值不是占位符（如 `[content]`、`TODO`）
- [ ] 文件路径使用绝对路径或正确的相对路径
- [ ] 如果是 Bash 命令，`command` 参数已填写完整命令

**常见错误示例**：

```python
# ❌ 错误：缺少 command 参数
Bash()

# ❌ 错误：缺少必需参数
Edit()

# ❌ 错误：参数是占位符
Write(file_path="output.md", content="[TODO: 填写内容]")

# ✅ 正确：所有参数完整
Bash(command="wc -l file.md", description="统计行数")
```

#### 4. 执行计划时的进度显示

**必须做**：
- 每完成一个 Task，立即告知用户
- 使用 TodoWrite 更新任务状态
- 显示文件行数等可量化指标

**格式示例**：

```
✅ Task 1 完成：Part 1 已生成（280行）
⏳ Task 2 进行中：正在生成 Part 2...
```

**禁止**：
- 长时间无输出
- 连续失败后不解释原因
- 完成后不显示结果统计

#### 5. 分段写入策略（可选）

如果单次 heredoc 内容过长（>5000行），可以分段追加：

```bash
# 第一段
cat >> "file.md" << 'EOF'
[第一部分内容，约2000行]
EOF

# 第二段
cat >> "file.md" << 'EOF'
[第二部分内容，约2000行]
EOF

# 第三段
cat >> "file.md" << 'EOF'
[第三部分内容，约1000行]
EOF
```

**优点**：
- 降低单次工具调用的复杂度
- 每段完成后可以验证
- 如果中断，可以从断点继续

### 执行计划时的强制规则

1. **优先使用 Bash heredoc 追加内容**，不要用 Edit 工具
2. **优先使用 cat 拼接文件**，不要分别读取再写入
3. **每次工具调用前检查参数完整性**
4. **实时显示进度**，不要长时间无输出
5. **如果连续失败 3 次，停下来分析原因**，不要盲目重试
