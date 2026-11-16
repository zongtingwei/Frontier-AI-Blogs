---
article_id: fc2fc699edcb83efad10
source_content_hash: 0f3ee3fc244fbcf0729d74da709e9f80071429ca3d8b7609343d21410bc9eb65
generated_at: '2026-11-16T12:54:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0f3ee3fc244fbcf0729d
source_anchor: Starting on September 13, 2016, users with free public Google Accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:29+00:00'
  source_content_hash: 0f3ee3fc244fbcf0729d74da709e9f80071429ca3d8b7609343d21410bc9eb65
  reading_scope: full_text
---

# Apps Script Mail Service 的 Gmail 要求变更

博客说明 Apps Script 中 MailApp.sendEmail 与 GmailApp.sendEmail 的差异，并宣布一项历史要求变更：自2016年9月13日起，免费公共 Google 账号、Google Apps for Education 和 Google Apps Free edition 用户必须拥有 Gmail 访问权限，才能通过 Apps Script Mail Service 发送邮件。代码无需修改，但用户需要开通 Gmail；Education 和 Free edition 域管理员可在管理控制台启用 Gmail。

**阅读价值：**适合维护旧版 Apps Script 邮件自动化，提前确认账户或域是否具备 Gmail 访问权限，避免发送功能因账户配置受影响。

**证据与限制：**这是当时的政策和配置说明，不代表当前产品要求；博客未说明其他 Google Apps 版本或更复杂账户场景的处理方式。

[原文](https://workspaceupdates.googleblog.com/2016/03/change-to-mail-service-in-apps-script.html)
