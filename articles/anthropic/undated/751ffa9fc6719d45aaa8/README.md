# Shopify 在 Google Cloud 上用 Claude 驱动 Sidekick 的案例分析

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Shopify 如何在 Google Cloud 上使用 Anthropic 的 Claude 构建商家助手 Sidekick。Sidekick 将自然语言转换为 ShopifyQL 分析查询，引导新商家从开店到首单，并通过多步推理和多次工具调用提供个性化商业建议，当时已使用 Claude Sonnet 4.5。公司内部还广泛使用 Claude Code 快速搭建内部工具，非前端工程师也能自行构建界面和工作流。

### 用途

了解对话式 AI 助手在生产环境中的架构实践：模型能力与云基础设施如何配合实现亚秒级响应和全天候可用性，以及企业如何在内部推广 Claude Code 提升工具开发效率。

### 证据与限制

内容为 Anthropic 官方客户案例，效果描述（如新商家数天内达成首单、效率提升）来自 Shopify 高管自述，无独立评测数据；博客介绍的是当时的部署情况，不代表现状。

[原文](https://claude.com/customers/shopify)
