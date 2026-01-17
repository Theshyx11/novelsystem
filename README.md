# 网文创作迭代工程 Agent 团队系统

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-v1.0-purple.svg)
![Agent SDK](https://img.shields.io/badge/Agent%20SDK-Powered-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

一个基于 Claude Code 的模块化、可迭代、可追溯的网文创作AI辅助系统

[快速开始](#-快速开始) • [文档](#-文档) • [示例](#-使用示例) • [贡献](#-贡献指南)

</div>

---

## 📖 项目简介

网文创作迭代工程是一个**人机协作的智能创作系统**，通过 12 个专业 Agent 组成的三层架构，帮助创作者分析对标作品并生成高质量网文内容。

### 使用场景

- 🎯 **对标学习**：深度分析爆款网文的创作技巧
- 📝 **快速起稿**：基于DNA分析生成导语+前三章
- 🔄 **迭代优化**：通过反馈机制持续提升生成质量
- 📚 **知识沉淀**：归档成功配置，复用最佳实践

### 核心理念

以文件夹作为"外部记忆"和"生产车间"，将创作流程拆解为可独立调用和优化的模块。所有产出物都记录生成版本，形成完整的追溯链。

---

## ✨ 核心特性

### 六维DNA分析框架

通过六个维度深度解析对标作品，提取创作DNA：

| 维度 | 分析内容 | 输出 |
|------|----------|------|
| 📝 **文风DNA** | 语言风格、句式节奏、用词特征 | 文风逆向提示词 |
| 🎭 **情节DNA** | 情节结构、冲突设计、伏笔布局 | 情节逆向提示词 |
| 🚀 **开篇DNA** | 开篇钩子、悬念设置、代入感营造 | 开篇逆向提示词 |
| 👤 **角色DNA** | 角色塑造、人设特征、关系网络 | 角色逆向提示词 |
| ⏱️ **节奏DNA** | 叙事节奏、张弛控制、场景切换 | 节奏逆向提示词 |
| 💖 **爽点DNA** | 爽点设计、情绪曲线、读者满足感 | 爽点逆向提示词 |

### 闭环迭代机制

```mermaid
graph LR
    A[对标作品] --> B[DNA分析]
    B --> C[主提示词]
    C --> D[生成草稿]
    D --> E[人类反馈]
    D --> F[AI对比]
    E --> G[定责分析]
    F --> G
    G --> H[迭代优化]
    H --> B
```

### 版本追溯系统

所有产出物都记录生成它的 Agent 版本，确保可追溯：

```yaml
---
generated_by: style_dna_analyzer
agent_version: v2
generated_at: 2026-01-14
work_id: flower_beginning
based_on: 一束花的开始.txt
---
```

---

## 🏗️ 系统架构

系统采用三层 Agent 架构，共 12 个专业 Agent：

```mermaid
graph TB
    subgraph DNA分析层
        A1[文风DNA分析师]
        A2[情节DNA分析师]
        A3[开篇DNA分析师]
        A4[角色DNA分析师]
        A5[节奏DNA分析师]
        A6[爽点DNA分析师]
    end

    subgraph 生成层
        B1[提示词整合师]
        B2[章节生成师]
        B3[完整小说生成师]
    end

    subgraph 迭代层
        C1[对比分析师]
        C2[定责分析师]
        C3[迭代优化师]
    end

    A1 --> B1
    A2 --> B1
    A3 --> B1
    A4 --> B1
    A5 --> B1
    A6 --> B1
    B1 --> B2
    B2 --> B3
    B2 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> A1
```

---

## 🚀 安装指南

### 环境要求

- **Claude Code**：需安装 [Claude Code CLI](https://github.com/anthropics/claude-code)
- **Git**：用于版本管理
- **Python 3.8+**（可选）：用于自定义扩展

### 安装步骤

1. **克隆仓库**

```bash
git clone https://github.com/Theshyx11/novelsystem.git
cd novelsystem
```

2. **配置 Claude Code**

确保已安装并配置 Claude Code：

```bash
# 验证安装
claude --version

# 进入项目目录
cd novelsystem
```

3. **阅读文档**

查看完整的使用说明：

```bash
# 在编辑器中打开
code CLAUDE.md
```

---

## 🎯 快速开始

以下是一个完整的使用示例，从零开始创作一篇网文：

### 步骤 1：初始化项目

在 Claude Code 中执行：

```
初始化项目
```

系统会询问：
- 项目名称：例如 "都市爽文创作"
- 对标作品文件路径：例如 `e:\novels\reference.txt`
- 对标作品简称（work_id）：例如 "dushi01"
- 对标作品全名：例如 "都市修仙大佬"
- 作品类型：例如 "都市"

### 步骤 2：执行 DNA 分析

```
执行DNA分析
```

系统会：
1. 读取对标作品
2. 依次调用 6 个 DNA 分析 Agent
3. 生成 6 份 DNA 报告到 `workspace/dna_analysis/dushi01/`

### 步骤 3：整合主提示词

```
整合主提示词
```

系统会：
1. 读取 6 份 DNA 报告
2. 调用提示词整合师
3. 生成主提示词到 `workspace/master_prompt/dushi01_master_prompt_v1.md`

### 步骤 4：生成初稿

```
生成初稿
```

系统会：
1. 基于主提示词生成导语+前三章
2. 保存草稿到 `workspace/drafts/dushi01_draft_v1.md`
3. 创建反馈模板

### 步骤 5：审阅并反馈

打开 `workspace/feedback/dushi01_draft_v1_feedback.md`，填写反馈：

```markdown
## 人类反馈

### 优点
- 开篇节奏不错
- 主角人设有吸引力

### 问题
- 爽点不够密集
- 女主出场太晚

### 建议
- 前三章至少要有2个打脸情节
- 第一章就让女主出场
```

### 步骤 6：执行对比分析

```
执行对比分析
```

系统会生成 AI 反馈报告，对比草稿与对标作品的差距。

### 步骤 7：开始迭代

```
开始迭代
```

系统会：
1. 定责分析：找出问题根源
2. 确认迭代：展示需要优化的 Agent
3. 执行迭代：生成新版 Agent 并重新生成

### 步骤 8：生成完整短篇（可选）

初稿满意后，可扩展为 16000 字完整小说：

```
生成完整短篇
```

### 步骤 9：归档配置

确认配置成功后，归档以便复用：

```
归档配置
```

---

## 📚 详细使用说明

### Skill 1: 初始化项目

**触发词**：`初始化项目`

**功能**：
- 添加对标作品到项目
- 创建项目配置文件
- 初始化工作区目录

**输入参数**：
- 项目名称
- 对标作品文件路径
- work_id（3-6个字符，如 "zdxs"、"dushi01"）
- work_name（作品全名）
- genre（作品类型）

**输出**：
- `workspace/project_config.json` - 项目元信息
- `workspace/reference_works/{work_name}.txt` - 对标作品副本
- `workspace/golden_rules.md` - 黄金规则初始化

---

### Skill 2: 执行DNA分析

**触发词**：`执行DNA分析`

**前置条件**：已初始化项目

**功能**：
- 调用 6 个 DNA 分析 Agent
- 生成 6 份 DNA 报告
- 记录 Agent 版本信息

**Agent 调用顺序**：
1. `/style-dna` → 文风DNA
2. `/plot-dna` → 情节DNA
3. `/opening-dna` → 开篇DNA
4. `/character-dna` → 角色DNA
5. `/rhythm-dna` → 节奏DNA
6. `/emotion-dna` → 爽点DNA

**输出**：
- `workspace/dna_analysis/{work_id}/style_dna_v{n}_{date}.md`
- `workspace/dna_analysis/{work_id}/plot_dna_v{n}_{date}.md`
- ... (共6份报告)

---

### Skill 3: 整合主提示词

**触发词**：`整合主提示词`

**前置条件**：已完成 DNA 分析

**功能**：
- 读取 6 份 DNA 报告
- 调用 `/prompt-integrator`
- 整合为统一的创作指令

**输出**：
- `workspace/master_prompt/{work_id}_master_prompt_v{n}.md`
- 包含 6 份 DNA 报告的版本追溯信息

---

### Skill 4: 生成初稿

**触发词**：`生成初稿`

**前置条件**：已整合主提示词

**功能**：
- 调用 `/chapter-generator`
- 生成导语 + 前三章
- 创建反馈模板

**输出**：
- `workspace/drafts/{work_id}_draft_v{n}.md` - 初稿内容
- `workspace/feedback/{work_id}_draft_v{n}_feedback.md` - 反馈模板

---

### Skill 5: 执行对比分析

**触发词**：`执行对比分析`

**前置条件**：已生成初稿

**功能**：
- 调用 `/comparison-agent`
- 对比草稿与对标作品
- 生成 AI 反馈报告

**输出**：
- `workspace/feedback/{work_id}_ai_comparison_v{n}.md`

---

### Skill 6: 开始迭代

**触发词**：`开始迭代`

**前置条件**：已有人类反馈和 AI 反馈

**功能**：
- 调用 `/attribution-agent` 定责分析
- 调用 `/iteration-agent` 优化 Agent
- 自动重启生成流程

**迭代层级**：
- **DNA分析Agent迭代**：重新分析 → 重新整合 → 重新生成
- **提示词整合师迭代**：重新整合 → 重新生成
- **章节生成师迭代**：直接重新生成

**输出**：
- `subagents/{layer}/{agent_name}/v{n+1}.md` - 新版 Agent
- 更新 `.claude/agents/{agent-name}.md` - 同步运行时配置
- 更新 `workspace/golden_rules.md` - 新增黄金规则

---

### Skill 7: 归档成功配置

**触发词**：`归档配置`

**前置条件**：用户确认当前配置成功

**功能**：
- 归档所有 Agent 版本
- 归档 DNA 报告和主提示词
- 归档成功草稿
- 创建归档说明

**输出**：
- `workspace/archive/{genre}/{work_id}_{date}/` - 归档目录
- 包含 README.md 说明归档内容

---

### Skill 8: 查看状态

**触发词**：`当前状态`

**功能**：
- 扫描所有对标作品
- 汇总各项目状态
- 以表格形式展示

**输出示例**：

| work_id | work_name | DNA分析 | 主提示词 | 草稿 | 完整小说 | Agent版本 |
|---------|-----------|---------|----------|------|----------|-----------|
| dushi01 | 都市修仙大佬 | 6/6 ✓ | v2 | v3 | ✓ | DNA:v2, Gen:v1 |

---

### Skill 9: 生成完整短篇

**触发词**：`生成完整短篇`

**前置条件**：已有初稿

**功能**：
- 调用 `/novel-generator`
- 基于初稿扩展为 16000 字完整小说
- 保持风格和人设一致

**输出**：
- `workspace/novel/{work_id}_novel.md` - 完整小说

---

## 🤖 Agent 团队详解

### DNA 分析层（6个）

| Agent | 命令 | 职责 | 输出 |
|-------|------|------|------|
| 文风DNA分析师 | `/style-dna` | 分析语言风格、句式节奏、用词特征 | 文风逆向提示词 |
| 情节DNA分析师 | `/plot-dna` | 分析情节结构、冲突设计、伏笔布局 | 情节逆向提示词 |
| 开篇DNA分析师 | `/opening-dna` | 分析开篇钩子、悬念设置、代入感 | 开篇逆向提示词 |
| 角色DNA分析师 | `/character-dna` | 分析角色塑造、人设特征、关系网络 | 角色逆向提示词 |
| 节奏DNA分析师 | `/rhythm-dna` | 分析叙事节奏、张弛控制、场景切换 | 节奏逆向提示词 |
| 爽点DNA分析师 | `/emotion-dna` | 分析爽点设计、情绪曲线、满足感 | 爽点逆向提示词 |

### 生成层（3个）

| Agent | 命令 | 职责 | 输出 |
|-------|------|------|------|
| 提示词整合师 | `/prompt-integrator` | 整合六维DNA为统一创作指令 | 主生成提示词 |
| 章节生成师 | `/chapter-generator` | 根据主提示词生成内容 | 导语+前三章 |
| 完整小说生成师 | `/novel-generator` | 基于初稿扩展为完整短篇 | 16000字完整小说 |

### 迭代层（3个）

| Agent | 命令 | 职责 | 输出 |
|-------|------|------|------|
| 对比分析师 | `/comparison-agent` | 对比生成内容与对标作品 | AI反馈报告 |
| 定责分析师 | `/attribution-agent` | 定位问题出在哪个Agent | 定责报告+迭代建议 |
| 迭代优化师 | `/iteration-agent` | 优化指定Agent的系统提示词 | 新版Agent提示词 |

---

## 📂 文件结构

```
novelsystem/
├── CLAUDE.md                          # 项目完整说明书
├── README.md                          # 本文件
├── .gitignore                         # Git配置
├── .claude/                           # Claude Code配置
│   └── agents/                        # 12个Agent运行时配置
│       ├── style-dna.md
│       ├── plot-dna.md
│       ├── opening-dna.md
│       ├── character-dna.md
│       ├── rhythm-dna.md
│       ├── emotion-dna.md
│       ├── prompt-integrator.md
│       ├── chapter-generator.md
│       ├── novel-generator.md
│       ├── comparison-agent.md
│       ├── attribution-agent.md
│       └── iteration-agent.md
├── subagents/                         # Agent版本库（版本追溯）
│   ├── dna_analysis_layer/           # DNA分析层
│   │   ├── style_dna_analyzer/
│   │   │   ├── v1.md
│   │   │   ├── v2.md
│   │   │   └── changelog.md
│   │   ├── plot_dna_analyzer/
│   │   ├── opening_dna_analyzer/
│   │   ├── character_dna_analyzer/
│   │   ├── rhythm_dna_analyzer/
│   │   └── emotion_dna_analyzer/
│   ├── generation_layer/             # 生成层
│   │   ├── prompt_integrator/
│   │   ├── chapter_generator/
│   │   └── novel_generator/
│   └── iteration_layer/              # 迭代层
│       ├── comparison_agent/
│       ├── attribution_agent/
│       └── iteration_agent/
├── workspace/                         # 工作区（.gitignore排除）
│   ├── project_config.json           # 项目配置
│   ├── reference_works/              # 对标作品
│   ├── dna_analysis/                 # DNA分析报告
│   ├── master_prompt/                # 主生成提示词
│   ├── drafts/                       # 初稿
│   ├── novel/                        # 完整小说
│   ├── feedback/                     # 反馈文件
│   ├── archive/                      # 归档
│   └── golden_rules.md               # 黄金规则
├── skill/                            # 技能库（Python扩展）
├── mcp/                              # MCP服务器配置
├── plugin/                           # 插件库
└── hook/                             # 钩子库
```

---

## 🔄 工作流程

完整的创作迭代流程：

```mermaid
graph TB
    Start([开始]) --> Init[Skill 1: 初始化项目]
    Init --> DNA[Skill 2: 执行DNA分析]
    DNA --> Integrate[Skill 3: 整合主提示词]
    Integrate --> Draft[Skill 4: 生成初稿]
    Draft --> Review{初稿满意?}

    Review -->|否| Compare[Skill 5: 执行对比分析]
    Compare --> Feedback[填写人类反馈]
    Feedback --> Iterate[Skill 6: 开始迭代]
    Iterate --> DNA

    Review -->|是| Novel{需要完整小说?}
    Novel -->|是| Generate[Skill 9: 生成完整短篇]
    Novel -->|否| Archive[Skill 7: 归档配置]
    Generate --> Archive

    Archive --> End([完成])
```

---

## 🔍 版本追溯机制

所有产出物都包含版本元数据，形成完整追溯链：

### DNA 报告

```yaml
---
generated_by: style_dna_analyzer
agent_command: /style-dna
agent_version: v2
generated_at: 2026-01-14T10:30:00
work_id: dushi01
work_name: 都市修仙大佬
---
```

### 主提示词

```yaml
---
version: v1
work_id: dushi01
work_name: 都市修仙大佬
based_on:
  style_dna: dushi01/style_dna_v2_2026-01-14
  plot_dna: dushi01/plot_dna_v2_2026-01-14
  # ... 其他4个维度
integrator_version: v1
generated_at: 2026-01-14T11:00:00
---
```

### 草稿

```yaml
---
based_on_prompt: dushi01_master_prompt_v1
generator_version: v1
generated_at: 2026-01-14T12:00:00
work_id: dushi01
work_name: 都市修仙大佬
---
```

通过这些元数据，可以追溯任何产出物的完整生成历史。

---

## ❓ 常见问题

### Q1: 如何管理多个对标作品？

每个对标作品使用独立的 `work_id`，所有产出物都会按 `work_id` 组织。

```bash
# 添加第一个作品
初始化项目  # work_id: "dushi01"

# 添加第二个作品
初始化项目  # work_id: "xuanhuan01"
```

查看所有项目状态：

```bash
当前状态
```

### Q2: 迭代时如何选择优化哪个 Agent？

系统会自动定责分析，推荐需要优化的 Agent。例如：

- 文风问题 → 迭代 `style_dna_analyzer`
- 情节问题 → 迭代 `plot_dna_analyzer`
- 生成逻辑问题 → 迭代 `chapter_generator`

### Q3: 如何复用成功的配置？

使用归档功能：

```bash
归档配置  # 归档到 workspace/archive/{genre}/{work_id}_{date}/
```

归档后，可以查看 `README.md` 了解该配置的 Agent 版本号，手动切换到对应版本。

### Q4: 生成的内容 AI 味太重怎么办？

1. 填写详细的人类反馈，指出具体的 AI 味表现
2. 执行对比分析，让 AI 识别与对标作品的差距
3. 开始迭代，系统会自动优化相关 Agent
4. 查看 `workspace/golden_rules.md`，积累反 AI 味规则

### Q5: 如何自定义 Agent？

1. 在 `subagents/{layer}/{agent_name}/` 下创建新版本
2. 更新 `.claude/agents/{agent-name}.md` 运行时配置
3. 在 `changelog.md` 中记录变更

### Q6: workspace 目录为什么不上传到 Git？

`workspace/` 包含真实的创作数据和对标作品，属于隐私内容，已在 `.gitignore` 中排除。只有模板文件会被保留。

---

## 🛠️ 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| AI 引擎 | Claude Sonnet 4.5 | Agent 核心推理能力 |
| 框架 | Claude Code CLI | Agent 调度和管理 |
| Agent SDK | Claude Agent SDK | 自定义 Agent 开发 |
| 文档格式 | Markdown + YAML | 配置和产出物格式 |
| 版本控制 | Git | 代码版本管理 |
| 扩展语言 | Python 3.8+ | 自定义技能开发 |

---

## 🤝 贡献指南

欢迎参与项目改进！

### 贡献方式

1. **报告 Bug**
   - 在 [Issues](https://github.com/Theshyx11/novelsystem/issues) 中描述问题
   - 包含复现步骤和环境信息

2. **提出新功能**
   - 在 Issues 中提交 Feature Request
   - 说明使用场景和预期效果

3. **提交 Pull Request**
   - Fork 本仓库
   - 创建功能分支：`git checkout -b feature/amazing-feature`
   - 提交更改：`git commit -m 'feat: add amazing feature'`
   - 推送分支：`git push origin feature/amazing-feature`
   - 创建 Pull Request

### 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/)：

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `refactor:` 重构
- `test:` 测试
- `chore:` 构建/工具链

---

## 📄 许可证

本项目采用 [MIT License](LICENSE) 开源。

```
MIT License

Copyright (c) 2026 Theshyx11

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 致谢

- **Anthropic**：提供强大的 Claude AI 能力
- **Claude Code**：优秀的 AI 辅助开发工具
- **Claude Agent SDK**：灵活的 Agent 开发框架
- **网文创作社区**：提供宝贵的创作经验和反馈

---

## 📞 联系方式

- **项目主页**：[GitHub Repository](https://github.com/Theshyx11/novelsystem)
- **问题反馈**：[GitHub Issues](https://github.com/Theshyx11/novelsystem/issues)

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给个 Star！**

Made with ❤️ by [Theshyx11](https://github.com/Theshyx11)

</div>
