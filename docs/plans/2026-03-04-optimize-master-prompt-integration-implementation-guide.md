# 主提示词整合优化 - 详细实施指南

**创建日期**: 2026-03-04
**目标**: 提供可直接执行的操作步骤

---

## P0任务：核心功能实施

### 任务1：修改19个维度分析agent

#### 1.1 确认需要修改的文件

**文件清单**（38个文件，每个维度2个文件）：

```bash
# 查看所有需要修改的agent配置文件
ls .claude/agents/*-dimension.md

# 查看所有需要修改的subagent版本文件
find subagents/dimension_analysis_layer -name "v*.md" -type f | grep -v changelog
```

**19个维度列表**：
1. neural（神经维度）
2. narrative（叙事维度）
3. style（风格维度）
4. rhythm（节奏维度）
5. emotion（情感维度）
6. power（权力维度）
7. recognition（承认维度）
8. identity（身份维度）
9. justice（正义维度）
10. drama（戏剧维度）
11. desire（欲望维度）
12. archetype（原型维度）
13. ritual（仪式维度）
14. instinct（本能维度）
15. space（空间维度）
16. time（时间维度）
17. body（身体维度）
18. game（游戏维度）
19. myth（神话维度）

---

#### 1.2 修改步骤（以neural为例）

**步骤A：修改subagent版本文件**

1. 找到最新版本文件：
   ```bash
   ls subagents/dimension_analysis_layer/neural_dimension_analyzer/
   # 输出：v1.md v2.md ... v10.md changelog.md
   # 最新版本：v10.md
   ```

2. 打开文件：
   ```bash
   # 使用编辑器打开
   code subagents/dimension_analysis_layer/neural_dimension_analyzer/v10.md
   ```

3. 找到文件末尾（在"## 元数据"章节之前）

4. 插入以下内容：

```markdown
---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：`workspace/dimension_analysis/{work_id}/neural_dimension_v{n}_{date}.md`

### 2. 自动提取Layer（层级结构）

**创建目录**：
```bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/
```

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 `layer3.md`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 `layer2.md`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 `layer1.md`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

**示例代码**（伪代码）：
```python
# 读取完整报告
report = read_file(f"workspace/dimension_analysis/{work_id}/neural_dimension_v{n}_{date}.md")

# 提取Layer 3
layer3_start = report.find("## Layer 3: 哲学机制层")
layer3_end = report.find("## Layer 2:", layer3_start)
layer3_content = report[layer3_start:layer3_end]
write_file(f"workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer3.md", layer3_content)

# 提取Layer 2
layer2_start = report.find("## Layer 2: 实现模式层")
layer2_end = report.find("## Layer 1:", layer2_start)
layer2_content = report[layer2_start:layer2_end]
write_file(f"workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer2.md", layer2_content)

# 提取Layer 1
layer1_start = report.find("## Layer 1: 禁止清单层")
layer1_end = len(report)  # 到文件末尾
layer1_content = report[layer1_start:layer1_end]
write_file(f"workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer1.md", layer1_content)
```

### 3. 验证输出

确认以下文件都已生成：
- `workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer3.md`
- `workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer2.md`
- `workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer1.md`

如果任何文件缺失，报告错误并停止。

### 4. 输出结构示例

```
workspace/dimension_analysis/micang/
├── neural_dimension_v10_20260304.md  # 完整报告
└── extracted/
    └── neural/
        └── v10/
            ├── layer3.md  # Layer 3: 哲学机制层
            ├── layer2.md  # Layer 2: 实现模式层
            └── layer1.md  # Layer 1: 禁止清单层
```

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- `## Layer 3: 哲学机制层`
- `## Layer 2: 实现模式层`
- `## Layer 1: 禁止清单层`

如果标题格式不同，提取将失败。
```

5. 保存文件

**步骤B：同步到.claude/agents/配置文件**

1. 打开agent配置文件：
   ```bash
   code .claude/agents/neural-dimension.md
   ```

2. 找到文件末尾（在"## 元数据"章节之前）

3. 插入相同的"## 输出要求（新增）"章节

4. 保存文件

---

#### 1.3 批量修改脚本（可选）

如果要批量修改所有19个维度，可以使用以下脚本：

```bash
#!/bin/bash

