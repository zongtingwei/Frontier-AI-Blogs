---
article_id: 9aeacf049de6a5cee659
source_content_hash: eb5527baf4612c0a7b5a37233a7206836a59b2f8536b134328889676f7763b05
generated_at: '2026-11-16T11:53:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: eb5527baf4612c0a7b5a
source_anchor: users can log in to macOS devices with their Google Workspace or Cloud
  Identity login credentials
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:04+00:00'
  source_content_hash: eb5527baf4612c0a7b5a37233a7206836a59b2f8536b134328889676f7763b05
  reading_scope: full_text
---

# macOS 设备支持用 Secure LDAP 以 Google 凭据登录

博客介绍2020年12月起 macOS 设备可用 Secure LDAP 服务，启用后用户可用 Google Workspace 或 Cloud Identity 登录凭据登录 macOS。官方称这可通过统一的 Workspace IAM 平台管理设备访问，集中设置身份和访问策略，减少对旧式身份基础设施的依赖。

**阅读价值：**管理员可据此了解当时的 macOS 客户端配置路径与适用的订阅版本，简化身份管理方案设计。

**证据与限制：**仅限 Business Plus、Enterprise Standard/Plus、G Suite Education、Enterprise for Education 和 Cloud Identity premium 版本；需管理员启用，端用户无直接操作；功能现状以官方最新文档为准。

[原文](https://workspaceupdates.googleblog.com/2020/12/secure-ldap-mac-os-google-login.html)
