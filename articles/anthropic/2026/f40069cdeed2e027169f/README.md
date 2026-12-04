# Claude Managed Agents 支持限制网页域名

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

博客介绍，可通过 `web_search` 和 `web_fetch` 工具的 `allowed_domains` 或 `blocked_domains` 控制代理读取的网站。自托管沙盒会话还可挂载记忆存储，由 Python、TypeScript 和 Go worker 下载并同步变更；Console 会话查看器则提供时间轴缩略图、按模型请求分组的记录，以及成本、原始事件、工具统计和线程活动检查面板。

### 用途

用于限定代理的网页访问范围、维护沙盒记忆，并排查会话耗时、费用和工具调用。

### 证据与限制

域名控制仅涉及所述网页工具；记忆存储功能限定于自托管沙盒会话。

[原文](https://claude.com/changelog/managed-agents-web-domains)
