# Enterprise 组织可删除 Claude Tag 会话

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-04

博客介绍，Enterprise 组织当时可删除 Claude Tag 会话及其 transcript，并在 Organization settings > Data and privacy 设置 Retention period for Claude Tag sessions，以删除闲置超过该期限的会话。对于 Slack 中启动的单个会话，可携带其 ID 向 beta Compliance API 端点发送 DELETE 请求；删除会停止其中仍在运行的工作，未保存输出将丢失，且会话无法恢复。

### 用途

企业管理员可用保留期限控制闲置会话及其记录的留存，也可通过指定 API 删除单个 Slack 会话，执行前需保存所需输出。

### 证据与限制

删除能力仅明确面向 Enterprise 组织，单会话删除仅说明 Slack 来源且依赖 beta Compliance API；操作不可恢复，并会中断运行中工作和丢失未保存输出。

[原文](https://claude.com/changelog/delete-claude-tag-sessions)
