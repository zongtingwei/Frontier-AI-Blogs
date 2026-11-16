---
article_id: 76ce706105f12b4e5b17
source_content_hash: 4a90805b704b1459d6d6ceb7cbf184932abee4ef0fd17a656afafde42a38fca1
generated_at: '2026-11-16T12:46:30+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4a90805b704b1459d6d6
source_anchor: Release 1.6.20 of Google Apps Directory Sync includes new fields for
  user profiles and shared contacts, plus separate display names for groups
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:29+00:00'
  source_content_hash: 4a90805b704b1459d6d6ceb7cbf184932abee4ef0fd17a656afafde42a38fca1
  reading_scope: full_text
---

# Google Apps Directory Sync 1.6.20 版本发布

博客介绍 Google Apps Directory Sync Release 1.6.20 为用户个人资料和共享联系人新增可同步字段，包括助理 DN、经理 DN、助理电话号码、工作地址（一组结构化 LDAP 属性）和备注，并为群组新增 Display Name 属性，使群组显示名可与群组邮箱地址不同。这些属性通过 Configuration Manager 的 LDAP User Profiles Attributes、LDAP Shared Contacts Attributes 及 Group Search Rules 编辑界面配置。适用版本为 Premier、Education、Partner Edition 和 Google Apps for Government。

**阅读价值：**使用该工具做 LDAP 目录同步的管理员可按此版本新增属性配置用户、联系人和群组信息，具体设置路径在博客中列明。

**证据与限制：**该版本信息反映 2010 年发布状态；新属性需在 1.6.20 的 Configuration Manager 中指定，适用版本有限。

[原文](https://workspaceupdates.googleblog.com/2010/11/new-version-of-google-apps-directory.html)
