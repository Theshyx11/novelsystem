# Skill: 发布小说

**触发词**: `发布小说` / `投稿`

**版本**: v2.0

**功能**: 完整的发布流程：生成完整小说 → 语义清洗 → 转 docx → 用户确认 → 发送给编辑

---

## 前置条件

- `workspace/drafts/{work_id}/` 下有初稿
- `workspace/master_prompt/{work_id}/` 下有主提示词
- `tools/submission/config.json` 已配置邮箱
- `tools/submission/editors.json` 已导入编辑

---

## 操作步骤

### Step 1: 生成完整小说

调用 novel-generator 生成完整短篇：

```
Agent(
  subagent_type="novel-generator",
  description="生成完整短篇",
  prompt="根据 {work_id} 的最新初稿和主提示词，生成完整短篇网文。
  初稿路径：workspace/drafts/{work_id}/ 下最新版本
  主提示词路径：workspace/master_prompt/{work_id}/ 下最新版本
  输出路径：workspace/novel/{work_id}/{work_id}_novel_v{n}.md"
)
```

### Step 2: 语义清洗（主会话大模型执行，禁止用脚本）

**核心原则**：清洗后的文稿必须是一篇"纯粹的小说"——就像一个人类作者写完后直接发给编辑的稿子。任何暴露 AI 工作流程的痕迹都必须清除。

**为什么不用脚本**：AI 生成的工作痕迹每次可能不同，位置不固定，格式不固定。只有大模型能做语义判断——"这段内容是给读者看的，还是给我们自己看的"。

#### 2.1 读取全文

在主会话中 Read 生成的 md 文件，逐段审查。

#### 2.2 语义判断标准

对文件中的每一段内容，问一个问题：

> **"一个人类作者把稿子发给编辑，这段内容会出现吗？"**

- 如果会 → 保留
- 如果不会 → 删除

具体来说，以下内容**绝对不会出现在投稿中**：

**工作流元数据**（任何形式）：
- 版本号、work_id、生成日期、生成器版本
- 基于哪个初稿、基于哪个主提示词
- 机制一致性说明、一致性备注
- 反 AI 味合规声明

**生成说明**（任何形式）：
- 元数据块、扩展策略、机制一致性检查
- 反 AI 味规则执行报告
- 故事闭环说明、人物设定说明
- 载体/场景/节奏/情感机制描述

**Markdown 格式标记**（不属于正文的）：
- YAML frontmatter（`---` 包裹的元数据块）
- `## 生成说明` 等工作标题
- `**元数据**:` 等加粗标签

**内部术语**（任何位置）：
- "反AI味"、"机制一致性"、"载体机制"、"Zeigarnik"
- "维度分析"、"主提示词"、"生成器"
- "work_id"、"master_prompt"、"generator_version"
- 任何提到我们工作系统的词汇

#### 2.3 清洗操作（必须用 Read/Grep/Edit 工具，禁止写脚本）

**操作步骤**：

1. 用 Grep 定位所有元数据行：
   ```
   Grep(pattern="work_id|based_on|generator|anti_ai|mechanism|END v\d", path=小说文件, -n=true)
   ```
2. 用 Read 查看每处上下文，确认是元数据而非正文
3. 用 Edit 逐块删除（每次删一个完整的元数据块，包括前后的 `---` 分隔线）
4. 删除文件头的 frontmatter（标题行 + work_id + 版本号等到第一个 `---` 之前的所有内容）
5. 确保文件第一行就是小说正文（导语第一句话）
6. 确保文件最后一行就是小说正文，无多余 `---`
7. 直接在原文件上修改，不需要另存新文件

#### 2.4 注意事项

- **不要误删正文**：小说中角色的对话、心理描写、场景描写都是正文
- **不要过度清洗**：章节编号（01、02、03）如果是正文格式的一部分，保留
- **保持原文不动**：清洗只是删除非正文内容，不修改任何正文文字

### Step 3: 自检

清洗完成后，主会话执行两层检查：

**第一层：关键词扫描**

```
Grep(pattern="work_id|generator_version|master_prompt|反AI味|机制一致性|扩展策略|based_on|novel_generator|chapter_generator|dimension|layer[23]|Zeigarnik|维度分析", path=清洗后的文件)
```

匹配数必须 = 0。如果 > 0，定位并删除残留内容。

**第二层：语义复查**

读取清洗后文件的前 10 行和后 10 行，确认：
- 前 10 行：全部是小说正文
- 后 10 行：全部是小说正文，最后一行是故事结尾

### Step 4: 转换为 docx

```bash
python tools/submission/submit.py convert {清洗后的md文件路径}
```

docx 文件自动存到 `tools/submission/manuscripts/`。

### Step 5: 用户确认

向用户报告：

```
清洗完成，已转换为 docx。

文件位置：tools/submission/manuscripts/{文件名}.docx

自检结果：
- ✓ 关键词扫描：0 处残留
- ✓ 前10行：全部是正文
- ✓ 后10行：全部是正文

请你打开 docx 文件检查：
1. 格式是否正确
2. 有没有残留的工作痕迹
3. 内容是否完整（开头结尾没被误删）

确认无误后，我进入投稿流程。
```

等待用户确认。

### Step 6: 投稿流程

用户确认后，询问投稿参数：

1. **目标编辑**：按类型/平台筛选，还是全部？
2. **使用哪个邮箱**：163(沈迟) / QQ(陆筠) / Gmail(程晚)？
3. **每篇发给几个编辑**：限制数量？

然后执行：

```bash
# 先 dry-run 确认分配
python tools/submission/submit.py batch --manuscript {文件名}.docx --account {账户} --genre {类型} --limit {数量} --dry-run

# 用户确认后正式发送
python tools/submission/submit.py batch --manuscript {文件名}.docx --account {账户} --genre {类型} --limit {数量}
```

---

## 注意事项

1. **清洗由大模型执行，不用脚本**：AI 的工作痕迹每次不同，只有语义判断能确保彻底清除
2. **判断标准只有一个**："人类作者发给编辑的稿子里，会有这段内容吗？"
3. **转换后必须用户确认**：自检可能遗漏，人工检查是最后防线
4. **发送前必须 dry-run**：先看分配结果，确认无误再正式发送
5. **冷却期自动检查**：submit.py 会自动跳过冷却期内的编辑
