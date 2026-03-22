---
name: incremental-update-master-prompt
description: Use when user says "增量更新主提示词" - intelligently updates master prompt when dimensions are updated, with conflict detection
---

# 增量更新主提示词

## Overview

智能增量更新主提示词，只处理变化的维度，支持冲突检测。

**核心原则**：
- 读取元数据，识别变化的维度
- 智能冲突检测（只在必要时重新检测冲突）
- 版本号自动管理（无冲突→小版本号+1，有冲突→大版本号+1）

**触发词**：`增量更新主提示词`

## 执行流程

当用户说"增量更新主提示词"时，严格按以下步骤执行：

### Step 1: 自动获取 work_id

**不要问用户**，从上下文自动获取：
- 从当前对话上下文获取（刚执行完维度分析的那个作品）
- 如果上下文中没有 work_id，才询问

### Step 2: 读取元数据

读取最新的元数据文件：

```bash
# 查找最新版本的元数据文件
ls workspace/master_prompt/{work_id}/*_meta.json | sort -V | tail -1
```

**提取信息**：
- 当前主提示词版本号（如 v22）
- 各维度的版本号（如 neural: v10, narrative: v6）
- 冲突关系（conflicts字段）

**输出格式**：
```
当前主提示词版本：v22
维度版本：
  neural: v10
  narrative: v6
  style: v8
  ...

冲突关系：
  narrative ↔ rhythm
  neural ↔ emotion
```

### Step 3: 检测新版本

扫描 `workspace/dimension_analysis/{work_id}/extracted/` 目录，检测是否有新版本：

```bash
# 对每个维度，检查是否有新版本目录
for dim in reader_psychology narrative style rhythm emotion performance_identity social_dynamics desire_instinct archetypal_resonance space body game; do
  current_version=$(从元数据获取)
  latest_version=$(ls extracted/$dim/ | sort -V | tail -1)
  if [ "$latest_version" != "$current_version" ]; then
    echo "$dim: $current_version → $latest_version"
  fi
done
```

**输出格式**：
```
检测到新版本：
  neural: v10 → v11
  style: v8 → v9

未变化的维度：
  narrative: v6
  rhythm: v6
  ...
```

**如果没有新版本**：
```
⚠️ 未检测到新版本，无需更新
```
停止执行。

### Step 4: 智能冲突检测

检查更新的维度是否在冲突列表中：

**情况1：无冲突**
- 更新的维度不在 conflicts 中
- 直接跳到 Step 5（更新元数据）

**情况2：有冲突**
- 更新的维度在 conflicts 中
- 只读取相关维度的 Layer 3，重新检测冲突

**示例**：
```
更新维度：neural v10 → v11
冲突检查：neural 在 conflicts 中，与 emotion 有冲突

操作：
1. 读取 neural v11 的 layer3.md
2. 读取 emotion v3 的 layer3.md（当前版本）
3. 调用 meta-integrator 重新检测这 2 个维度的冲突
4. 获取返回：融合后的 Layer 3 + 更新的冲突关系
```

**调用 meta-integrator**：
```
Task(
  subagent_type="meta-integrator",
  description="检测neural和emotion冲突",
  prompt="""你是元整合器v15。任务：检测维度冲突。

输入维度：
- neural v11: workspace/dimension_analysis/{work_id}/extracted/neural/v11/layer3.md
- emotion v3: workspace/dimension_analysis/{work_id}/extracted/emotion/v3/layer3.md

任务：
1. 读取这 2 个维度的 Layer 3
2. 识别机制冲突（如"高唤醒"vs"低唤醒"）
3. 如果有冲突：生成融合公式
4. 如果无冲突：返回"无冲突"

输出：
- 冲突状态：有冲突 / 无冲突
- 融合公式（如有冲突）
- 更新的冲突关系 JSON
"""
)
```

**输出格式**：
```
冲突检测结果：
  neural vs emotion: 有冲突
  融合方案：高唤醒主导（70%），情感调节强度（30%）

更新的冲突关系：
  {
    "neural": ["emotion"],
    "emotion": ["neural"]
  }
```

### Step 5: 更新元数据

更新元数据文件：

**版本号规则**：
- **无冲突更新**：小版本号 +1（v22 → v22.1 → v22.2）
- **有冲突更新**：大版本号 +1（v22 → v23）

**更新内容**：
1. 主提示词版本号
2. 更新的维度版本号
3. 冲突关系（如有变化）

**命令**：
```bash
# 读取当前元数据
current_meta=$(cat workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{current}_meta.json)

# 更新版本号
if [ 有冲突 ]; then
  new_version="v$((current_major + 1))"
else
  new_version="v${current_major}.${current_minor + 1}"
fi

# 更新维度版本
# 更新冲突关系

# 写入新元数据文件
cat > workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{new}_meta.json << 'EOF'
{
  "version": "v{new}",
  "work_id": "{work_id}",
  "created_at": "{date}",
  "dimensions": {
    "neural": {"version": "v11", "path": "extracted/neural/v11/"},
    "narrative": {"version": "v6", "path": "extracted/narrative/v6/"},
    ...
  },
  "conflicts": {
    "neural": ["emotion"],
    "emotion": ["neural"]
  }
}
EOF
```

**输出格式**：
```
✅ 元数据已更新
  版本号：v22 → v23（有冲突更新）
  更新维度：neural v10 → v11, style v8 → v9
  冲突关系：已更新
```

