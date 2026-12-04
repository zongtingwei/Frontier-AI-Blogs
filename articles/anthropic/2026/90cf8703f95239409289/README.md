# 管理员可限制 Claude Code 最高 effort 级别

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-09

博客介绍，当时管理员可通过限制 Claude Code 的 effort 级别，使支出更可预测。可在设置顶层配置 `maxEffortLevel`，也可在 `modelSettings` 下按模型设置；限制适用于所有 provider，包括 Amazon Bedrock、Google Cloud 和 Microsoft Foundry，用户仍可选择更低级别。

### 用途

适合企业统一或分模型控制推理投入上限，同时保留用户降低 effort 级别的灵活性。

### 证据与限制

该设置只规定上限而非固定级别，博客未给出具体节省金额或不同级别对结果质量的影响。

[原文](https://claude.com/changelog/claude-code-max-effort-level)
