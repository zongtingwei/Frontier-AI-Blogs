---
article_id: c66171ea99d49f307956
source_content_hash: 297db23e415652ba9e71784b1feea7ced1246d1a683a6efcde2c4a7fa83c8a48
generated_at: '2026-12-11T03:01:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 297db23e415652ba9e71
source_anchor: Claude Duet doesn't have access to your full card
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:27+00:00'
  source_content_hash: 297db23e415652ba9e71784b1feea7ced1246d1a683a6efcde2c4a7fa83c8a48
  reading_scope: full_text
---

# Claude Duet 支持通过 Link 支付经批准的购买

博客介绍，Claude Duet 当时可通过 Stripe 数字钱包 Link 支付用户批准的购买，入口为 Plugins、Payments、Link。用户提出购买需求后，Duet 会查找商品并请求批准；用户在 Link 移动应用或 app.link.com 批准金额后，Duet 使用仅限该金额的一次性卡付款。Duet 无法访问完整银行卡号或银行账户号码。

**阅读价值：**适用于用户逐笔确认金额的商品购买流程，并用一次性限额卡约束支付金额。

**证据与限制：**当时仅在美国以研究预览向 Pro、Max 和 Ultra 套餐提供，并要求使用美国支付方式；购买仍需用户明确批准。

[原文](https://claude.com/changelog/claude-duet-pays-with-link)