### Step 6: 重新拼接主提示词

根据更新后的元数据，重新拼接主提示词：

**拼接逻辑**：
1. 读取 `workspace/project_config.json` 获取维度顺序
2. 按顺序拼接所有维度的 layer 文件
3. Part 1: 拼接所有维度的 layer3.md
4. Part 2: 拼接所有维度的 layer2.md
5. Part 3: 拼接所有维度的 layer1.md
6. 合并：`cat part1 part2 part3 > 新主提示词`

**命令**：
```bash
# 读取维度顺序
dimension_order=$(jq -r '.dimension_order[]' workspace/project_config.json)

# 读取元数据
meta_file="workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{new}_meta.json"

# 拼接 Part 1（Layer 3）
> workspace/master_prompt/{work_id}/v{new}_part1.md
for dim in $dimension_order; do
  version=$(jq -r ".dimensions.$dim.version" $meta_file)
  if [ "$version" != "null" ]; then
    cat "workspace/dimension_analysis/{work_id}/extracted/$dim/$version/layer3.md" >> workspace/master_prompt/{work_id}/v{new}_part1.md
  fi
done

# 拼接 Part 2（Layer 2）
> workspace/master_prompt/{work_id}/v{new}_part2.md
for dim in $dimension_order; do
  version=$(jq -r ".dimensions.$dim.version" $meta_file)
  if [ "$version" != "null" ]; then
    cat "workspace/dimension_analysis/{work_id}/extracted/$dim/$version/layer2.md" >> workspace/master_prompt/{work_id}/v{new}_part2.md
  fi
done

# 拼接 Part 3（Layer 1）
> workspace/master_prompt/{work_id}/v{new}_part3.md
for dim in $dimension_order; do
  version=$(jq -r ".dimensions.$dim.version" $meta_file)
  if [ "$version" != "null" ]; then
    cat "workspace/dimension_analysis/{work_id}/extracted/$dim/$version/layer1.md" >> workspace/master_prompt/{work_id}/v{new}_part3.md
  fi
done

# 合并最终文件
cat workspace/master_prompt/{work_id}/v{new}_part1.md \
    workspace/master_prompt/{work_id}/v{new}_part2.md \
    workspace/master_prompt/{work_id}/v{new}_part3.md \
    > workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{new}.md

# 统计行数
wc -l workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{new}.md
```

**输出格式**：
```
✅ 主提示词已生成
  文件：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{new}.md
  行数：XXX 行
```

### Step 7: 清理临时文件

```bash
rm workspace/master_prompt/{work_id}/v{new}_part1.md
rm workspace/master_prompt/{work_id}/v{new}_part2.md
rm workspace/master_prompt/{work_id}/v{new}_part3.md
```

**输出格式**：
```
✅ 临时文件已清理
```

---

## 完成总结

```
🎉 增量更新完成！

更新摘要：
  主提示词版本：v22 → v23
  更新维度：neural v10 → v11, style v8 → v9
  冲突处理：有冲突，已生成融合方案
  耗时：约 5-8 分钟

文件输出：
  主提示词：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v23.md
  元数据：workspace/master_prompt/{work_id}/{work_id}_master_prompt_v23_meta.json
```

---

## 断点续传

如果执行中断，检查哪些文件已存在：

```bash
ls workspace/master_prompt/{work_id}/v{new}_part*.md
```

- part1 存在 → 从 Step 6 的 Part 2 继续
- part1 + part2 存在 → 从 Step 6 的 Part 3 继续
- 三个都存在 → 执行合并（Step 6 最后一步）

---

## 与 integrating-master-prompt 的区别

| 特性 | integrating-master-prompt | incremental-update-master-prompt |
|:---|:---|:---|
| 使用场景 | 首次整合 | 迭代更新 |
| 输入 | 所有维度报告 | 元数据 + 变化的维度 |
| 冲突检测 | 全量检测 | 智能检测（只检测相关维度） |
| 版本号 | 大版本号（v22, v23） | 大版本号 / 小版本号（v22.1, v22.2） |
| 耗时 | 5-15 分钟 | 2-8 分钟 |

---

## 技术约束

### 工具使用规则

1. **拼接文件**：
   - ✅ 使用 cat 直接拼接
   - ❌ 不要分别读取再 Write

2. **更新元数据**：
   - ✅ 使用 jq 读取和更新 JSON
   - ❌ 不要手动解析 JSON

3. **版本号计算**：
   - ✅ 使用 bash 算术运算
   - ❌ 不要硬编码版本号

### 进度显示要求

- 每完成一个 Step，立即告知用户
- 显示文件行数等可量化指标
- 实时显示冲突检测结果

### 错误处理规则

- 如果元数据文件不存在，提示用户先执行首次整合
- 如果没有检测到新版本，停止执行
- 如果连续失败 3 次，停下来分析原因

---

## 元数据

- **Skill 名称**：incremental-update-master-prompt
- **版本**：v1.0
- **创建日期**：2026-03-04
- **依赖**：
  - workspace/project_config.json（维度顺序配置）
  - workspace/master_prompt/{work_id}/*_meta.json（元数据文件）
  - workspace/dimension_analysis/{work_id}/extracted/（Layer 缓存）
- **相关 Skill**：
  - integrating-master-prompt（首次整合）
  - dimension-analysis-team（维度分析）
