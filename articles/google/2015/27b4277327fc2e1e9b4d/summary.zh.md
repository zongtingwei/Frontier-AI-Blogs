---
article_id: 27b4277327fc2e1e9b4d
source_content_hash: 111303e7254e9c4293725ec81c5b1b200fdebc2a7b83ff6dc95f7aa84c3ebd25
generated_at: '2026-11-16T12:44:34+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 111303e7254e9c429372
source_anchor: an upstream system can now tag messages as spam in the header, which
  Gmail will honor
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:33+00:00'
  source_content_hash: 111303e7254e9c4293725ec81c5b1b200fdebc2a7b83ff6dc95f7aa84c3ebd25
  reading_scope: full_text
---

# Google Apps 入站邮件网关功能增强

博客介绍 Google Apps 入站邮件网关的两项新能力：一是支持多个上游服务器系统，以适应更复杂的网络架构；二是上游系统可在邮件头中标记垃圾邮件，Gmail 会遵循该标记，从而可将垃圾邮件过滤完全委托给第三方方案。

**阅读价值：**管理员可据此设计多级邮件处理架构，或将垃圾邮件过滤外包给第三方，并了解原有网关配置在更新后会被保留。

**证据与限制：**仅为2015年功能发布说明，具体配置方法需参考当时的 Help Center 文档。

[原文](https://workspaceupdates.googleblog.com/2015/06/enhanced-inbound-mail-gateway.html)
