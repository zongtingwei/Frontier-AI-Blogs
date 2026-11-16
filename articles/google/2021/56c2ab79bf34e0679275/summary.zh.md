---
article_id: 56c2ab79bf34e0679275
source_content_hash: d6b2b3326638dc4315a47d7c91ce3ac9116187ce2b89dc31f25e9b8245032a3b
generated_at: '2026-11-16T11:52:10+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d6b2b3326638dc4315a4
source_anchor: set a fixed session duration for specific apps and services
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:10+00:00'
  source_content_hash: d6b2b3326638dc4315a47d7c91ce3ac9116187ce2b89dc31f25e9b8245032a3b
  reading_scope: full_text
---

# Google Cloud Console 与 gcloud CLI 会话时长控制正式可用

博客介绍2019年发布的 beta 功能正式可用：Google Workspace、GCP 和 Cloud Identity 管理员可为 GCP Cloud Console、gcloud 命令行工具及其他需 Cloud admin scopes 的应用设置固定会话时长，会话过期后用户需重新登录。该功能默认关闭，可在 OU 级别于 Admin console > Security > Google Cloud session control 中启用。

**阅读价值：**管理员可据此缩短敏感云管理入口的重认证周期，降低设备被未授权访问后数据泄露的风险。

**证据与限制：**博客表述为当时（2021年10月18日起分批上线）的可用性；功能默认关闭，需管理员主动启用，且仅覆盖需 Cloud admin scopes 的应用。

[原文](https://workspaceupdates.googleblog.com/2021/10/session-length-for-google-cloud-console-login-generally-available.html)
