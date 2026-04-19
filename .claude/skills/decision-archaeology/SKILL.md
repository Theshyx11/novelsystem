# decision-archaeology

用途：对标作品做决策考古，产出可进入案例库的结构化结果。

对应 prompt：

- `.claude/prompts/archaeology/decision-archaeologist.md`

优先模板：

- `workspace/case_library/_templates/case-template.md`
- `workspace/case_library/_templates/decision-model-template.md`

执行重点：

- 先写作品总判断，再找决策节点
- 识别真节点，不制造伪节点
- 区分骨架层与提纲层
- 对每个节点抽取情境、选项、选择、原因、影响
- 把结论分类为类型通用、作者偏好、待验证
- 只提炼可显性化决策，不假装完整重建作者思维
- 标记当前样本暴露出的默会残差风险

禁止事项：

- 不要复述剧情冒充分析
- 不要堆技法名词
- 不要用固定层数模板硬套作品
- 不要把案例库写成“作者大脑复制品”
