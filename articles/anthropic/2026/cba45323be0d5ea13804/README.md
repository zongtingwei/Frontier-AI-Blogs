# Claude 5 代模型的上下文工程新规则

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-24

文章介绍团队为 Claude Opus 5、Claude Fable 5 等模型删去超过80%的 Claude Code 系统提示词，在其编程评估中未观察到可测损失。经验重点是减少重复、冲突和过度约束，将工具使用说明放入工具描述，并通过按需加载的技能和文件提供细节。作者建议 CLAUDE.md 保持精简，突出代码库特有注意事项，以代码、测试和原型提供具体参考。

### 用途

为维护代理系统提示词、技能与项目说明提供可操作的精简思路，可用于排查指令冲突并设计按需加载的上下文结构。

### 证据与限制

结论来自官方内部使用经验和未详述的编程评估；未提供评估集、统计方法或各项修改的独立贡献，不能推断其他模型与任务同样适合删除约束。

[原文](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
