---
article_id: cba45323be0d5ea13804
source_content_hash: 69e47a751d1c0adfb1521a462cfbe56fab1c872b97fa53d245da5a56493e27f8
generated_at: '2026-11-13T06:45:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 99a951c69ef723
source_anchor: Overall, we found that we were overconstraining Claude Code, both through
  our system prompt
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 5 代模型的上下文工程新规则

文章介绍团队为 Claude Opus 5、Claude Fable 5 等模型删去超过80%的 Claude Code 系统提示词，在其编程评估中未观察到可测损失。经验重点是减少重复、冲突和过度约束，将工具使用说明放入工具描述，并通过按需加载的技能和文件提供细节。作者建议 CLAUDE.md 保持精简，突出代码库特有注意事项，以代码、测试和原型提供具体参考。

**阅读价值：**为维护代理系统提示词、技能与项目说明提供可操作的精简思路，可用于排查指令冲突并设计按需加载的上下文结构。

**证据与限制：**结论来自官方内部使用经验和未详述的编程评估；未提供评估集、统计方法或各项修改的独立贡献，不能推断其他模型与任务同样适合删除约束。

[原文](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
