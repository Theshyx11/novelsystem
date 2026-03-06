# 计划文档自检报告

**检查日期**: 2026-03-04
**检查对象**: 优化主提示词整合流程 - 实施计划

---

## 发现的问题

### 🔴 P0问题（必须修复）

#### 问题1：agent数量不一致

**位置**: 步骤1（第200行）、实施时间表（第460行）

**问题描述**:
- 文档中说"修改19个agent"
- 但实际只有11个维度agent

**影响**: 执行时会困惑，不知道要修改哪19个agent

**建议修复**:
```markdown
修改11个维度分析agent（不是19个）
```

---

#### 问题2：文件路径不明确

**位置**: 步骤1（第205-206行）

**问题描述**:
```markdown
**修改文件**：
- `.claude/agents/` 下的19个agent配置文件
- `subagents/dimension_analysis_layer/` 下的19个最新版本文件
```

**影响**: 不清楚是修改哪个文件，还是两者都要修改

**建议修复**:
```markdown
**修改文件**（两个位置都要修改）：
1. `.claude/agents/` 下的11个agent配置文件（用于Task工具调用）
2. `subagents/dimension_analysis_layer/` 下的11个最新版本文件（agent的实际提示词）

修改顺序：先修改subagents/下的版本文件，再同步到.claude/agents/
```

---

#### 问题3：维度顺序未明确

**位置**: 步骤3 Task 1/2/3（第299-316行）

**问题描述**:
```markdown
拼接：cat extracted/neural/v10/layer3.md \
          extracted/narrative/v6/layer3.md \
          ...（11个维度）\
          > part1.md
```

**影响**: 不知道11个维度的拼接顺序，可能导致主提示词结构混乱

**建议修复**:
```markdown
拼接顺序（固定）：
1. neural
2. narrative
3. style
4. rhythm
5. emotion
6. instinct
7. identity
8. drama
9. desire
10. power
11. recognition

拼接命令：
cat extracted/neural/v10/layer3.md \
    extracted/narrative/v6/layer3.md \
    extracted/style/v8/layer3.md \
    extracted/rhythm/v6/layer3.md \
    extracted/emotion/v3/layer3.md \
    extracted/instinct/v3/layer3.md \
    extracted/identity/v3/layer3.md \
    extracted/drama/v3/layer3.md \
    extracted/desire/v3/layer3.md \
    extracted/power/v5/layer3.md \
    extracted/recognition/v3/layer3.md \
    > part1.md
```

---

#### 问题4：meta-integrator修改位置不明确

**位置**: 步骤3（第349-360行）

**问题描述**:
```markdown
**新增要求**：meta-integrator需记录冲突关系
- 在系统提示词末尾添加：
```

**影响**: 不知道修改哪个文件

**建议修复**:
```markdown
**修改文件**（两个位置都要修改）：
1. `.claude/agents/meta-integrator.md`（agent配置）
2. `subagents/generation_layer/meta_integrator/v14.md`（实际提示词）

在系统提示词末尾添加：
```

---

### 🟡 P1问题（建议修复）

#### 问题5：场景1中的矛盾描述

**位置**: 场景1（第92行）

**问题描述**:
```markdown
→ 复制到source_modules/
```

但前面说"取消source_modules/"（第73行）

**影响**: 执行时会困惑

**建议修复**: 删除"复制到source_modules/"这一行

---

#### 问题6：命名不一致

**位置**: 场景2（第103行）

**问题描述**:
```markdown
→ 自动输出extracted/neural_v11_layer*.md
```

但前面说的是层级结构`extracted/neural/v11/layer*.md`

**影响**: 文件路径不一致

**建议修复**:
```markdown
→ 自动输出extracted/neural/v11/layer*.md
```

---

#### 问题7：Layer章节标题匹配规则不明确

**位置**: 步骤1（第221-223行）

**问题描述**:
```markdown
- 提取"## Layer 3"章节 → 保存为 layer3.md
- 提取"## Layer 2"章节 → 保存为 layer2.md
- 提取"## Layer 1"章节 → 保存为 layer1.md
```

**影响**: 如果章节标题格式不同（如"## Layer 3: 哲学机制层"），提取会失败

