---
article_id: cf91374afe21a8d4062b
source_content_hash: 60830110d790abc975a967c4b158ba4f8d7f4d424d5595e5f557b68ae521fe42
generated_at: '2026-11-16T11:40:23+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 60830110d790abc975a9
source_anchor: Specifically, you can now configure apps to be limited by selected
  OAuth 2.0 Scopes for Google APIs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:23+00:00'
  source_content_hash: 60830110d790abc975a967c4b158ba4f8d7f4d424d5595e5f557b68ae521fe42
  reading_scope: full_text
---

# 开放测试：按选定 API scopes 配置第三方应用

Google Workspace 管理员在第三方应用访问控制中新增更细粒度的限制方式，可按选定的 Google APIs OAuth 2.0 scopes（例如 Drive 或 Gmail）配置应用访问权限。相比将应用设为 Trusted 或 Limited，这项设置可防止应用未来因请求新的 API scopes 而在未经管理员同意的情况下扩大数据访问范围。

**阅读价值：**管理员可以把第三方应用权限限制在业务所需的具体 API scopes，降低不必要的数据暴露，并在 Admin console 的 Security > API Controls > App Access Controls 中管理。

**证据与限制：**这是当时提供的 open beta 功能，适用对象为 Google Workspace 及 Cloud Identity Free/Premium 客户。博客说明的是权限配置能力，不提供实际安全效果或风险下降的测量结果。

[原文](https://workspaceupdates.googleblog.com/2024/08/configure-third-party-apps-by-select-api-scopes-open-beta.html)
