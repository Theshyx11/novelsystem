# Skill: 整合主提示词 v2.0

**触发词**: `整合主提示词`

**版本**: v2.0（两阶段智能整合）

**变更**: 从"三次调用meta"改为"冲突检测+按需融合"

---

## 核心原则

⚠️ **两阶段智能整合**:
- 阶段1: 冲突检测（主会话，1分钟）
- 阶段2a: 无冲突 → 直接拼接（主会话，几秒钟）✅ 90%场景
- 阶段2b: 有冲突 → 冲突融合（简单冲突用规则，复杂冲突调用meta）

⚠️ **禁止复制旧版本**: 每次整合必须从维度报告重新生成

⚠️ **禁止在主会话读取维度报告**: 所有维度报告的读取必须在subagent中进行（如果需要）

---

## 前置条件

`workspace/dimension_analysis/{work_id}/extracted/` 下有维度报告的层级结构缓存

---

## 操作步骤

### Step 0: 获取基本信息

1. 自动获取 work_id（从上下文推断，不要额外询问）
2. 自动获取新版本号 v{n}（扫描现有主提示词，+1）
3. 检查 extracted/ 目录是否存在

### Step 1: 冲突检测（主会话，1分钟）

执行冲突检测脚本:

```bash
bash .claude/scripts/detect_conflicts.sh {work_id}
```

**输出**:
- 退出码0: 无冲突
- 退出码1: 有冲突，生成 `workspace/master_prompt/{work_id}/conflicts/conflicts_detected.json`

### Step 2a: 无冲突场景（90%）- 直接拼接

如果Step 1退出码=0，执行直接拼接:

```bash
# 按dimension_order顺序拼接
cat \
  workspace/dimension_analysis/{work_id}/extracted/neural/v{n}/layer3.md \
  workspace/dimension_analysis/{work_id}/extracted/narrative/v{n}/layer3.md \
  ... (按project_config.json的dimension_order顺序)
  > workspace/master_prompt/{work_id}/v{n}_part1.md

# 同样方式生成part2和part3
cat ... layer2.md > v{n}_part2.md
cat ... layer1.md > v{n}_part3.md

# 拼接最终文件
cat v{n}_part1.md v{n}_part2.md v{n}_part3.md > {work_id}_master_prompt_v{n}.md

# 清理临时文件
rm v{n}_part1.md v{n}_part2.md v{n}_part3.md
```

**执行时间**: 几秒钟

跳转到Step 4（生成元数据）

### Step 2b: 有冲突场景（10%）- 冲突融合

如果Step 1退出码=1，读取冲突详情:

```bash
cat workspace/master_prompt/{work_id}/conflicts/conflicts_detected.json
```

**分析冲突类型**:

对于每组冲突，判断处理方式:

#### 方案A1: 高优先级覆盖（优先级差距≥3）

**适用**: neural(10) vs drama(4)

**执行**:
1. 保留高优先级维度的机制
2. 在主提示词中添加说明:
```markdown
## 机制说明
本作品以{高优先级维度}为核心，{低优先级维度}为辅助。
当两者冲突时，优先执行{高优先级维度}的机制。
```

**执行时间**: 1秒

#### 方案A2: 加权平均（优先级差距<3）

**适用**: narrative(9) vs style(8)

**执行**:
1. 计算权重: w1 = p1/(p1+p2), w2 = p2/(p1+p2)
2. 生成融合规则（使用模板）

**执行时间**: 10秒

#### 方案B: 调用meta-lite（核心维度冲突）

**适用**: neural vs narrative

**执行**:
```
Agent(
  subagent_type="meta-integrator",
  description="融合{dimensionA}和{dimensionB}",
  prompt="""你是元整合器v16（冲突融合专家）。

冲突信息:
  work_id: {work_id}
  冲突类型: {从conflicts/conflicts_detected.json读取}
  冲突维度:
    - 维度A: {dimensionA} v{n}, 优先级{p1}
      layer3_path: workspace/dimension_analysis/{work_id}/extracted/{dimensionA}/v{n}/layer3.md
    - 维度B: {dimensionB} v{n}, 优先级{p2}
      layer3_path: workspace/dimension_analysis/{work_id}/extracted/{dimensionB}/v{n}/layer3.md

请生成融合规则，保存到:
workspace/master_prompt/{work_id}/conflicts/conflict_resolution_{dimensionA}_vs_{dimensionB}.md
"""
)
```

**执行时间**: 3-5分钟

### Step 3: 拼接最终文件

无论是方案A还是方案B，最终都要拼接:

```bash
# 拼接所有维度的layer3（按dimension_order）
cat ... > v{n}_part1.md

# 如果有冲突融合规则，插入到part1末尾
if [ -f conflicts/conflict_resolution_*.md ]; then
  cat conflicts/conflict_resolution_*.md >> v{n}_part1.md
fi

# 生成part2和part3
cat ... layer2.md > v{n}_part2.md
cat ... layer1.md > v{n}_part3.md

# 拼接最终文件
cat v{n}_part1.md v{n}_part2.md v{n}_part3.md > {work_id}_master_prompt_v{n}.md

# 清理临时文件
rm v{n}_part1.md v{n}_part2.md v{n}_part3.md
```

### Step 4: 生成元数据

```bash
cat > workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}_meta.json << 'EOF'
{
  "version": "v{n}",
  "work_id": "{work_id}",
  "created_at": "2026-03-05",
  "dimensions": {
    "neural": {"version": "v11", "path": "extracted/neural/v11/"},
    ...
  },
  "conflicts": {
    "detected": [
      {
        "dimension_a": "neural",
        "dimension_b": "narrative",
        "type": "semantic",
        "resolved": true,
        "resolution": "方案B（meta融合）"
      }
    ]
  }
}
EOF
```

### Step 5: 报告完成

```
✅ 主提示词 v{n} 已生成
- 文件: workspace/master_prompt/{work_id}/{work_id}_master_prompt_v{n}.md
- 行数: {行数}
- 冲突: {冲突数量}组（已解决）
- 执行时间: {时间}

下一步: 执行「生成初稿」
```

---

## 维度优先级表

```yaml
Tier 1（核心维度）:
  neural: 10
  narrative: 9
  style: 8
  rhythm: 7
  emotion: 6

Tier 2（游戏特定）:
  power: 5
  recognition: 5
  identity: 5
  justice: 5
  drama: 4
  desire: 4
  archetype: 4
  ritual: 4

Tier 2.5（本能）:
  instinct: 8
```

---

## 错误处理

### 如果冲突检测脚本失败
- 检查 extracted/ 目录是否存在
- 检查脚本权限: `chmod +x .claude/scripts/detect_conflicts.sh`

### 如果meta-integrator超时
- 回退到方案A2（加权平均）
- 或人工审核冲突

### 如果用户不满意融合结果
- 支持回滚到直接拼接版本
- 保存融合前的版本: `{work_id}_master_prompt_v{n}_before_merge.md`

---

**Skill结束**