**建议修复**:
```markdown
提取规则（模糊匹配）：
- 匹配包含"Layer 3"或"哲学机制"的章节 → 保存为 layer3.md
- 匹配包含"Layer 2"或"实现模式"的章节 → 保存为 layer2.md
- 匹配包含"Layer 1"或"禁止清单"的章节 → 保存为 layer1.md

提取范围：从匹配的标题开始，到下一个同级或更高级标题为止
```

---

#### 问题8：conflicts字段的空值处理

**位置**: 步骤3 Step 6（第335-338行）

**问题描述**:
```json
"conflicts": {
  "narrative": ["rhythm"],
  "neural": ["emotion"]
}
```

**影响**: 如果没有冲突，这个字段应该是`{}`还是不存在？

**建议修复**:
```markdown
说明：
- conflicts字段记录维度间的冲突关系
- 如果没有冲突，设置为空对象：`"conflicts": {}`
- 不要省略这个字段
```

---

#### 问题9：版本号规则不明确

**位置**: 步骤4 Step 5（第392行）

**问题描述**:
```markdown
- 主提示词版本：v22 → v22.1（无冲突）或 v23（有冲突）
```

**影响**: 版本号规则不够清晰

**建议修复**:
```markdown
版本号规则：
- 无冲突更新：小版本号+1（v22 → v22.1）
- 有冲突更新：大版本号+1（v22 → v23）
- 多次小版本更新后：v22.1 → v22.2 → v22.3
```

---

#### 问题10：调用meta-integrator的方式不明确

**位置**: 步骤4 Step 4（第384行）

**问题描述**:
```markdown
- 调用meta-integrator重新检测这2个维度的冲突
```

**影响**: 不知道如何调用

**建议修复**:
```markdown
调用方式：
- 使用Task工具，subagent_type="meta-integrator"
- 传入参数：只包含这2个维度的Layer 3内容
- 获取返回：融合后的Layer 3 + 冲突关系
```

---

### 🟢 P2问题（可选修复）

#### 问题11：提取失败的回退策略

**位置**: 步骤1（第225行）

**问题描述**: 没有说明如果提取失败怎么办

**建议补充**:
```markdown
## 异常处理

如果自动提取失败：
1. 检查完整报告是否包含Layer章节
2. 如果包含但提取失败：手动复制粘贴
3. 如果不包含：提示用户重新运行agent
4. 记录失败的维度，最后统一处理
```

---

#### 问题12：旧版本文件的清理策略

**位置**: 未提及

**建议补充**:
```markdown
## 版本管理策略

extracted/目录：
- 保留所有版本（用于回滚）
- 不自动删除旧版本
- 用户可手动删除不需要的版本

元数据文件：
- 每个主提示词版本对应一个元数据文件
- 命名格式：{work_id}_master_prompt_v{n}_meta.json
- 保留所有版本
```

---

#### 问题13：11个维度的完整列表

**位置**: 步骤2（第254-265行）

**问题描述**: 列出了11个维度，但没有说明这是完整列表

**建议补充**:
```markdown
**11个维度（完整列表）**：
1. neural（多巴胺奖励）
2. narrative（叙事结构）
3. style（语言风格）
4. rhythm（节奏控制）
5. emotion（情感认知）
6. instinct（本能维度）
7. identity（身份认同）
8. drama（社会表演）
9. desire（欲望生产）
10. power（权力结构）
11. recognition（承认斗争）

注意：这11个维度是固定的，不能增减
```

---

## 修复优先级

### 立即修复（P0）
1. 问题1：agent数量改为11个
2. 问题2：明确文件修改路径
3. 问题3：明确维度拼接顺序
4. 问题4：明确meta-integrator修改位置

### 建议修复（P1）
5. 问题5-10：修复描述不一致和规则不明确的问题

### 可选修复（P2）
11. 问题11-13：补充异常处理和版本管理策略

---

## 总结

**关键问题**：
- agent数量错误（19个 → 11个）
- 文件路径不明确
- 维度顺序未指定
- 版本号规则不清晰

**建议**：
1. 先修复P0问题（必须）
2. 再修复P1问题（建议）
3. P2问题可以在实施过程中补充
