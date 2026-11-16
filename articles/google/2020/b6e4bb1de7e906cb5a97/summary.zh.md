---
article_id: b6e4bb1de7e906cb5a97
source_content_hash: 6f9640ca326be58e7788692da838206cd5964bf4a45585a5a2c9e6b756d4feda
generated_at: '2026-11-16T11:53:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6f9640ca326be58e7788
source_anchor: allows an admin to programmatically sign a user out of all web and
  device sessions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:02+00:00'
  source_content_hash: 6f9640ca326be58e7788692da838206cd5964bf4a45585a5a2c9e6b756d4feda
  reading_scope: full_text
---

# Admin SDK 新增用户强制登出与关闭两步验证 API

博客介绍 Admin SDK Directory API 新增两个接口：signOut 可让管理员以编程方式将用户登出所有网页和设备会话，适用于员工离职、设备丢失或忘记登出共享设备等场景；twoStepVerification/turnOff 可编程关闭两步验证并移除账户上所有 2SV 方式。受其他策略（如 Advanced Protection Program 或强制 2SV）限制时接口会返回相应错误。两项操作此前已在管理控制台可用，此次开放 API 以便集成自动化离职流程。

**阅读价值：**管理员可将登出用户和关闭 2SV 操作嵌入自动化离职（offboarding）工作流，无需手动在控制台操作。

**证据与限制：**官方不建议用 signOut 定期强制用户重新登录，该场景应使用 Google web session control 功能；关闭 2SV 可能因 Advanced Protection Program 或强制 2SV 等策略而失败。

[原文](https://workspaceupdates.googleblog.com/2020/08/new-api-sign-out-2-step-verification-google.html)
