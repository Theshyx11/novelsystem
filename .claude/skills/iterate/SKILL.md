# iterate

用途：围绕骨架与提纲进行版本化迭代。

对应 prompt：

- `.claude/prompts/iteration/iteration-engine.md`
- `.claude/prompts/evaluation/reader-simulator.md`

优先模板：

- `workspace/skeleton/_template_simulation_log.md`
- `workspace/outline/_template_simulation_log.md`

执行重点：

- 先明确当前有效版本与失效版本
- 结合读者模拟结果标记问题
- 判断问题表现层与来源层
- 决定局部修正还是上游回退
- 给出下一步最小必要动作

禁止事项：

- 不要为了流程顺滑掩盖结构问题
- 不要把所有问题都推成全面重来
- 不要忽略版本依赖关系
