---
article_id: ec6ccf1d39ed0e726947
source_content_hash: 83c49581d85cf6c9e1f61a01195e25f357b31f19bf5225335c21890c7d93378a
generated_at: '2026-11-16T12:44:56+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 83c49581d85cf6c9e1f6
source_anchor: All customers running previous versions of GAMME must upgrade to GAMME
  4.1 before April 20, 2015
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:55+00:00'
  source_content_hash: 83c49581d85cf6c9e1f61a01195e25f357b31f19bf5225335c21890c7d93378a
  reading_scope: full_text
---

# Google Apps Migration for Microsoft Exchange 更新至 v4.1

博客介绍 GAMME v4.1 当时的更新内容：邮件迁移改用最新的 Email Migration API version 2；用户验证和群组创建改用最新的 Admin SDK API version 1；管理员可将因文件大小限制或文件类型被阻止而无法迁移的邮件内容写入用户专属的 mbox 文件。博客要求所有旧版本用户在 2015 年 4 月 20 日前升级到 4.1，此后旧版本将停止运行。

**阅读价值：**使用 GAMME 迁移 Exchange 邮件的管理员可了解 v4.1 的 API 变更和未迁移内容的 mbox 导出选项，以及当时的强制升级期限。

**证据与限制：**信息基于 2015 年官方博客，升级截止日期为当时要求，不适用于当前版本情况。

[原文](https://workspaceupdates.googleblog.com/2015/02/updated-version-of-google-apps.html)
