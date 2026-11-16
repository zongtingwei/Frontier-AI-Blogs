---
article_id: 21c8530d3e848bc9a45e
source_content_hash: a09c890fafb227be17562867a5e1d12c9fcfac7ebf21f69f2c5b6e28b3c40db8
generated_at: '2026-11-16T12:46:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a09c890fafb227be1756
source_anchor: You can now deploy and manage Google Credential Provider for Windows
  (GCPW) in the Admin console.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:01+00:00'
  source_content_hash: a09c890fafb227be17562867a5e1d12c9fcfac7ebf21f69f2c5b6e28b3c40db8
  reading_scope: full_text
---

# 通过 Admin console 部署和管理 Google Credential Provider for Windows

Google Credential Provider for Windows（GCPW）现在可在 Admin console 中部署和管理，管理员无需逐台编辑注册表。管理员可下载组织专用安装文件并集中配置离线访问、多账户管理等设置；设备登录时 GCPW 获取并应用这些设置，控制台设置可能需要最多一小时在设备上生效。

**阅读价值：**适合没有标准软件部署工具的组织，用于集中部署 Windows 10 设备登录、2 步验证和单点登录相关配置，并减少逐设备维护。

**证据与限制：**功能面向管理员，终端用户在管理员配置前不会受到影响；Admin console 设置会覆盖注册表设置，已有安装需要设置令牌才能由控制台管理。文章描述的是当时的 GCPW 和 Windows 10 支持范围，不代表当前产品状态。

[原文](https://workspaceupdates.googleblog.com/2021/01/google-credential-provider-windows-admin-console.html)