# 19个维度列表
dimensions=(
  "neural" "narrative" "style" "rhythm" "emotion"
  "power" "recognition" "identity" "justice" "drama"
  "desire" "archetype" "ritual" "instinct"
  "space" "time" "body" "game" "myth"
)

# 要插入的内容（保存为临时文件）
cat > /tmp/output_requirements.md << 'EOF'
---

## 输出要求（新增）

完成分析后，执行以下步骤：

### 1. 保存完整报告

保存到：`workspace/dimension_analysis/{work_id}/{dimension}_dimension_v{n}_{date}.md`

### 2. 自动提取Layer（层级结构）

**创建目录**：
```bash
mkdir -p workspace/dimension_analysis/{work_id}/extracted/{dimension}/v{n}/
```

**提取Layer章节**：
- 读取完整报告
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 `layer3.md`
- 提取"## Layer 2: 实现模式层"章节 → 保存为 `layer2.md`
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 `layer1.md`

**提取规则**：
- 从匹配的标题开始（包含标题行本身）
- 到下一个同级（##）或更高级（#）标题为止
- 如果是文件末尾，提取到文件结束

### 3. 验证输出

确认以下文件都已生成：
- `workspace/dimension_analysis/{work_id}/extracted/{dimension}/v{n}/layer3.md`
- `workspace/dimension_analysis/{work_id}/extracted/{dimension}/v{n}/layer2.md`
- `workspace/dimension_analysis/{work_id}/extracted/{dimension}/v{n}/layer1.md`

如果任何文件缺失，报告错误并停止。

---

## 重要提醒

**Layer章节标题必须严格使用以下格式**（确保提取成功）：
- `## Layer 3: 哲学机制层`
- `## Layer 2: 实现模式层`
- `## Layer 1: 禁止清单层`

如果标题格式不同，提取将失败。
EOF

# 遍历所有维度
for dim in "${dimensions[@]}"; do
  echo "处理维度：$dim"

  # 1. 修改subagent版本文件
  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  if [ -d "$subagent_dir" ]; then
    # 找到最新版本
    latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
    if [ -n "$latest_version" ]; then
      echo "  修改：$latest_version"
      # 在"## 元数据"之前插入
      sed -i '/^## 元数据/i\
\
---\
\
## 输出要求（新增）\
\
完成分析后，执行以下步骤：\
\
### 1. 保存完整报告\
\
保存到：`workspace/dimension_analysis/{work_id}/'$dim'_dimension_v{n}_{date}.md`\
\
### 2. 自动提取Layer（层级结构）\
\
**创建目录**：\
```bash\
mkdir -p workspace/dimension_analysis/{work_id}/extracted/'$dim'/v{n}/\
```\
\
**提取Layer章节**：\
- 读取完整报告\
- 提取"## Layer 3: 哲学机制层"章节 → 保存为 `layer3.md`\
- 提取"## Layer 2: 实现模式层"章节 → 保存为 `layer2.md`\
- 提取"## Layer 1: 禁止清单层"章节 → 保存为 `layer1.md`\
\
**提取规则**：\
- 从匹配的标题开始（包含标题行本身）\
- 到下一个同级（##）或更高级（#）标题为止\
- 如果是文件末尾，提取到文件结束\
\
### 3. 验证输出\
\
确认以下文件都已生成：\
- `workspace/dimension_analysis/{work_id}/extracted/'$dim'/v{n}/layer3.md`\
- `workspace/dimension_analysis/{work_id}/extracted/'$dim'/v{n}/layer2.md`\
- `workspace/dimension_analysis/{work_id}/extracted/'$dim'/v{n}/layer1.md`\
\
如果任何文件缺失，报告错误并停止。\
\
---\
\
## 重要提醒\
\
**Layer章节标题必须严格使用以下格式**（确保提取成功）：\
- `## Layer 3: 哲学机制层`\
- `## Layer 2: 实现模式层`\
- `## Layer 1: 禁止清单层`\
\
如果标题格式不同，提取将失败。\
' "$latest_version"
    fi
  fi

  # 2. 修改.claude/agents/配置文件
  agent_file=".claude/agents/${dim}-dimension.md"
  if [ -f "$agent_file" ]; then
    echo "  修改：$agent_file"
    # 同样的插入操作
    sed -i '/^## 元数据/i\
\
---\
\
## 输出要求（新增）\
\
...(同上)\
' "$agent_file"
  fi
