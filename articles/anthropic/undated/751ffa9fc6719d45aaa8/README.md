# Shopify 如何利用 Google Cloud 上的 Claude 增强 Sidekick

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Shopify 利用 Google Cloud 上的 Claude 增强商家助手 Sidekick，将自然语言转成 ShopifyQL 查询，并结合商品、分析数据和业务背景，通过多步工具调用提供支持。当时 Sidekick 使用 Claude Sonnet 4.5，案例强调推理质量、响应延迟与服务可用性的配合，并称新商家首次销售可由数周缩短至数天。文章还介绍 Shopify 员工使用 Claude Code 创建内部工具，包括让非前端开发人员构建界面和工作流。

### 用途

提供商业助手的实现参考：把自然语言查询、业务上下文和串并行工具调用结合起来，同时关注多次调用累积的延迟；也展示了内部工具开发向非专业开发者扩展的用法。

### 证据与限制

首次销售时间、亚秒级响应和开发提速均为案例陈述，未披露样本、对照条件或测量方法，不能据此推断普遍收益或因果关系。全天候可用与覆盖规模的描述也不等于独立验证的服务保证。

[原文](https://claude.com/customers/shopify)
