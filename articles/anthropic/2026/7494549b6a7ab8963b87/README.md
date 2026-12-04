# 会话中更新系统指令并保留提示缓存

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-28

博客介绍，长会话中可在用户轮次之后，于 messages 数组内发送 role 为 system 的消息，同时保留提示缓存命中。这样智能体能接收新指令，而无需付费重新处理整段对话。

### 用途

开发者可在长任务中途调整智能体指令，并减少重复处理既有对话的缓存成本。

### 证据与限制

消息位置须遵守放置规则；当时仅支持 Claude Opus 4.8，以及 Claude API、Amazon Bedrock 上的 Claude 和 Google Cloud。

[原文](https://claude.com/changelog/mid-conversation-system-messages)
