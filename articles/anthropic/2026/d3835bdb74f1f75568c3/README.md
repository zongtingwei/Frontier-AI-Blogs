# Claude API 支持按需压缩会话摘要

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-14

博客介绍，当时应用可通过顶层 `compaction` 参数主动触发会话摘要，不必等到触及上限；API 返回已签名的 compaction 块，后续请求可将其置于首位，替代被摘要的消息。请求可在后台运行，也能在摘要后逐字保留近期对话；该功能当时在 Claude API 的部分模型上处于 beta，需使用 `compact-2026-09-04` 请求头。

### 用途

适合由应用按业务节奏控制长会话上下文，并在压缩旧消息的同时保留近期对话原文。

### 证据与限制

仅适用于当时 beta 支持的部分模型，并要求专用请求头；博客未提供摘要质量、成本或延迟数据。

[原文](https://claude.com/changelog/compaction-on-demand)
