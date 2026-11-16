---
article_id: dac4cee98d0aa0a56143
source_content_hash: 6d899fdda4a1c5138d98f4d221ce3a49ebeb8f069b0eae41b4c14b666ccc4b20
generated_at: '2026-11-16T12:41:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6d899fdda4a1c5138d98
source_anchor: block apps from accessing any OAuth 2.0 scopes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:21+00:00'
  source_content_hash: 6d899fdda4a1c5138d98f4d221ce3a49ebeb8f069b0eae41b4c14b666ccc4b20
  reading_scope: full_text
---

# 应用访问控制新增阻止应用访问 G Suite 数据功能

博客介绍当时应用访问控制的改进：管理员现在可阻止应用访问任何 OAuth 2.0 scope，便于快速限制高风险或已失陷的应用。被阻止的应用将无法访问 Google 服务数据，无论其运行在 iOS、Android 还是网页端；用户尝试授权时会看到可自定义的错误信息。

**阅读价值：**管理员可在 Admin 控制台的 Security > API controls > App access control 中使用该功能，快速封禁失陷应用保护数据，并结合信任、限制、阻止三种应用管理状态制定第三方应用策略。

**证据与限制：**该功能当时不适用于 G Suite Essentials 和 G Suite Enterprise Essentials 客户；博客发布于2020年7月，当前功能以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2020/07/block-apps-access-control-google-data.html)