done

echo "批量修改完成！"
```

**注意**：这个脚本使用sed命令，可能需要根据实际文件结构调整。建议先手动修改1-2个维度，确认格式正确后再批量执行。

---

### 任务2：修改integrating-master-prompt Skill

#### 2.1 文件位置

```bash
.claude/skills/integrating-master-prompt/SKILL.md
```

#### 2.2 修改步骤

**步骤1：在Step 1之前插入Step 0**

1. 打开文件：
   ```bash
   code .claude/skills/integrating-master-prompt/SKILL.md
   ```

2. 找到"### Step 1: 自动获取 work_id 和版本号"这一行

3. 在这一行之前插入：

```markdown
### Step 0: 检测extracted/目录（快速路径）

**目标**：检查是否存在预提取的Layer文件，如果存在则使用快速路径。

**检查逻辑**：

```bash
# 检查extracted/目录是否存在
if [ -d "workspace/dimension_analysis/{work_id}/extracted/" ]; then
  echo "检测到extracted/目录，使用快速路径"
  # 跳转到Step 4（拼接最终文件）
else
  echo "未检测到extracted/目录，使用传统路径"
  # 继续执行Step 1
fi
```

**快速路径条件**：
- `workspace/dimension_analysis/{work_id}/extracted/` 目录存在
- 目录下包含至少1个维度的layer文件

**如果满足快速路径条件**：
1. 读取元数据文件（如果存在）：`workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{latest}_meta.json`
2. 获取当前使用的维度列表和版本
3. 跳转到Step 4（拼接最终文件）

**如果不满足快速路径条件**：
1. 提示用户先执行维度分析
2. 或继续使用传统路径（从完整报告中提取Layer）

---
```

**步骤2：修改Step 3的Task 1/2/3**

1. 找到"### Step 3: 按层级分配到 Part（v2重构）"章节

2. 在"**分配逻辑**："之后，添加快速路径的实现：

```markdown
**快速路径实现**（如果extracted/目录存在）：

**Task 1: 拼接Part 1（Layer 3）**

```bash
# 读取元数据获取维度列表和版本
meta_file="workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{latest}_meta.json"

# 读取维度拼接顺序
dimension_order=$(jq -r '.dimension_order[]' workspace/project_config.json)

# 按顺序拼接Layer 3
> part1.md  # 清空文件
for dimension in $dimension_order; do
  # 检查元数据中是否包含该维度
  version=$(jq -r ".dimensions.${dimension}.version" "$meta_file")
  if [ "$version" != "null" ]; then
    layer3_file="workspace/dimension_analysis/{work_id}/extracted/${dimension}/${version}/layer3.md"
    if [ -f "$layer3_file" ]; then
      cat "$layer3_file" >> part1.md
      echo "" >> part1.md  # 添加空行分隔
    fi
  fi
done
```

**Task 2: 拼接Part 2（Layer 2）**

```bash
# 同Task 1，拼接layer2.md
> part2.md
for dimension in $dimension_order; do
  version=$(jq -r ".dimensions.${dimension}.version" "$meta_file")
  if [ "$version" != "null" ]; then
    layer2_file="workspace/dimension_analysis/{work_id}/extracted/${dimension}/${version}/layer2.md"
    if [ -f "$layer2_file" ]; then
      cat "$layer2_file" >> part2.md
      echo "" >> part2.md
    fi
  fi
done
```

**Task 3: 拼接Part 3（Layer 1）**

```bash
# 同Task 1，拼接layer1.md
> part3.md
for dimension in $dimension_order; do
  version=$(jq -r ".dimensions.${dimension}.version" "$meta_file")
  if [ "$version" != "null" ]; then
    layer1_file="workspace/dimension_analysis/{work_id}/extracted/${dimension}/${version}/layer1.md"
    if [ -f "$layer1_file" ]; then
      cat "$layer1_file" >> part3.md
      echo "" >> part3.md
    fi
  fi
done
```

**说明**：
- 维度拼接顺序从`workspace/project_config.json`的`dimension_order`字段读取
- 只拼接元数据中记录的维度（实际使用的维度）
- 如果某个layer文件不存在，跳过该维度并记录警告

---
```

**步骤3：在Step 5之后添加Step 6**

1. 找到"### Step 5: 生成执行计划文件"章节的末尾

2. 在下一个章节之前插入：

```markdown
### Step 6: 生成元数据文件

