---
article_id: 43fcc090923184ece85f
source_content_hash: f5258f013f23f7034149c1bc01e3f9ff05c3b0b2c5bdd197e3aa1b493b0f139b
generated_at: '2026-11-16T11:31:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f5258f013f23f7034149
source_anchor: the model became way more cautious than we intended and refused to
  answer certain prompts entirely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:59+00:00'
  source_content_hash: f5258f013f23f7034149c1bc01e3f9ff05c3b0b2c5bdd197e3aa1b493b0f139b
  reading_scope: full_text
---

# Google 解释 Gemini 人物图像错误及暂停整改原因

博客承认 Gemini 基于 Imagen 2 的人物图像生成功能产生了不准确甚至冒犯性的结果，因此当时暂停人物图像生成。官方将问题归因于两方面：追求人物多样性的调优未区分应遵循特定人物或历史语境的请求，模型又过度谨慎，将部分无害提示误判为敏感而拒答；恢复前计划改进并开展广泛测试。

**阅读价值：**可作为分析生成式产品中多样性调优、语境准确性与过度拒答相互影响的案例，也可参考其故障说明与暂停整改方式。

**证据与限制：**这是官方原因说明，未提供独立技术审计、错误率或整改后验证结果。文章明确指出 Gemini 在时事、动态新闻和争议话题上可能不可靠，核查功能不能保证杜绝错误或冒犯性输出。

[原文](https://blog.google/products-and-platforms/products/gemini/gemini-image-generation-issue)
