---
article_id: cb256239c5c702dd490d
source_content_hash: 30fdaa45d3db5042a5116eabca23a5ecd027c038c8df69a2b0ea82bac46c1497
generated_at: '2026-12-04T12:16:48+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 30fdaa45d3db5042a511
source_anchor: inherits the full conversation and its prompt cache, instead of starting
  from a blank context
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:48+00:00'
  source_content_hash: 30fdaa45d3db5042a5116eabca23a5ecd027c038c8df69a2b0ea82bac46c1497
  reading_scope: full_text
---

# Claude Code 分叉子代理继承对话上下文

博客介绍，Claude Code 默认启用分叉，以 `subagent_type: "fork"` 启动的子代理会继承完整对话及提示词缓存，而非从空白上下文开始。在交互会话中，非 teammate 的代理生成任务也默认后台运行，用户可继续工作。

**阅读价值：**分叉适合让子代理利用既有讨论和缓存，后台运行则可减少交互任务对主流程的阻塞。

**证据与限制：**完整上下文继承仅针对 fork 类型；默认后台运行的描述限定于交互会话中的非 teammate 代理。

[原文](https://claude.com/changelog/claude-code-subagent-forking)
