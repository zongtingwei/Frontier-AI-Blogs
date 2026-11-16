---
article_id: ba2189b5970a947fc8f1
source_content_hash: 4e6cd42ea09aab35937cd1603342c3ae3ee29db250277a6aaf72a1351b7ab831
generated_at: '2026-11-16T12:54:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4e6cd42ea09aab35937c
source_anchor: consolidate the following existing settings into one location, making
  them easier to manage
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:03+00:00'
  source_content_hash: 4e6cd42ea09aab35937cd1603342c3ae3ee29db250277a6aaf72a1351b7ab831
  reading_scope: full_text
---

# Google Apps 管理控制台简化邮件路由设置

博客介绍管理控制台在 Gmail > 高级设置 > 常规设置下新增 Routing 区块，将发送路由、接收路由、出站网关、默认路由和邮件路由等既有设置整合到一处。新的 Routing 设置短期内与旧设置共存，已有路由策略不受影响；新建路由策略建议使用新设置，因其支持 SMTP 中继邮件和发往邮件群组的邮件，这是旧设置不具备的。官方称未来将继续迁移整合更多设置。

**阅读价值：**管理员可据此了解邮件路由设置的入口变化，并选择使用新 Routing 设置以获得对 SMTP 中继和群组邮件的支持。

**证据与限制：**信息来自 2015 年官方发布博客，仅描述当时的设置整合第一步；后续迁移计划的细节未在博客中给出。

[原文](https://workspaceupdates.googleblog.com/2015/12/simplified-email-routing-settings-in.html)
