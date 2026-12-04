---
article_id: 99343fbce0834dd1ba8c
source_content_hash: 2c59f9aad4328c812d713b6a0be27fe28ccc5cbf7837b14dfed73ffd84e4c009
generated_at: '2026-12-04T12:17:19+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2c59f9aad4328c812d71
source_anchor: all requests to them on the Claude API return an error
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:19+00:00'
  source_content_hash: 2c59f9aad4328c812d713b6a0be27fe28ccc5cbf7837b14dfed73ffd84e4c009
  reading_scope: full_text
---

# Claude Sonnet 4 与 Opus 4 退役

博客称，Claude Sonnet 4（`claude-sonnet-4-20250514`）和 Claude Opus 4（`claude-opus-4-20250514`）当时已退役，Claude API 对它们的所有请求都会报错，仍调用这些模型的应用必须更换模型 ID。官方推荐 Claude Sonnet 4.6 和 Claude Opus 4.8，研究人员可通过 External Researcher Access Program 申请继续访问。

**阅读价值：**帮助开发者识别需要替换的模型 ID，并为研究人员保留申请继续访问的途径。

**证据与限制：**博客未说明具体错误形式、迁移兼容性或替代模型的效果差异，继续访问也需申请而非自动保留。

[原文](https://claude.com/changelog/sonnet-4-and-opus-4-retired)
