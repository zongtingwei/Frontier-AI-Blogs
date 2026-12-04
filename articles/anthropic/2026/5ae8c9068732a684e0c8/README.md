# 缓存诊断解释提示缓存未命中的原因

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-13

博客介绍，当时可在 Messages 请求中传入 diagnostics.previous_message_id，API 会返回 cache_miss_reason，指出相对上一轮是模型、系统提示、工具还是消息发生了变化，并报告未命中缓存的 token 数量。该功能处于公开测试阶段，需要发送 cache-diagnosis-2026-04-07 请求头。

### 用途

可用于定位长提示中的缓存失效来源，并结合未命中 token 数量排查缓存配置和请求变化，减少盲目检查。

### 证据与限制

当时仍为公开测试功能；博客只说明诊断信息，未给出缓存命中率提升或成本节省的实测结果。

[原文](https://claude.com/changelog/cache-diagnostics-beta)
