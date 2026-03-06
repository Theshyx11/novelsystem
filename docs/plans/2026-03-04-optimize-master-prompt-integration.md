# 优化主提示词整合流程 - 实施计划

**创建日期**: 2026-03-04
**方案**: 预处理+缓存+模块化架构
**预期优化**: 整合耗时从20分钟降至2-5分钟

---

## 问题背景

### 当前痛点

1. **整合耗时长**：整合主提示词需要20分钟
   - 读取11个维度报告（共9000行）
   - 分3批提取Layer 3/2/1
   - 每批5-8分钟

2. **无增量更新**：迭代单个维度后仍需全量重整合
   - 即使只改了1个维度，也要重新处理全部11个
   - 浪费大量时间

3. **重复工作**：每次整合都重新提取Layer
   - 提取逻辑重复执行
   - 没有缓存机制

### 影响

- 迭代效率低下
- 开发体验差
- 阻碍快速验证

---

## 解决方案

### 核心思路

**预处理+缓存+模块化**：
1. 维度分析时自动提取Layer 3/2/1并缓存
2. 整合时直接读取缓存（33个小文件）
3. 增量更新时只替换变化的维度

### 文件结构（重新设计）

```
workspace/
├── dimension_analysis/micang/
│   ├── neural_dimension_v10_20260304.md  # 完整报告
│   └── extracted/                         # 缓存目录（层级结构）
│       ├── neural/
│       │   ├── v10/
│       │   │   ├── layer3.md
│       │   │   ├── layer2.md
│       │   │   └── layer1.md
│       │   └── v11/（未来版本）
│       │       ├── layer3.md
│       │       ├── layer2.md
│       │       └── layer1.md
│       ├── narrative/
│       │   └── v6/
│       │       ├── layer3.md
│       │       ├── layer2.md
│       │       └── layer1.md
│       └── ...（11个维度）
│
└── master_prompt/micang/
    ├── micang_master_prompt_v22.md       # 融合版
    └── micang_master_prompt_v22_meta.json # 元数据
```

