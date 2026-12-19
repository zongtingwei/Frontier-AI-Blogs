---
article_id: f9027d80e820682e90d7
source_content_hash: 2f7952f1648fdf4f8683df0c9d590fbc0c6db2e7fad38ece4373c908ba53c091
generated_at: '2026-12-19T06:31:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2f7952f1648fdf4f8683
source_anchor: reducing response times and giving developers discounts of up to 90%
  on cached input tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:02+00:00'
  source_content_hash: 2f7952f1648fdf4f8683df0c9d590fbc0c6db2e7fad38ece4373c908ba53c091
  reading_scope: full_text
---

# GPT-6 提示词缓存改进：更高命中率与监控诊断工具

博客介绍 GPT-6 系列改进的提示词缓存系统：对 30 分钟窗口内重用的合格共享前缀给予缓存折扣，缓存输入 token 最高可省 90%，默认命中率更高。新工具包括 Prompt Caching Dashboard（查看命中率与缓存/未缓存 token 构成）、诊断工具（定位 cache_miss 原因如 tools_changed 并显示受影响 token 数）。优化手段包括显式缓存断点、通过 configuration_update 在不破坏缓存的情况下调整推理努力、用 allowed_tools 和追加式开发者消息保持上下文可重用，以及在应用启动时预热缓存以降低延迟。

**阅读价值：**开发者可据此监控缓存命中、诊断未命中原因、设计稳定的工具定义与追加式指令更新，从而缩短长任务 agent 的响应时间并降低缓存输入成本。

**证据与限制：**缓存折扣与命中率基于 OpenAI 官方对 GPT-6 系列的说明，折扣上限为“最高 90%”，实际效果取决于应用请求的前缀重用情况；各项优化需按官方指南自行验证。

[原文](https://openai.com/index/better-prompt-caching-for-gpt-6)
