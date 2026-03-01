# Skill 3 动态扫描 实施计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 改造 Skill 3 的维度报告分配机制，从硬编码改为动态扫描+映射表+完备性校验，确保所有维度报告都被纳入整合。

**Architecture:** 只改两个配置文件（SKILL.md + CLAUDE.md），meta-integrator 不需要改。核心变化在 Step 2/3，新增 Step 3.5。

**设计文档:** `docs/plans/2026-03-01-skill3-dynamic-scan-design.md`

---

### Task 1: 重写 SKILL.md Step 2（动态扫描）

**Files:**
- Modify: `.claude/skills/integrating-master-prompt/SKILL.md:35-50`

**Step 1: 替换 Step 2 内容**

将原来的简单 `ls` + `wc -l` 替换为动态扫描逻辑。

用 Edit 工具，old_string 为 SKILL.md 第 35-50 行（从 `### Step 2: 扫描维度报告` 到 `- 总行数`），new_string 为：

```markdown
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
```

**Step 2: 验证**

Read SKILL.md，确认 Step 2 内容已替换，格式正确。

---

### Task 2: 重写 SKILL.md Step 3（映射表+分配）

**Files:**
- Modify: `.claude/skills/integrating-master-prompt/SKILL.md:52-62`

**Step 1: 替换 Step 3 内容**

用 Edit 工具，old_string 为 SKILL.md 第 52-62 行（从 `### Step 3: 分配维度报告到 Part` 到 `**如果有 batch_summary.md**` 那行），new_string 为：

```markdown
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
```

**Step 2: 验证**

Read SKILL.md，确认 Step 3 内容已替换。

---

### Task 3: 新增 SKILL.md Step 3.5（完备性校验）

**Files:**
- Modify: `.claude/skills/integrating-master-prompt/SKILL.md`（在 Step 3 之后、Step 4 之前插入）

**Step 1: 在 Step 3 末尾和 Step 4 开头之间插入**

用 Edit 工具，old_string 为 `### Step 4: 生成执行计划文件`，new_string 为：

```markdown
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

**校验结果写入计划文件**：在计划文件的头部统计区域追加完备性校验结果。

### Step 4: 生成执行计划文件
```

**Step 2: 验证**

Read SKILL.md，确认 Step 3.5 已插入在正确位置。

---

### Task 4: 更新 SKILL.md 计划模板中的 Task 1/2/3 读取文件列表

**Files:**
- Modify: `.claude/skills/integrating-master-prompt/SKILL.md:86-165`

**Step 1: 更新 Task 1 的读取文件**

将 Task 1 的 `**读取文件**` 部分从硬编码改为动态引用：

old_string:
```
**读取文件**：
- {实际的 style_dimension 文件路径}
- {实际的 instinct_dimension 文件路径}
```

new_string:
```
**读取文件**（从 Step 3 分配结果动态填充）：
- {Part 1 分配到的所有维度报告文件路径，从扫描结果获取}
```

**Step 2: 更新 Task 2 的读取文件**

同理，将 Task 2 的读取文件从硬编码改为动态引用：

old_string:
```
**读取文件**：
- {实际的 rhythm_dimension 文件路径}
- {实际的 narrative_dimension 文件路径}
- {实际的 power_dimension 文件路径}
```

new_string:
```
**读取文件**（从 Step 3 分配结果动态填充）：
- {Part 2 分配到的所有维度报告文件路径，从扫描结果获取}
```

**Step 3: 更新 Task 3 的读取文件**

old_string:
```
**读取文件**：
- {实际的 neural_dimension 文件路径}
- {实际的 emotion_dimension 文件路径}
- {实际的其他维度文件路径...}
- 或使用：{batch3_summary.md 路径}（如果存在）
```

new_string:
```
**读取文件**（从 Step 3 分配结果动态填充）：
- {Part 3 分配到的所有维度报告文件路径，从扫描结果获取}
- 如果有 batch_summary.md，优先使用
```

**Step 4: 在计划模板头部统计区追加完备性校验结果**

在计划模板的 `**维度报告统计**` 区块末尾追加：

```
**完备性校验**：{PASS/WARN/FAIL}
- 已分配：{N} 个维度
- Fallback：{列表或"无"}
```

**Step 5: 验证**

Read SKILL.md 全文，确认所有 Task 的读取文件列表已改为动态引用。

---

### Task 5: 更新 CLAUDE.md Skill 3 描述

**Files:**
- Modify: `CLAUDE.md`（Skill 3 章节）

**Step 1: 找到 CLAUDE.md 中 Skill 3 的 Step 3 分配表**

用 Grep 搜索 `分配维度报告到 Part` 或 `style_dimension + instinct_dimension`。

**Step 2: 替换分配表描述**

将 CLAUDE.md 中 Skill 3 的操作步骤第 3 点（`按固定方案分配 3 个 Part`）替换为：

```
3. 按映射表分配到 3 个 Part（映射表定义在 SKILL.md 中），未知维度 fallback 到 Part 3
4. **完备性校验**（强制）：扫描结果 vs 分配结果做 diff，差异为 0 才通过
```

**Step 3: 验证**

Read CLAUDE.md 对应章节，确认更新正确。

**Step 4: Commit**

```bash
git add .claude/skills/integrating-master-prompt/SKILL.md CLAUDE.md
git commit -m "feat: Skill 3 动态扫描+映射表+完备性校验，替代硬编码分配"
```