**目标**：记录当前主提示词使用的维度版本和冲突关系。

**文件路径**：
```
workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}_meta.json
```

**文件内容**：

```json
{
  "version": "v{n}",
  "work_id": "{work_id}",
  "created_at": "{YYYY-MM-DD}",
  "dimensions": {
    "neural": {
      "version": "v10",
      "path": "extracted/neural/v10/"
    },
    "narrative": {
      "version": "v6",
      "path": "extracted/narrative/v6/"
    },
    ...（所有使用的维度）
  },
  "conflicts": {}
}
```

**字段说明**：
- `version`: 主提示词版本号
- `work_id`: 作品ID
- `created_at`: 创建日期
- `dimensions`: 使用的维度及其版本
  - `version`: 维度的版本号
  - `path`: 相对于`workspace/dimension_analysis/{work_id}/`的路径
- `conflicts`: 维度间的冲突关系
  - 首次整合时为空对象`{}`
  - 由meta-integrator在整合过程中填充

**生成逻辑**：

```bash
# 从Step 2的扫描结果生成dimensions字段
dimensions_json="{"
for dimension_file in $scanned_files; do
  dimension_name=$(extract_dimension_name "$dimension_file")
  dimension_version=$(extract_version "$dimension_file")
  dimensions_json+="\"$dimension_name\": {\"version\": \"$dimension_version\", \"path\": \"extracted/$dimension_name/$dimension_version/\"},"
done
dimensions_json="${dimensions_json%,}}"  # 移除最后的逗号

# 生成完整的元数据文件
cat > "workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}_meta.json" << EOF
{
  "version": "v{n}",
  "work_id": "{work_id}",
  "created_at": "$(date +%Y-%m-%d)",
  "dimensions": $dimensions_json,
  "conflicts": {}
}
EOF
```

**注意**：
- 首次整合时，`conflicts`字段为空对象`{}`
- meta-integrator会在整合过程中更新这个字段
- 元数据文件用于增量更新时的智能检测

---
```

#### 2.3 验证修改

修改完成后，检查文件结构：

```bash
# 查看文件结构
grep "^###" .claude/skills/integrating-master-prompt/SKILL.md

# 应该输出：
# ### Step 0: 检测extracted/目录（快速路径）
# ### Step 1: 自动获取 work_id 和版本号
# ### Step 2: 动态扫描维度报告
# ### Step 3: 按层级分配到 Part（v2重构）
# ### Step 4: 生成执行计划文件
# ### Step 5: 用户选择执行方式
# ### Step 6: 生成元数据文件
```

---

### 任务3：修改meta-integrator

#### 3.1 文件位置

需要修改两个文件：
1. `.claude/agents/meta-integrator.md`（agent配置）
2. `subagents/generation_layer/meta_integrator/v14.md`（实际提示词）

#### 3.2 修改步骤

**步骤1：修改subagent版本文件**

1. 打开文件：
   ```bash
   code subagents/generation_layer/meta_integrator/v14.md
   ```

2. 找到文件末尾（在"## 元数据"章节之前）

3. 插入以下内容：

```markdown
---

## 冲突记录要求（新增）

**目标**：在整合过程中，记录维度间的机制冲突关系到元数据文件。

### 冲突检测规则

在整合Layer 3（哲学机制层）时，检测以下类型的冲突：

1. **机制矛盾**：两个维度的核心机制相互矛盾
   - 示例：narrative说"快节奏"，rhythm说"慢节奏"
   - 示例：neural说"高唤醒"，emotion说"低唤醒"

2. **触发条件冲突**：两个维度的触发条件互斥
   - 示例：power要求"权力不对等"，justice要求"权力平等"

3. **实现方式冲突**：两个维度的实现方式无法共存
   - 示例：style要求"简洁语言"，emotion要求"细腻描写"

### 冲突记录格式

如果发现冲突，记录到元数据文件的`conflicts`字段：

```json
{
  "conflicts": {
    "narrative": ["rhythm"],
    "neural": ["emotion"],
    "power": ["justice"]
  }
}
```

**说明**：
- key是维度名称
- value是与该维度冲突的其他维度列表
- 如果没有冲突，设置为空对象：`"conflicts": {}`

### 冲突解决策略

当检测到冲突时：

