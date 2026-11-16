---
article_id: b5c71cb23878477ca8a3
source_content_hash: 5388bbc603c47d35b9039835b4fcff47e8467d34c9637209c3abd9d773526db4
generated_at: '2026-11-16T12:41:18+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5388bbc603c47d35b903
source_anchor: use existing G Suite account credentials to login to Windows 10 devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:17+00:00'
  source_content_hash: 5388bbc603c47d35b9039835b4fcff47e8467d34c9637209c3abd9d773526db4
  reading_scope: full_text
---

# Windows 10 设备安全管理正式发布

博客宣布 Windows 10 设备管理与安全功能正式可用（此前为 beta）：管理员可通过 Admin console 管理 Windows 10 设备，并用 Google Credential Provider for Windows 让用户以 G Suite 凭据登录并启用 SSO，同时受 Google 防劫持和可疑登录检测保护。G Suite Enterprise、Enterprise for Education 及 Cloud Identity Premium 客户还可要求设备合规，并从云端执行擦除设备、推送配置等操作。

**阅读价值：**帮助管理员了解登录/SSO 与设备管理功能各自适用的版本，以及多设备管理在 G Suite 和 Cloud Identity 内不额外收费等细节。

**证据与限制：**设备管理功能不适用于 G Suite Basic、Business、Education、Nonprofits 及 Cloud Identity Free 客户；端用户体验在安装 Google Credential Provider 前不变，属 2020 年功能状态。

[原文](https://workspaceupdates.googleblog.com/2020/04/enhanced-security-windows-10-google-login.html)
