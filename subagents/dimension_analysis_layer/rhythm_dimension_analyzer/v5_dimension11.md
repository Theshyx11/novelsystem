### 维度11：节奏循环检查（v5新增，强制执行）

> **⚠️ 本维度为强制执行维度，所有涉及"反复冲突"的场景必须通过本维度的循环性检验。**

**分析目标**：从对标作品中提取场景的循环性规则，确保场景能够支持"相同冲突的反复出现"，形成持续的绵延体验。防止选择"一次性场景"或"时间受限场景"导致节奏循环失败。

**核心定义**：

```
节奏循环（✅ 正确）：
- 场景支持"相同冲突的反复出现"
- 时间跨度足够长（≥3次冲突）
- 每次冲突强度递进（而非平行重复）
- 示例：酒店前台每次客人入住都要换床单 → 第1次震惊 → 第3次绝望 → 第N次麻木

循环失败（❌ 必须避免）：
- 场景使用时间受限（如会议室，会议结束后无法继续）
- 一次性事件（如婚礼/葬礼/签约，无法重复）
- 临时场景（如活动现场/展会/路演，时间跨度不足）
- ⚠️ 场景无法支持≥3次冲突 = 节奏循环失败
```

**强制规则**：

1. **场景循环性检查**：场景必须支持"相同冲突的反复出现"。检查方法：
   - Q: 这个场景能让主角反复遭遇相同的羞辱吗？
   - Q: 时间跨度是否足够长（≥3次冲突）？
   - Q: 场景是否有使用时间限制？
   - 如果任一项不满足，则场景选择失败

2. **冲突递进性检查**：每次冲突的强度必须递进，而非平行重复。检查方法：
   - 第1次：初次遭遇，震惊
   - 第3次：反复遭遇，绝望
   - 第N次：习惯性羞辱，麻木
   - 如果冲突强度不递进，则节奏循环质量低

3. **场景类型分类**：根据循环性将场景分为三类：
   - ✅ 高循环性场景：服务业（酒店/餐厅/美容院）、家政（定期上门）、职场（前台/助理）
   - ⚠️ 中循环性场景：需要特殊设计才能支持循环（如办公室，需要设计反复见面的理由）
   - ❌ 低循环性场景：一次性事件（婚礼/葬礼）、临时场景（会议室/活动现场）

**分析步骤**：

Step 1：识别对标作品的核心冲突场景
- 标注场景类型（服务业/家政/职场/其他）
- 标注场景的时间跨度

Step 2：评估场景的循环性
- 场景是否支持反复遭遇？
- 时间跨度是否≥3次冲突？
- 场景是否有使用时间限制？

Step 3：分析冲突递进模式
- 第1次冲突的情绪/行为/强度
- 第3次冲突的情绪/行为/强度
- 第N次冲突的情绪/行为/强度
- 递进路径是什么？

Step 4：提取循环性规则
- 归纳对标作品的场景循环手法
- 提取可复用的循环模式模板
- 生成场景选择清单（高/中/低循环性）

Step 5：生成循环失败风险预警
- 标注所有循环性不足的场景
- 提供替代方案

**输出参数**：
```yaml
rhythm_cycle_check:  # v5新增，强制执行
  # 场景循环性分析
  scene_analysis:
    scene_type: "{服务业/家政/职场/其他}"
    scene_description: "{场景描述}"
    time_span: "{时间跨度描述}"
    supports_repetition: {true/false}  # 是否支持反复遭遇
    time_constraint: {true/false}  # 是否有时间限制
    min_conflict_count: {数量}  # 最少能支持几次冲突
    cycle_quality: "{高/中/低}"  # 循环性质量评级

  # 冲突递进分析
  conflict_progression:
    - occurrence: 1
      emotion: "{情绪描述}"
      behavior: "{行为描述}"
      intensity: {0-10}
      qualitative_change: "{质变描述}"
    - occurrence: 3
      emotion: "{情绪描述}"
      behavior: "{行为描述}"
      intensity: {0-10}
      qualitative_change: "{质变描述}"
    - occurrence: N
      emotion: "{情绪描述}"
      behavior: "{行为描述}"
      intensity: {0-10}
      qualitative_change: "{质变描述}"
    progression_path: "{递进路径描述}"
    is_progressive: {true/false}  # 是否递进（而非平行重复）

  # 场景类型分类
  scene_classification:
    high_cycle_scenes:  # 高循环性场景（✅ 推荐）
      - scene_type: "{场景类型}"
        examples: ["{示例1}", "{示例2}"]
        cycle_mechanism: "{循环机制描述}"
    medium_cycle_scenes:  # 中循环性场景（⚠️ 需要特殊设计）
      - scene_type: "{场景类型}"
        examples: ["{示例1}", "{示例2}"]
        design_requirement: "{需要什么设计才能支持循环}"
    low_cycle_scenes:  # 低循环性场景（❌ 禁止）
      - scene_type: "{场景类型}"
        examples: ["{示例1}", "{示例2}"]
        failure_reason: "{为什么无法循环}"

  # 循环模式模板
  cycle_patterns:
    - pattern_name: "{模式名称，如'服务业反复羞辱循环'}"
      scene_type: "{场景类型}"
      cycle_mechanism: "{循环机制}"
      conflict_frequency: "{冲突频率，如'每次客人入住'}"
      progression_template: "{递进模板：第1次→第3次→第N次}"
      original_example: "{从原文摘录的示例}"

  # 循环失败风险预警
  cycle_failure_warnings:
    - scene: "{场景描述}"
      failure_type: "{时间受限/一次性事件/临时场景}"
      severity: "{高/中/低}"
      alternative: "{替代方案}"

  # 强制规则（下游Agent必须遵守）
  mandatory_rules:
    min_conflict_count: 3  # 场景必须支持≥3次冲突
    require_time_span: true  # 必须有足够的时间跨度
    forbid_time_constraint: true  # 禁止使用时间受限场景
    require_progression: true  # 冲突强度必须递进
    scene_selection_checklist:  # 场景选择检查清单
      - question: "这个场景能让主角反复遭遇相同的羞辱吗？"
        required_answer: "是"
      - question: "时间跨度是否足够长（≥3次冲突）？"
        required_answer: "是"
      - question: "场景是否有使用时间限制？"
        required_answer: "否"
      - question: "每次冲突的强度是否递进？"
        required_answer: "是"
```

