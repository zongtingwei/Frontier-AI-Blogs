---
article_id: 84bdbb18f296fedbdfb9
source_content_hash: cbc2eaf6c2fe2cff4bb3cfab03627f6fd59388123ae042b7288a84da7cd7464d
generated_at: '2026-11-16T12:42:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: cbc2eaf6c2fe2cff4bb3
source_anchor: apps to get and update a user’s Gmail display language
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:19+00:00'
  source_content_hash: cbc2eaf6c2fe2cff4bb3cfab03627f6fd59388123ae042b7288a84da7cd7464d
  reading_scope: full_text
---

# Gmail API 新增语言设置管理方法

博客介绍 Gmail API 新增的管理用户语言设置的方法：应用可在一个 API 内获取和更新用户的 Gmail 显示语言，并可管理任意用户的语言设置。这可替代即将停用的 Admin SDK Email Settings API 中的更新语言设置方法。

**阅读价值：**在迁移或初始配置 Gmail 账户时，管理员和开发者可用这些方法确保每个账户的显示语言正确，并根据用户当前语言定制应用；官方提供从 Email Settings API 迁移的详细指南。

**证据与限制：**该功能当时已对所有域可用、适用于所有 G Suite 版本，但默认关闭且需在用户级启用；旧 Email Settings API 即将停用。

[原文](https://workspaceupdates.googleblog.com/2019/05/new-ways-to-manage-language-settings-gmail.html)
