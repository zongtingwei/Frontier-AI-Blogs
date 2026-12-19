---
article_id: 7d4d71d056da02862d0b
source_content_hash: e03b67e1442f883d61981ec1e944455de380827d9999ced912f1f15eb572ddf6
generated_at: '2026-12-19T06:30:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e03b67e1442f883d6198
source_anchor: It will initially be available to ChatGPT Pro subscribers aged 18 and
  older in the US with eligible US-issued cards.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:27+00:00'
  source_content_hash: e03b67e1442f883d61981ec1e944455de380827d9999ced912f1f15eb572ddf6
  reading_scope: full_text
---

# ChatGPT Wallet 介绍：代理支付钱包与企业接入指南

官方博客介绍 ChatGPT Wallet：用户添加一次卡片后，每次购买前需查看商品、总额和所选卡片，并通过 Face ID 或指纹等安全检查批准；批准后支付网络提供替代真实卡号的支付令牌完成扣款，不向商家或代理泄露实际卡信息，同时保留卡片原有奖励和符合条件争议的保护。首批通过与 American Express、Chase、Mastercard 和 Visa 合作，面向美国年满 18 岁的 ChatGPT Pro 订阅者，经 dots 开放，使用符合条件的美国发行卡。博客同时发布 Commerce Partner Playbook，指导企业认领商家信息、配置 CDN/防火墙通过 Web Bot Auth 识别代理请求、与支付和风控服务商合作减少误拒，以及构建插件或添加 WebMCP 工具。

**阅读价值：**了解代理支付的具体流程（添加卡片、逐笔审批、支付令牌机制）和可用范围；企业可按 Playbook 的四个方向检查自己的网站和支付风控系统，避免代理购物被误拦截或误拒。

**证据与限制：**该钱包当时仅在美国向 ChatGPT Pro 订阅者小范围推出，博客介绍其处于早期阶段，部分网站和风控系统仍可能拦截或误拒代理购买；完全委托代理购买的参数化授权（消费限额、类别、时间段等）属于官方对未来的规划，尚未实现。

[原文](https://openai.com/index/introducing-chatgpt-wallet)
