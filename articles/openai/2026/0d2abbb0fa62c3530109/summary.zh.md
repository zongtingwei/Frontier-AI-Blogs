---
article_id: 0d2abbb0fa62c3530109
source_content_hash: 1a57a69f11aec6e0872a2d45b66567f20a4a7d8e72a8fa283c31f02f2d05caf0
generated_at: '2026-12-09T00:48:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1a57a69f11aec6e0872a
source_anchor: URL-based data exfiltration, and how we’ve built safeguards to reduce
  the risk
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:51+00:00'
  source_content_hash: 1a57a69f11aec6e0872a2d45b66567f20a4a7d8e72a8fa283c31f02f2d05caf0
  reading_scope: full_text
---

# OpenAI 介绍防范 AI 代理点击链接导致的 URL 数据外泄

博客介绍 ChatGPT 代理在自动获取网页时面临的 URL 数据外泄风险：攻击者可通过提示注入诱导模型请求包含用户私密信息的 URL，并在攻击者服务器日志中读取。OpenAI 的防护方案是用一个独立爬虫索引记录公开 URL，代理只自动加载索引中已见的地址，未验证的链接则提示用户确认后再打开。博客说明仅靠域名白名单不够，因为重定向可绕过检查且过严规则会造成误报。

**阅读价值：**了解 URL 外泄攻击的原理（如通过加载图片或预览链接在后台泄露数据），以及基于独立公开索引的 URL 验证设计思路；研究者可参考博客链接的对应论文获取技术细节，并被邀请负责任披露相关漏洞。

**证据与限制：**该防护仅防止通过 URL 本身泄露用户数据，不保证网页内容可信、不含误导指令或免受社会工程攻击；博客为厂商自述，属于纵深防御中的一层，防护措施会随攻击手法演进持续调整。

[原文](https://openai.com/index/ai-agent-link-safety)
