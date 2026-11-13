---
article_id: 19a2c41ea49bcbe95d11
source_content_hash: d5dd6eedf3f578bb0c8b97ed1f9ee77aac936e3e90625dd8590cb55fdcb39da2
generated_at: '2026-11-13T06:39:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 403cfbf3ca0ae7
source_anchor: Reading from the cache costs 0.1x the input price, because the server
  loads the state
validation: schema, Chinese text, exact source anchor, source version
---

# 提高 Claude Code 会话的 Token 使用效率

文章从模型选择、输入与输出计费、提示缓存三个方面解释 Claude Code 会话成本，强调文件和命令结果会随历史上下文反复发送。它建议在开始时选定模型与推理强度，用文件引用减少查找调用，并通过安静输出、清理无关启动内容和任务间清空会话控制上下文规模。对于长任务和高噪声工作，文章分别讨论适时压缩与子智能体隔离，同时提醒缓存失效和重复读取会带来额外成本。

**阅读价值：**帮助开发者按上下文大小、保留轮数和并行上下文数量排查开销，并区分清空、压缩、回退及子智能体各自适用的情况。

**证据与限制：**缓存期限、价格比例、命令和版本要求均属于文章当时的产品说明；文中没有统一任务下的节省幅度评测，子智能体也可能因重复读取而增加成本。

[原文](https://claude.com/resources/articles/maximizing-the-value-of-your-claude-code-sessions)
