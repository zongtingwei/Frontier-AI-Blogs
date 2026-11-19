---
article_id: 7d4d71d056da02862d0b
source_content_hash: 567265cab4ace01f8bc47743e67b042fff56ff3f3e5933b3ace44a9ed161240e
generated_at: '2026-11-19T03:45:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 567265cab4ace01f8bc4
source_anchor: It’s the first wallet that lets agents pay without access to users’
  actual card details
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:25+00:00'
  source_content_hash: 567265cab4ace01f8bc47743e67b042fff56ff3f3e5933b3ace44a9ed161240e
  reading_scope: full_text
---

# ChatGPT Wallet 介绍：代理支付钱包

博客介绍 ChatGPT Wallet，一个让 AI 代理在不接触用户真实卡号的情况下完成支付的钱包。用户添加一次卡片后，每次购买需通过 Face ID 或指纹等安全检查批准，支付网络随后提供替代卡号的支付令牌。产品与美国运通、Chase、Mastercard、Visa 合作，初期仅向美国 18 岁以上的 ChatGPT Pro 订阅用户通过 dots 开放，并同步发布 Commerce Partner Playbook 指导商家适配代理访问与支付。

**阅读价值：**了解代理支付的技术实现方式（支付令牌、逐笔审批、保留卡奖励与争议保护），以及商家侧的具体适配建议：认领企业信息、配置 CDN/防火墙识别 Web Bot Auth 签名请求、与风控服务商合作减少误拒、通过插件或 WebMCP 工具扩展代理能力。

**证据与限制：**博客为官方发布文章，产品当时仅面向美国 ChatGPT Pro 订阅用户且限符合条件的美国发卡；博客自述部分网站可能误拦截代理购买，代理商业仍处早期。后续可用性与功能以官方最新信息为准。

[原文](https://openai.com/index/introducing-chatgpt-wallet)
