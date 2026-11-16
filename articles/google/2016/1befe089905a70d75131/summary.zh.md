---
article_id: 1befe089905a70d75131
source_content_hash: 06a14b50540c7931d9e38ead24892ed4f4b70380bad68507f48eb28799c93010
generated_at: '2026-11-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 06a14b50540c7931d9e3
source_anchor: will now show user custom fields from the domain directory
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:00+00:00'
  source_content_hash: 06a14b50540c7931d9e38ead24892ed4f4b70380bad68507f48eb28799c93010
  reading_scope: full_text
---

# Google Contact Manager 将显示目录中的用户自定义字段

博客介绍 Google Apps 域目录中的用户自定义字段将在 contacts.google.com 的 Contact Manager 中向用户显示，且遵循管理员设置的权限：仅管理员和指定用户可见的字段保持受限，对全域可见的字段则向域内用户展示。管理员可通过 Directory API（支持 Python、Go、Java、Apps Script、PHP 等）创建字段，并用 readAccessType 属性控制可见范围。当时限制包括：Google Apps Sync for Microsoft Outlook 用户无法在全局地址列表中看到自定义字段；新版 Google Contacts 预览尚不支持自定义字段。

**阅读价值：**帮助管理员规划如何在目录中定义并授权自定义字段（如项目、团队、语言），让域内用户在通讯录中直接查到相关信息。

**证据与限制：**信息来自 2016 年官方发布博客，仅描述当时的功能发布；文中所列限制（GAL 不可见、新 Contacts 预览不支持）是当时状态，不代表后续已解决。

[原文](https://workspaceupdates.googleblog.com/2016/03/user-custom-fields-from-directory.html)
