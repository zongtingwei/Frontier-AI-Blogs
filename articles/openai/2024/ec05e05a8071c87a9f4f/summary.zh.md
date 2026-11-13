---
article_id: ec05e05a8071c87a9f4f
source_content_hash: c7b73215bcb1cfb7683e1954e1808e0d0b54c1dae412e0eb86db7e2e1858f6ea
generated_at: '2026-11-13T07:36:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fa6577cae62386
source_anchor: The API caches the longest prefix of a prompt that has been previously
  computed
validation: schema, Chinese text, exact source anchor, source version
---

# API 提示词缓存：复用输入以降低成本和延迟

文章介绍当时自动应用于受支持模型的 Prompt Caching，通过复用近期处理过的输入，使缓存输入获得50%的费用折扣并加快提示词处理。缓存匹配已计算过的最长公共前缀，从1,024个 token 起以128个 token 递增；响应通过 cached_tokens 报告命中量，缓存通常在闲置5至10分钟后清除，最迟在最后使用后一小时移除，且不跨组织共享。

**阅读价值：**帮助开发者理解代码上下文和多轮对话中公共前缀的复用价值，并用缓存命中量分析历史调用成本。

**证据与限制：**折扣针对命中的输入 token，不覆盖所有请求费用；命中受前缀匹配与缓存保留时间限制，模型范围、价格和策略均为文章当时信息。

[原文](https://openai.com/index/api-prompt-caching)
