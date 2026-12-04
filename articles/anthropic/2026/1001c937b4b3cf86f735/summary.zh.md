---
article_id: 1001c937b4b3cf86f735
source_content_hash: c8ae628a24d7b5571c798ebc2ea51f94133cd0bc9f711b553ebb19e86889a307
generated_at: '2026-12-04T12:17:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c8ae628a24d7b5571c79
source_anchor: Claude models are now generally available in Microsoft Foundry, hosted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:17+00:00'
  source_content_hash: c8ae628a24d7b5571c798ebc2ea51f94133cd0bc9f711b553ebb19e86889a307
  reading_scope: full_text
---

# Claude 模型在 Microsoft Foundry 正式可用

博客介绍，当时 Claude 模型已在 Azure 托管的 Microsoft Foundry 正式可用，用户可沿用 Azure 的身份验证、计费和治理控制，并选择推理处理区域，包括满足数据驻留要求的美国数据区。Anthropic 运营推理并担任数据处理者；Messages API 首批提供 Claude Opus 4.8 和 Claude Haiku 4.5，支持提示缓存、扩展思考等核心能力。需要完整 API 功能或尚未上线 Azure 的模型时，可选择原 Foundry 预览版对应的 Anthropic 托管选项。

**阅读价值：**便于当时使用 Azure 的企业在既有认证、账单和治理体系中接入 Claude，并按数据驻留要求选择推理区域。

**证据与限制：**上线范围仅明确列出两款模型及部分核心能力；完整 API 功能或其他模型需改用 Anthropic 托管选项，博客未提供性能或成本比较。

[原文](https://claude.com/changelog/claude-in-microsoft-foundry-generally-available)
