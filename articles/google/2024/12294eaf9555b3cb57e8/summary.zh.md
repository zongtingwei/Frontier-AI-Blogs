---
article_id: 12294eaf9555b3cb57e8
source_content_hash: 0a3f157b1994bc7c5e125a7935e472ca6c148b33f2444d95aebabcea4beea64d
generated_at: '2026-11-16T12:46:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0a3f157b1994bc7c5e12
source_anchor: This update gives admins more granular control
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:35+00:00'
  source_content_hash: 0a3f157b1994bc7c5e125a7935e472ca6c148b33f2444d95aebabcea4beea64d
  reading_scope: full_text
---

# 第三方应用可按选定 API 权限范围配置

该功能此前处于开放测试阶段，现已正式普遍可用。管理员可以把第三方应用限制在指定的 OAuth 2.0 Google API scopes，例如 Drive 或 Gmail，防止应用未来请求新增 scopes 时未经管理员同意获得额外访问权限，从而把数据访问限制在管理员认为必要的范围内。

**阅读价值：**管理员可在 Admin console 的 Security > API Controls > App Access Controls 中按应用配置访问范围，适用于所有 Google Workspace 客户及 Cloud Identity Free 和 Premium 客户。

**证据与限制：**该功能控制的是应用请求的 API 权限范围，不能据此推断应用本身的安全性、数据处理方式或业务结果；文中还说明分批发布期间功能可见性最长可能需要 15 天。

[原文](https://workspaceupdates.googleblog.com/2024/12/configure-third-party-apps-by-select-api-scopes-general-availability.html)
