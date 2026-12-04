# 查看输出 token 中有多少用于思考

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-27

博客介绍，Messages API 响应包含 usage.output_tokens_details.thinking_tokens，用于说明计费输出 token 中有多少属于思考 token。开发者可据此查看真实流量中的思考成本并调整预算；使用流式传输时，该明细仅在最后的 message_delta 事件中到达。

### 用途

便于按真实 API 流量核算思考 token 的计费占比，并据此进行预算调整。

### 证据与限制

博客仅说明用量字段及流式返回时机，未提供预算优化方法或节省成本的效果数据。

[原文](https://claude.com/changelog/thinking-tokens-in-usage)