1. **分析冲突原因**：理解为什么两个维度会冲突
2. **生成融合方案**：设计一个能同时满足两个维度的方案
   - 示例：narrative要求"快节奏" + rhythm要求"慢节奏" → "快节奏主导+局部慢节奏调节"
3. **记录冲突关系**：在元数据中记录这两个维度有冲突
4. **输出融合后的机制**：在最终的主提示词中使用融合方案

### 输出要求

在整合完成后：

1. 更新元数据文件的`conflicts`字段
2. 在整合报告中说明：
   - 检测到哪些冲突
   - 如何解决这些冲突
   - 融合方案的具体内容

---
```

4. 保存文件

**步骤2：同步到.claude/agents/配置文件**

1. 打开agent配置文件：
   ```bash
   code .claude/agents/meta-integrator.md
   ```

2. 在文件末尾（在"## 元数据"章节之前）插入相同的"## 冲突记录要求（新增）"章节

3. 保存文件

---

## 验证清单

完成所有修改后，使用以下清单验证：

### ✅ 任务1验证

```bash
# 检查所有维度agent是否都添加了"输出要求"章节
for dim in neural narrative style rhythm emotion power recognition identity justice drama desire archetype ritual instinct space time body game myth; do
  echo "检查 $dim..."
  grep -q "## 输出要求（新增）" ".claude/agents/${dim}-dimension.md" && echo "  ✓ .claude/agents/${dim}-dimension.md" || echo "  ✗ .claude/agents/${dim}-dimension.md"

  subagent_dir="subagents/dimension_analysis_layer/${dim}_dimension_analyzer"
  latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -v changelog | sort -V | tail -1)
  if [ -n "$latest_version" ]; then
    grep -q "## 输出要求（新增）" "$latest_version" && echo "  ✓ $latest_version" || echo "  ✗ $latest_version"
  fi
done
```

### ✅ 任务2验证

```bash
# 检查integrating-master-prompt Skill是否添加了新步骤
grep -q "### Step 0: 检测extracted/目录" .claude/skills/integrating-master-prompt/SKILL.md && echo "✓ Step 0已添加" || echo "✗ Step 0未添加"
grep -q "### Step 6: 生成元数据文件" .claude/skills/integrating-master-prompt/SKILL.md && echo "✓ Step 6已添加" || echo "✗ Step 6未添加"
grep -q "快速路径实现" .claude/skills/integrating-master-prompt/SKILL.md && echo "✓ 快速路径已添加" || echo "✗ 快速路径未添加"
```

### ✅ 任务3验证

```bash
# 检查meta-integrator是否添加了冲突记录要求
grep -q "## 冲突记录要求（新增）" .claude/agents/meta-integrator.md && echo "✓ .claude/agents/meta-integrator.md" || echo "✗ .claude/agents/meta-integrator.md"
grep -q "## 冲突记录要求（新增）" subagents/generation_layer/meta_integrator/v14.md && echo "✓ subagents/generation_layer/meta_integrator/v14.md" || echo "✗ subagents/generation_layer/meta_integrator/v14.md"
```

### ✅ 配置文件验证

```bash
# 检查project_config.json是否添加了dimension_order
jq '.dimension_order' workspace/project_config.json && echo "✓ dimension_order已添加" || echo "✗ dimension_order未添加"
```

---

## 常见问题

### Q1: 如果某个维度的Layer标题格式不同怎么办？

**A**: 需要先修改该维度的报告，统一使用标准格式：
- `## Layer 3: 哲学机制层`
- `## Layer 2: 实现模式层`
- `## Layer 1: 禁止清单层`

### Q2: 如果提取Layer失败怎么办？

**A**: 检查以下几点：
1. 完整报告是否包含Layer章节
2. Layer标题格式是否正确
3. 提取逻辑是否正确（从标题开始到下一个同级标题）

如果仍然失败，可以手动复制粘贴Layer内容到对应的文件。

### Q3: 批量修改脚本执行失败怎么办？

**A**: 建议先手动修改1-2个维度，确认格式正确后再批量执行。如果脚本失败，可以逐个手动修改。

---

## 下一步

完成P0任务后，继续执行：
1. **步骤2**：重新执行完整维度分析（使用修改后的agent）
2. **验证**：检查extracted/目录结构是否正确
3. **P1任务**：新建incremental-update-master-prompt Skill
