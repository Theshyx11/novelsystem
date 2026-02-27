# Sync Guide - Rhythm Dimension Analyzer v2

## 同步说明

由于v2版本文件较大，需要手动同步到运行时配置。

## 需要同步的文件

1. **源文件（版本库）**：`e:\novelprintmoney\subagents\dimension_analysis_layer\rhythm_dimension_analyzer\v2.md`
2. **目标文件（运行时配置）**：`e:\novelprintmoney\.claude\agents\rhythm-dimension.md`

## 同步步骤

### 方法1：直接复制（推荐）

```bash
# 在项目根目录执行
cp subagents/dimension_analysis_layer/rhythm_dimension_analyzer/v2.md .claude/agents/rhythm-dimension.md
```

### 方法2：手动编辑

1. 打开源文件：`subagents/dimension_analysis_layer/rhythm_dimension_analyzer/v2.md`
2. 复制全部内容
3. 打开目标文件：`.claude/agents/rhythm-dimension.md`
4. 替换全部内容
5. 保存

## 验证同步

同步完成后，检查以下内容：

1. ✅ 元数据中的version字段是否为v2
2. ✅ 是否包含"维度8：可执行规则提取"
3. ✅ 输出格式中是否包含"八、可执行规则清单"
4. ✅ YAML参数中是否包含`executable_rules`字段
5. ✅ 关键原则是否有6条（包含"规则提取"）
6. ✅ 验证标准是否有12条

## 同步完成标志

当`.claude/agents/rhythm-dimension.md`文件的version字段显示为v2时，同步完成。

## 注意事项

- 不要删除v1版本文件（`subagents/dimension_analysis_layer/rhythm_dimension_analyzer/v1.md`）
- 确保changelog.md已更新
- 同步后可以通过`/rhythm-dimension`命令调用v2版本
