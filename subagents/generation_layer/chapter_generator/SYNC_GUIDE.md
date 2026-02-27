# 手动同步指南

## 已完成的工作

✅ 创建了 `subagents/generation_layer/chapter_generator/v2.md`（新版系统提示词）
✅ 更新了 `subagents/generation_layer/chapter_generator/changelog.md`（版本变更记录）

## 需要手动完成的工作

由于权限限制，你需要手动将 v2.md 的内容复制到运行时配置文件：

### 步骤1：复制内容
从以下文件复制完整内容：
```
e:\novelprintmoney\subagents\generation_layer\chapter_generator\v2.md
```

### 步骤2：粘贴到运行时配置
粘贴到以下文件（保留前面的元数据部分）：
```
e:\novelprintmoney\.claude\agents\chapter-generator.md
```

### 步骤3：确保元数据正确
运行时配置文件的开头应该是：
```yaml
---
name: chapter-generator
description: 章节生成师，根据主生成提示词创作网文章节内容。用于生成导语和前三章草稿。
tools: Read, Write
model: sonnet
---
```

然后紧接着是 v2.md 的全部内容（从 `# 【章节生成师】v2.0` 开始）。

## 验证清单

完成后，请检查：
- [ ] `.claude/agents/chapter-generator.md` 的第8行是 `# 【章节生成师】v2.0`（不是v1.0）
- [ ] 文件包含4个新增模块：第一性原理执行指南、商业短篇硬性约束、钩子设计执行规则、执行自检清单
- [ ] 文件末尾包含完整的版本说明

## 文件位置汇总

| 文件类型 | 路径 | 状态 |
|:---|:---|:---|
| v2版本库 | `e:\novelprintmoney\subagents\generation_layer\chapter_generator\v2.md` | ✅ 已创建 |
| v1版本库 | `e:\novelprintmoney\subagents\generation_layer\chapter_generator\v1.md` | ✅ 保留 |
| 变更日志 | `e:\novelprintmoney\subagents\generation_layer\chapter_generator\changelog.md` | ✅ 已更新 |
| 运行时配置 | `e:\novelprintmoney\.claude\agents\chapter-generator.md` | ⚠️ 需手动更新 |
