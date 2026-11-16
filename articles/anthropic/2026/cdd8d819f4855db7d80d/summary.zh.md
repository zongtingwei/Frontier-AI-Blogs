---
article_id: cdd8d819f4855db7d80d
source_content_hash: 77194a83019be22ff22c8603a4a8e87dde8b0a17f8588b1229bdeaa102fad621
generated_at: '2026-11-16T06:31:44+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 77194a83019be22ff22c
source_anchor: We then developed updated training data for the classifier based on
  that constitution
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:31:44+00:00'
  source_content_hash: 77194a83019be22ff22c8603a4a8e87dde8b0a17f8588b1229bdeaa102fad621
  reading_scope: full_text
---

# Fable 5 更新生物安全分类器，减少请求降级

博客介绍，Anthropic 重写了 Fable 5 生物安全分类器的规则，细化无害用途边界，结合内外部专家反馈更新训练数据并重新训练。官方报告，此次更新在其跨产品测试中使生物相关请求触发的模型降级减少约85%，预计减少日常健康、教育及部分临床任务中的降级。当时，病毒学、毒理学和分子设计等被认定具有双重用途的请求仍会转交 Opus 5，专业生物研究与药物开发仍受限制。

**阅读价值：**帮助使用者了解哪些场景的降级预计减少，以及仍受限制的请求范围；也可为安全分类器如何通过规则细化和重新训练减少误报提供设计参考。

**证据与限制：**约85%的降级减少来自官方测试，所提供正文未列出详细测试方法，不能据此推断医疗准确性或临床效果提升。分类器仍会误报，相关场景并不保证免于降级；可信研究访问路径仍属后续建设方向。

[原文](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
