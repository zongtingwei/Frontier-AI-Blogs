---
article_id: c99a6c258adae5f61184
source_content_hash: 14e3cf668f08dd61f6ada2c03167d9af360aaebfae1543d5c6a2a0da34052bec
generated_at: '2026-12-04T12:16:04+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 14e3cf668f08dd61f6ad
source_anchor: Linked requests run in the product's organization, so its rate limits
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  source_content_hash: 14e3cf668f08dd61f6ada2c03167d9af360aaebfae1543d5c6a2a0da34052bec
  reading_scope: full_text
---

# Claude API 推出 Linked Billing 测试版

博客介绍，基于 Claude API 的产品当时可将客户用量计费到客户的 Claude Platform 组织，无需粘贴 API key；测试范围限 /v1/messages 和 /v1/chat/completions，且客户与产品组织都直接向 Anthropic 付费。客户组织的 Admin 或 Billing 角色在 Anthropic 托管页面批准关联，产品按请求选择付款方，但只能让客户为其指示的请求付费。

**阅读价值：**适合 API 产品评估客户直付的集成和结算流程；接入时需在 Claude Console 创建 OAuth 应用，并在客户付费请求中加入 billing_policy。

**证据与限制：**Message Batches 和可计费代码执行不能向客户计费；关联请求在产品组织运行，采用其速率限制、数据保留和加密密钥，客户的 IP allowlist、零数据保留等安排不适用，需要 HIPAA、FERPA 或客户管理密钥保障者不应关联。Anthropic 可与产品共享客户姓名、邮箱、组织名等信息；客户付费请求无法计费时会拒绝而非转由产品付款。部分促销额度不可用，月度限额不精确且按标价衡量，客户可随时解除关联；测试版还有其他不支持项。

[原文](https://claude.com/changelog/linked-billing-beta)
