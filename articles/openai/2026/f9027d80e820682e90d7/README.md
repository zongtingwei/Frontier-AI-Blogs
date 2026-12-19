# GPT-6 提示词缓存改进：更高命中率与监控诊断工具

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-22

博客介绍 GPT-6 系列改进的提示词缓存系统：对 30 分钟窗口内重用的合格共享前缀给予缓存折扣，缓存输入 token 最高可省 90%，默认命中率更高。新工具包括 Prompt Caching Dashboard（查看命中率与缓存/未缓存 token 构成）、诊断工具（定位 cache_miss 原因如 tools_changed 并显示受影响 token 数）。优化手段包括显式缓存断点、通过 configuration_update 在不破坏缓存的情况下调整推理努力、用 allowed_tools 和追加式开发者消息保持上下文可重用，以及在应用启动时预热缓存以降低延迟。

### 用途

开发者可据此监控缓存命中、诊断未命中原因、设计稳定的工具定义与追加式指令更新，从而缩短长任务 agent 的响应时间并降低缓存输入成本。

### 证据与限制

缓存折扣与命中率基于 OpenAI 官方对 GPT-6 系列的说明，折扣上限为“最高 90%”，实际效果取决于应用请求的前缀重用情况；各项优化需按官方指南自行验证。

[原文](https://openai.com/index/better-prompt-caching-for-gpt-6)