**关键改进**：
1. **extracted/改为层级结构**：维度名→版本号→layer文件
2. **取消source_modules/**：冗余，直接从extracted/读取
3. **元数据记录当前版本**：指向extracted/中的具体路径

---

## 工作流程

### 场景1：首次分析

```
执行维度分析（11个agent）
  → 每个agent自动输出：
     - 完整报告
     - extracted/（3个layer文件）

整合主提示词
  → 读取extracted/（根据维度数量，最多57个文件：19维度×3层）
  → 拼接Part 1/2/3
  → 生成融合版主提示词
  → 生成元数据文件

耗时：分析15分钟 + 整合5分钟 = 20分钟
```

### 场景2：迭代单个维度

```
迭代agent（neural v10→v11）
  → 重跑分析
  → 自动输出extracted/neural/v11/layer*.md

增量更新
  → 更新元数据（neural版本号）
  → 重新拼接主提示词（读取元数据指定的版本）
  → 更新元数据

耗时：分析5分钟 + 更新2分钟 = 7分钟
```

### 场景3：迭代多个维度

```
迭代3个agent（如neural, narrative, style）
  → 重跑分析
  → 输出extracted/{dimension}/v{n}/

增量更新
  → 批量更新元数据（3个维度的版本号）
  → 重新拼接主提示词（读取元数据指定的版本）

耗时：分析15分钟 + 更新5分钟 = 20分钟
```

**关于"冲突"的说明（方案2：智能检测）**：
- 首次整合时，meta-integrator解决冲突并**记录冲突关系**到元数据
- 迭代时，检查更新的维度是否在冲突列表中：
  - **无冲突**：直接拼接（2分钟）
  - **有冲突**：只读取相关维度，重新检测冲突（5-8分钟）
- 避免全量重整合，只处理有冲突的维度

---

## 实施步骤

### 前置步骤：workspace清理与备份

**目标**：清理现有workspace，为重构做准备

#### 备份策略

**需要备份的**（有价值的历史数据）：
```bash
# 创建备份目录
mkdir workspace_backup_20260304

# 备份维度分析报告
cp -r workspace/dimension_analysis/micang workspace_backup_20260304/dimension_analysis_micang

# 备份主提示词
cp -r workspace/master_prompt/micang workspace_backup_20260304/master_prompt_micang

# 备份草稿
cp -r workspace/drafts/micang workspace_backup_20260304/drafts_micang

# 备份反馈
cp -r workspace/feedback/micang workspace_backup_20260304/feedback_micang
```

**需要保留的**（配置和文档）：
- `workspace/project_config.json`
- `workspace/golden_rules.md`
- `workspace/conversations/`（对话记录）
- `workspace/inspiration/`（灵感素材）

**可以删除的**（临时文件、中间产物）：
```bash
# 删除批次摘要
rm workspace/dimension_analysis/micang/batch*_summary.md

# 删除完成标记
rm workspace/dimension_analysis/micang/ANALYSIS_COMPLETE_*.md

# 删除旧版本维度报告（保留最新版本）
# 例如：保留v10，删除v1-v9
```

#### 清理步骤

```bash
# 1. 备份完成后，清空micang相关目录
rm -rf workspace/dimension_analysis/micang/*
rm -rf workspace/master_prompt/micang/*
rm -rf workspace/drafts/micang/*

# 2. 保留目录结构
mkdir -p workspace/dimension_analysis/micang/extracted
mkdir -p workspace/master_prompt/micang
mkdir -p workspace/drafts/micang

# 3. 验证备份完整性
ls workspace_backup_20260304/
```

---

### P0：核心功能（立即实施）

#### 步骤1：修改19个维度分析agent

**目标**：添加自动提取Layer的逻辑

**修改文件**（两个位置都要修改）：
1. `.claude/agents/` 下的19个agent配置文件（用于Task工具调用）
2. `subagents/dimension_analysis_layer/` 下的19个最新版本文件（agent的实际提示词）

**修改顺序**：先修改subagents/下的版本文件，再同步到.claude/agents/

**19个维度完整列表**：
- **Tier 1（5个）**：neural, narrative, style, rhythm, emotion
- **Tier 2（8个）**：power, recognition, identity, justice, drama, desire, archetype, ritual
- **Tier 2.5（1个）**：instinct
- **Tier 3（5个）**：space, time, body, game, myth

**修改内容**：在系统提示词末尾添加

```markdown
## 输出要求（新增）

完成分析后，执行以下步骤：

1. 保存完整报告到：
   workspace/dimension_analysis/{work_id}/{dimension}_dimension_v{n}_{date}.md

2. 自动提取Layer（层级结构）：
   - 创建目录：workspace/dimension_analysis/{work_id}/extracted/{dimension}/v{n}/
   - 读取完整报告
   - 提取"## Layer 3"章节 → 保存为 layer3.md
   - 提取"## Layer 2"章节 → 保存为 layer2.md
   - 提取"## Layer 1"章节 → 保存为 layer1.md

3. 验证：确认3个layer文件都已生成

**重要**：Layer章节标题必须严格使用以下格式（确保提取成功）：
- `## Layer 3: 哲学机制层`
- `## Layer 2: 实现模式层`
- `## Layer 1: 禁止清单层`

提取规则：
- 从匹配的标题开始，到下一个同级（##）或更高级（#）标题为止
- 包含标题行本身

示例输出结构：
workspace/dimension_analysis/micang/
├── neural_dimension_v10_20260304.md
└── extracted/
    └── neural/
        └── v10/
            ├── layer3.md
            ├── layer2.md
            └── layer1.md
```

**预估时间**：90分钟（每个agent 5分钟）

---

#### 步骤2：重新执行完整维度分析

**目标**：使用修改后的agent重新分析，生成新的层级结构

**执行方式**：
```
调用 dimension-analysis-team Skill
或手动调用11个维度agent
```

**预期输出**：
```
workspace/dimension_analysis/micang/extracted/
├── neural/v10/
├── narrative/v6/
├── style/v8/
├── rhythm/v6/
├── emotion/v3/
├── power/v5/
├── recognition/v3/
├── identity/v3/
├── justice/v3/
├── drama/v3/
├── desire/v3/
├── archetype/v3/
├── ritual/v3/
├── instinct/v3/
├── space/v1/
├── time/v1/
├── body/v1/
├── game/v1/
└── myth/v1/
```

**说明**：
- 实际使用的维度数量取决于作品类型和维特根斯坦分析结果
- Tier 1（5个）总是使用
- Tier 2（8个）根据语言游戏类型选择
- Tier 2.5（1个）跨游戏通用
- Tier 3（5个）通过fallback调用

**预估时间**：15-20分钟（根据实际使用的维度数量，最多19个agent并行执行）

---

#### 步骤3：修改integrating-master-prompt Skill

**目标**：支持从extracted/层级结构读取

**修改文件**：`.claude/skills/integrating-master-prompt/SKILL.md`

**修改内容**：

**新增Step 0**（在当前Step 1之前）：
```markdown
## Step 0: 检测extracted/目录

检查 workspace/dimension_analysis/{work_id}/extracted/ 是否存在

如果存在且包含维度目录：
  → 读取元数据文件，获取当前使用的维度列表和版本
  → 使用快速路径（直接拼接）
  → 跳转到Step 4（拼接最终文件）

如果不存在：
  → 提示用户先执行维度分析
  → 退出
```

**修改Task 1/2/3**：
```markdown
快速路径：

Task 1: 拼接Part 1（Layer 3）
  读取元数据 → 获取维度列表和版本
  读取 workspace/project_config.json → 获取维度拼接顺序

  按照配置顺序拼接：
  for dimension in dimension_order:
    if dimension in 元数据.dimensions:
      cat extracted/{dimension}/{version}/layer3.md >> part1.md

Task 2: 拼接Part 2（Layer 2）
  同Task 1，拼接layer2.md

Task 3: 拼接Part 3（Layer 1）
  同Task 1，拼接layer1.md
```

**维度拼接顺序配置**（需添加到workspace/project_config.json）：
```json
{
  "dimension_order": [
    "neural",
    "narrative",
    "style",
    "rhythm",
    "emotion",
    "power",
    "recognition",
    "identity",
    "justice",
    "drama",
    "desire",
    "archetype",
    "ritual",
    "instinct",
    "space",
    "time",
    "body",
    "game",
    "myth"
  ]
}

**新增Step 6**（在Task 5之后）：
```markdown
## Step 6: 生成元数据文件

创建 workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}_meta.json

内容：
{
  "version": "v{n}",
  "work_id": "{work_id}",
  "created_at": "{date}",
  "dimensions": {
    "neural": {"version": "v10", "path": "extracted/neural/v10/"},
    "narrative": {"version": "v6", "path": "extracted/narrative/v6/"},
    ...
  },
  "conflicts": {
    "narrative": ["rhythm"],
    "neural": ["emotion"]
  }
}

说明：
- conflicts字段记录维度间的冲突关系
- 例如：narrative与rhythm有冲突，neural与emotion有冲突
- 如果没有冲突，设置为空对象：`"conflicts": {}`
- 用于增量更新时的智能检测
```

**预估时间**：30分钟

**新增要求**：meta-integrator需记录冲突关系

**修改文件**（两个位置都要修改）：
1. `.claude/agents/meta-integrator.md`（agent配置）
2. `subagents/generation_layer/meta_integrator/v14.md`（实际提示词）

在系统提示词末尾添加：
  ```markdown
  ## 冲突记录要求（新增）

  在整合过程中，如果发现维度间的机制冲突，记录到元数据文件的conflicts字段。

  示例：
  - narrative说"快节奏"，rhythm说"慢节奏" → 记录冲突
  - neural说"高唤醒"，emotion说"低唤醒" → 记录冲突
  ```
- 预估修改时间：15分钟

---

### P1：增量更新功能（后续实施）

#### 步骤4：新建incremental-update-master-prompt Skill

**目标**：支持单维度/多维度增量更新

**文件路径**：`.claude/skills/incremental-update-master-prompt/SKILL.md`

**功能流程**：
```markdown
## Step 1: 询问更新的维度

用户输入：neural（或 neural, narrative, style）

## Step 2: 读取元数据

读取 workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{current}_meta.json

获取：
- 当前各维度的版本号
- 冲突关系（conflicts字段）

## Step 3: 检测新版本

检查 extracted/{dimension}/ 下是否有新版本目录

例如：
- 当前neural版本：v10
- 检测到：extracted/neural/v11/
- 确认更新：neural v10 → v11

## Step 4: 智能冲突检测

检查更新的维度是否在冲突列表中：

**情况1：无冲突**
- neural不在conflicts中
- 直接跳到Step 5（拼接）

**情况2：有冲突**
- neural在conflicts中，与emotion有冲突
- 只读取neural v11和emotion v3的Layer 3（2个维度，不是全部维度）
- 调用meta-integrator重新检测这2个维度的冲突
  - 使用Task工具，subagent_type="meta-integrator"
  - 传入参数：只包含这2个维度的Layer 3内容
  - 获取返回：融合后的Layer 3 + 更新的冲突关系
- 如果仍有冲突：生成新融合方案
- 如果无冲突：从conflicts中移除

## Step 5: 更新元数据

更新元数据文件：
- neural.version: "v10" → "v11"
- 主提示词版本号规则：
  - **无冲突更新**：小版本号+1（v22 → v22.1 → v22.2）
  - **有冲突更新**：大版本号+1（v22 → v23）
- 更新conflicts字段（如有变化）

## Step 6: 重新拼接主提示词

根据更新后的元数据，重新拼接：
- 读取 workspace/project_config.json 获取维度顺序
- 按顺序拼接所有维度的layer文件
- Part 1: 拼接所有维度的layer3.md
- Part 2: 拼接所有维度的layer2.md
- Part 3: 拼接所有维度的layer1.md
- 合并：cat part1 part2 part3 > 新主提示词

## Step 7: 清理临时文件

rm part1.md part2.md part3.md
```

**耗时估算**：
- 无冲突：2分钟
- 有冲突：5-8分钟（比全量重整合的15分钟快）

**预估开发时间**：60分钟（增加了冲突检测逻辑）

**版本号规则说明**（需写入Skill系统提示词和CLAUDE.md）：
- 无冲突更新：小版本号递增（v22 → v22.1 → v22.2）
- 有冲突更新：大版本号递增（v22 → v23）
- 版本号格式：v{major}.{minor}（minor可选）

---

#### 步骤5：更新CLAUDE.md文档

**目标**：记录新的工作流程

**修改内容**：
1. 更新文件结构说明（增加extracted/层级结构）
2. 新增"维度拼接顺序配置"章节（project_config.json）
3. 新增"Skill：增量更新主提示词"章节
4. 新增"版本号规则"章节
5. 更新迭代流程说明

**预估时间**：30分钟

---

## 优化效果

| 操作 | 当前耗时 | 优化后 | 提升 |
|:---|:---|:---|:---|
| 首次整合 | 20分钟 | 5分钟 | 75% |
| 单维度更新（无冲突） | 20分钟 | 2分钟 | 90% |
| 单维度更新（有冲突） | 20分钟 | 5-8分钟 | 60-75% |
| 多维度更新（无冲突） | 20分钟 | 5分钟 | 75% |
| 多维度更新（有冲突） | 20分钟 | 8-10分钟 | 50-60% |

---

## 风险与应对

### 风险1：Layer章节标题不统一

**风险**：不同维度报告的Layer标题格式可能不一致

**应对**：
- 在agent提示词中明确标题格式要求
- 提取时使用模糊匹配（如包含"Layer 3"或"哲学机制"）

### 风险2：提取失败

**风险**：某些agent可能无法正确提取Layer

**应对**：
- 添加验证步骤，检查3个layer文件是否都生成
- 如果失败，回退到手动提取

### 风险3：兼容性问题

**风险**：现有工作流程可能依赖完整报告

**应对**：
- 保留完整报告，extracted/只是缓存
- integrating-master-prompt支持回退到当前流程

---

## 实施时间表

**总工作量**：约4.5小时

**前置步骤：workspace清理**（30分钟）
- 备份现有数据
- 清理临时文件
- 创建新目录结构

**P0（立即实施）**：
- 步骤1：修改19个agent（90分钟）
- 步骤2：重新执行维度分析（20分钟）
- 步骤3：修改整合Skill + meta-integrator（45分钟）

**P1（后续实施）**：
- 步骤4：新建增量更新Skill（60分钟）
- 步骤5：更新文档（30分钟）

---

## 验证计划

### 验证1：层级结构正确性

**测试**：
1. 执行维度分析（使用修改后的agent）
2. 检查extracted/目录结构：
   ```
   extracted/
   ├── neural/v10/
   │   ├── layer3.md
   │   ├── layer2.md
   │   └── layer1.md
   └── ...（根据实际使用的维度数量，最多19个）
   ```
3. 验证每个layer文件内容完整

### 验证2：首次整合

**测试**：
1. 执行整合主提示词
2. 检查元数据文件是否正确生成
3. 验证主提示词内容完整
4. 验证耗时是否降至5分钟

### 验证3：增量更新

**测试**：
1. 迭代neural agent（v10→v11）
2. 重跑分析，生成extracted/neural/v11/
3. 执行增量更新
4. 验证元数据更新正确
5. 验证主提示词只有neural部分变化
6. 验证耗时是否降至2分钟

---

## 后续优化

### 优化1：并行提取

当前提取是串行的，可以改为并行：
- 3个批次同时提取
- 耗时从15分钟降至8分钟

### 优化2：智能冲突检测（已实现）

**方案2已实现**：
- 首次整合时记录冲突关系
- 迭代时智能检测，只处理有冲突的维度
- 避免全量重整合，节省10-15分钟

### 优化3：版本管理工具

开发专门的版本管理工具：
- 可视化展示各维度的版本
- 一键回滚到历史版本
- 对比不同版本的差异

---

## 总结

本方案通过**预处理+缓存+模块化+智能冲突检测**架构，将主提示词整合耗时从20分钟降至2-8分钟，优化60-90%。

核心改进：
1. 维度分析时自动提取Layer并缓存
2. 整合时直接读取缓存，避免重复工作
3. 支持增量更新，只处理变化的维度
4. **智能冲突检测**：只在必要时重新检测冲突，避免全量重整合

实施后将显著提升迭代效率和开发体验。
