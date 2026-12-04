# Messages API 请求大小上限提高至 128 MB

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-28

博客介绍，在原生 Claude API 上，Messages API 和 Token Counting API 的请求上限当时由 32 MB 提至 128 MB。较长的智能体对话以及包含大量图片或文档的请求，因此较少需要先裁剪内容；超过上限会返回 413 request_too_large 错误。

### 用途

开发者在处理长对话、多图或多文档请求时，可按 128 MB 上限设计请求，并针对 413 错误实现超限处理。

### 证据与限制

该上限仅适用于原生 Claude API。其他平台保留原有限制，其中 Amazon Bedrock 为 20 MB，Microsoft Foundry 为 32 MB。

[原文](https://claude.com/changelog/messages-128mb)
