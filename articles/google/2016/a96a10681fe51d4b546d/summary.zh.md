---
article_id: a96a10681fe51d4b546d
source_content_hash: ad8a64d490aae359201079ddf726d2dab118dc5aa0e5440012b9a459590d01c5
generated_at: '2026-11-16T12:44:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ad8a64d490aae3592010
source_anchor: you’ll only be able to set expiration dates for users with comment
  or view access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:37+00:00'
  source_content_hash: ad8a64d490aae359201079ddf726d2dab118dc5aa0e5440012b9a459590d01c5
  reading_scope: full_text
---

# Google Drive、Docs、Sheets、Slides 支持为用户访问权限设置到期日

博客介绍 Google 为 Google Drive、Docs、Sheets、Slides 推出针对特定用户设置访问“到期日”的功能，适用于与第三方承包商、客户等临时协作的场景。例如可给承包商仅查看权限并在三个月后自动失效，到期后其访问将被拒绝。该功能与此前推出的 Information Rights Management（IRM）特性配合提升文档安全，但仅可对拥有评论或查看权限的用户设置到期日，文件所有者和拥有编辑权限者不适用；功能将在两至三个月内逐步推出，预计 2016 年第二季度中后期才在各域可见。

**阅读价值：**帮助管理员和用户了解当时临时共享权限的到期控制机制及其适用范围，便于为外部协作者设计安全的文件共享方案。

**证据与限制：**内容为 2016 年发布公告；仅限评论或查看权限用户，文件所有者和编辑权限者不适用；推出需两至三个月，属当时计划。

[原文](https://workspaceupdates.googleblog.com/2016/03/set-expiration-dates-for-access-to.html)
