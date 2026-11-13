---
article_id: ae10eb4597fe2dea3b83
source_content_hash: 7fdc985d96457fac3505b2cd1a180adfb154b7e3a04feb5e754496458c43fd81
generated_at: '2026-11-13T07:07:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 91aca95b5656c4
source_anchor: the agent executes the tool call and appends its output to the original
  prompt.
validation: schema, Chinese text, exact source anchor, source version
---

# 拆解 Codex 的智能体循环

文章介绍 Codex 如何通过智能体循环协调用户、模型与工具：组织指令和环境信息，经 Responses API 请求推理，再将工具结果追加到上下文，直到模型返回结束本轮的消息。文中进一步解释角色优先级、流式事件、无状态请求与零数据保留之间的关系，以及如何通过保持提示词前缀一致提高缓存命中率、通过压缩对话管理上下文窗口。

**阅读价值：**为构建软件智能体提供上下文组织、工具调用和性能优化的实现参考，尤其有助于排查配置变化或工具顺序导致的缓存失效。

**证据与限制：**内容描述当时的 Codex 实现，未提供独立性能基准；文中明确 Codex 沙箱仅约束其自带 shell 工具，MCP 工具须自行落实防护。

[原文](https://openai.com/index/unrolling-the-codex-agent-loop)
