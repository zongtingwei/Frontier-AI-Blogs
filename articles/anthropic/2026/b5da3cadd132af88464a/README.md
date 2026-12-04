# API 可按拒绝类别自动选择回退模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-24

将 fallbacks 设为 default 后，API 会在请求被拒绝时，使用官方针对该拒绝类别推荐的回退模型重试，无需调用方自行选择模型或编写重试逻辑。若某类别没有推荐回退模型，则维持拒绝结果，不再重试。

### 用途

可简化按拒绝原因处理模型回退的服务端流程，减少客户端模型映射和重试代码。

### 证据与限制

服务端回退当时处于测试阶段，该模式需要 server-side-fallback-2026-07-01 请求头；博客未列出拒绝类别、推荐模型或重试成功条件。

[原文](https://claude.com/changelog/fallbacks-default-mode)
