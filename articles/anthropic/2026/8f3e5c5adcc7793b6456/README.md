# Claude Opus 5.5 快速模式结束研究预览

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-15

博客介绍，当时 Claude Opus 5.5 的 fast mode 已无需申请访问，也不再需要 fast-mode-2026-02-01 beta 请求头；继续发送该请求头也不会造成破坏。Start、Build 和 Scale 用量层级均获得默认快速模式速率限制，Azure 托管部署也可在 Microsoft Foundry 中使用。Claude Opus 5 和 Opus 4.8 仍处于研究预览，请求仍需保留 beta 请求头。

### 用途

便于 Opus 5.5 用户移除预览访问和请求头要求，并区分仍需旧请求头的模型，调整部署配置。

### 证据与限制

原文未给出各层级速率限制数值或延迟改善数据；结束预览仅适用于 Opus 5.5，不能套用于 Opus 5 和 Opus 4.8。

[原文](https://claude.com/changelog/fast-mode-opus-5-5-leaves-research-preview)
