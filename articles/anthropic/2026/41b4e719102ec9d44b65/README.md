# Claude Sonnet 4.5 已在 Claude API 退役

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-30

博客称，Claude Sonnet 4.5 已在 Claude API 退役，调用 `claude-sonnet-4-5-20250929` 或 `claude-sonnet-4-5` 会返回错误，仍使用这些 ID 的应用将停止工作，直至修改模型。官方当时建议迁移到 Claude Sonnet 5.5，将请求模型改为 `claude-sonnet-5-5`，并按迁移指南完成其他改动。

### 用途

帮助 API 用户识别失效模型 ID，并明确替代模型及迁移步骤，避免应用持续报错。

### 证据与限制

Amazon Bedrock 和 Google Cloud 上由 Google 管理的 Claude Models 自行制定时间表，相关日期可能不同。

[原文](https://claude.com/changelog/claude-sonnet-4-5-retired)
