---
article_id: b117978acb8a29a32c12
source_content_hash: 5ee2ee03244aeede21a449558e072e5648d37617d2b38658559b1eea98b7a7f3
generated_at: '2026-12-03T01:53:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5ee2ee03244aeede21a4
source_anchor: Lockdown Mode deterministically disables certain tools and capabilities
  in ChatGPT that an adversary could attempt to exploit
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:25+00:00'
  source_content_hash: 5ee2ee03244aeede21a449558e072e5648d37617d2b38658559b1eea98b7a7f3
  reading_scope: full_text
---

# ChatGPT 新增 Lockdown Mode 与 Elevated Risk 风险标签

博客介绍 ChatGPT 推出两项针对提示注入攻击的防护：可 选的 Lockdown Mode 通过确定性地关闭或限制联网浏览、图片支持、Deep Research、Agent Mode、文件下载等外部连接功能，降低数据被外泄的风险，浏览仅限缓存内容；以及面向 ChatGPT、ChatGPT Atlas 和 Codex 的统一"Elevated Risk"标签，用于提示哪些功能可能带来额外风险。当时该模式先面向 Enterprise、Edu、Healthcare、Teachers 等企业级方案提供，2026年6月4日更新宣布扩展至个人账户和自助式 Business 账户。

**阅读价值：**帮助评估在高安全需求场景下是否启用 Lockdown Mode，理解哪些功能在开启后被限制或禁用，以及管理员如何通过角色设置在工作区启用；"Elevated Risk"标签可提示开发者在使用 Codex 网络访问等功能时的风险配置。

**证据与限制：**为 OpenAI 官方产品介绍，防护效果为厂商自述，未提供量化评测或攻击测试数据；功能可用范围和设置路径随时间可能变化，具体以官方文档为准。

[原文](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
