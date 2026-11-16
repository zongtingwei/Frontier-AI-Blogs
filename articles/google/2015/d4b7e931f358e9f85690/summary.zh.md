---
article_id: d4b7e931f358e9f85690
source_content_hash: 1f08221372e06523e5d1105341c5771d3fef1d35ba7fad363c768865fab92559
generated_at: '2026-11-16T12:54:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1f08221372e06523e5d1
source_anchor: Gmail DLP will automatically check all outgoing emails from the Sales
  department
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:21+00:00'
  source_content_hash: 1f08221372e06523e5d1105341c5771d3fef1d35ba7fad363c768865fab92559
  reading_scope: full_text
---

# Gmail 数据丢失防护（DLP）

博客介绍 Google Apps Unlimited 客户可为 Gmail 设置数据丢失防护策略，使用预定义检测器或关键词、正则表达式检查外发邮件及常见附件。管理员可选择隔离邮件审核、提示用户修改，或阻止发送并通知发件人；示例包括检测信用卡号码和机密项目代号。

**阅读价值：**适合管理员对外发邮件实施规则化敏感信息检查，降低误发客户信用卡信息或内部项目资料的风险。

**证据与限制：**功能当时仅面向 Google Apps for Work Unlimited 客户，且需要管理员配置；博客描述的是规则触发和处置选项，没有提供误报、漏报或实际泄露减少数据。

[原文](https://workspaceupdates.googleblog.com/2015/12/keeping-data-secure-with-data-loss.html)
