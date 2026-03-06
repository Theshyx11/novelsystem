### Step 5: 分批维度分析（避免API并发限制）

**重要**：为避免触发API并发限制（429错误），采用分批执行策略，每批最多3个并发agent。

根据维度选择结果，按以下批次顺序执行：

**批次1：Tier 1核心维度（3个）**

同时发起3个Task（后台运行）：

```
Task(subagent_type="Neural Dimension Analyzer", description="神经维度分析{work_id}",
     prompt="分析 {work_id}，读取 workspace/reference_works/ 下对应文件，保存到 workspace/dimension_analysis/{work_id}/",
     run_in_background=true)
Task(subagent_type="Narrative Dimension Analyzer", description="叙事维度分析{work_id}",
     prompt="...", run_in_background=true)
Task(subagent_type="Style Dimension Analyzer", description="风格维度分析{work_id}",
     prompt="...", run_in_background=true)
```

**等待批次1全部完成后，继续批次2**

**批次2：Tier 1剩余维度（2个）**

同时发起2个Task（后台运行）：

```
Task(subagent_type="Rhythm Dimension Analyzer", description="节奏维度分析{work_id}",
     prompt="...", run_in_background=true)
Task(subagent_type="Emotion Dimension Analyzer", description="情感维度分析{work_id}",
     prompt="...", run_in_background=true)
```

**等待批次2全部完成后，继续批次3**

**批次3：Tier 2游戏特定维度（每批最多3个）**

从维度选择结果的 `tier2_game_specific` 中提取选中的维度，按3个一批分批调用。

维度ID到subagent_type的映射：

| 维度ID | subagent_type |
|:---|:---|
| power_dimension | power-dimension |
| recognition_dimension | recognition-dimension |
| identity_dimension | identity-dimension |
| justice_dimension | justice-dimension |
| drama_dimension | drama-dimension |
| desire_dimension | desire-dimension |
| archetype_dimension | archetype-dimension |
| ritual_dimension | ritual-dimension |

示例（假设选中6个Tier 2维度）：

**批次3a（前3个）**：
```
Task(subagent_type="power-dimension", ..., run_in_background=true)
Task(subagent_type="recognition-dimension", ..., run_in_background=true)
Task(subagent_type="identity-dimension", ..., run_in_background=true)
```

等待批次3a完成后，继续批次3b

**批次3b（后3个）**：
```
Task(subagent_type="justice-dimension", ..., run_in_background=true)
Task(subagent_type="drama-dimension", ..., run_in_background=true)
Task(subagent_type="desire-dimension", ..., run_in_background=true)
```

**批次4：Tier 2.5本能维度**（跨游戏通用，标准模式也调用）：

```
Task(subagent_type="instinct-dimension", description="本能维度分析{work_id}", prompt="...", run_in_background=true)
```

**批次5：Tier 3情境维度（仅深度模式，每批最多3个）**

| 维度ID | subagent_type |
|:---|:---|
| space_dimension | space-dimension |
| time_dimension | time-dimension |
| body_dimension | body-dimension |
| game_dimension | game-dimension |
| myth_dimension | myth-dimension |

按3个一批分批调用（与批次3相同策略）。

> **分批策略说明**：
> - 每批最多3个并发agent，避免触发API 429错误
> - 必须等待前一批全部完成后再启动下一批
> - 如遇429错误，等待30秒后重试
> - 总耗时：约15-20分钟（取决于维度数量）

> **Fallback**：如果某个 agent 不可用（报 "Agent type not found"），使用 `general-purpose` 替代，prompt 中指定读取 `subagents/dimension_analysis_layer/{dimension_name}_analyzer/` 下最新版本的提示词文件。
