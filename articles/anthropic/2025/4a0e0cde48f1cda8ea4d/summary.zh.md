---
article_id: 4a0e0cde48f1cda8ea4d
source_content_hash: 3b599b4113ccddefb1e7e982ca6f8429dae656ea465c32da759ceb03393071b2
generated_at: '2026-11-13T07:21:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ae36eea47ebf98
source_anchor: The overlapping nature of these bugs made diagnosis particularly challenging.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 三起近期质量问题的故障复盘

Anthropic 复盘了导致 Claude 回答质量间歇下降的三类基础设施问题：上下文服务器路由错误、生成输出损坏，以及 TPU 上近似 top-k 操作的编译错误。问题因流量分配、批次大小和模型配置不同而交叠出现，常规评测未能及时捕捉用户反馈。文章说明了路由修复、配置回滚及改用更高精度精确 top-k 的处理，并提出在真实生产系统持续评测和改进反馈调试工具。

**阅读价值：**为模型服务工程提供跨硬件一致性、采样数值精度和生产流量验证的故障案例，帮助理解基础设施变更如何影响输出质量。

**证据与限制：**这是供应商内部复盘，未提供完整原始请求数据；编译问题对 Haiku 3.5 的影响已确认，对部分其他模型的影响仍属怀疑，其中 Sonnet 4 未能复现。

[原文](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)
