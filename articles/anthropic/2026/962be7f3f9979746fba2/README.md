# Claude Opus 5.6 与 Sonnet 5.6 思考摘要不再流式输出

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

更新日志介绍 Claude Opus 5.6 和 Claude Sonnet 5.6 上的思考摘要不再流式传输，每个摘要在对应思考块完成后一次性返回，正文文本仍照常流式输出。如应用依赖流式思考显示进度，可改用流式 token 计数（beta）。更早的模型不受影响。

### 用途

帮助依赖流式思考摘要的应用开发者了解行为变化，并按提示改用流式 token 计数（beta）或调整进度展示逻辑。

### 证据与限制

仅为简短的官方变更说明，未说明变更原因，也未提供实现细节；token 计数功能标注为 beta。

[原文](https://claude.com/changelog/thinking-summaries-no-longer-stream)
