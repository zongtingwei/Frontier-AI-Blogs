---
article_id: a94ee2c19184a70f4fb2
source_content_hash: 2513909a91753c634c04afdb9a6cedb8db76847e660dd963ae8004bc3d597332
generated_at: '2026-11-16T12:51:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2513909a91753c634c04
source_anchor: you can define rules to handle confidential mode messages sent from
  consumer users
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:51:38+00:00'
  source_content_hash: 2513909a91753c634c04afdb9a6cedb8db76847e660dd963ae8004bc3d597332
  reading_scope: full_text
---

# 为 Gmail 保密模式邮件定义规则

博客说明，Gmail 保密模式当时仅向消费者 Gmail 用户推出，G Suite 用户将在稍后获得支持。G Suite 管理员可以针对消费者用户发往本域 G Suite 用户的保密模式邮件设置内容合规规则，例如阻止传入邮件；在规则配置中，Gmail confidential mode 会作为 Metadata match 属性出现。

**阅读价值：**适合管理员将外部保密模式邮件纳入域级合规策略，并按组织要求进行拦截或处理。

**证据与限制：**文章未说明 G Suite 端正式支持保密模式的时间，也未列出所有可执行规则或实际拦截效果；内容属于当时的预告和配置说明。

[原文](https://workspaceupdates.googleblog.com/2018/05/rules-gmail-confidential-mode.html)
