# Claude API 缓存诊断结束测试

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-23

博客介绍，Claude API 的 Cache diagnostics 当时已结束 beta。它比较连续请求并定位提示词前缀开始分叉的位置，帮助解释缓存未命中的原因，而不必猜测长提示词中发生了什么变化。

### 用途

在 Messages 请求中加入 `diagnostics` 对象即可启用，可用于排查长提示词的缓存命中问题。

### 证据与限制

必须每轮都发送该对象，首轮将 `previous_message_id` 设为 `null`，因为只有包含该对象的请求才保存指纹。响应始终包含该字段；请求未包含对象时字段为 `null`。

[原文](https://claude.com/changelog/cache-diagnostics-out-of-beta)
