---
article_id: 5fc0f2442648cb3db1c3
source_content_hash: 1db3d1eadcc967df2b1ea75b003cf0ba1e5a6b439438c8633b918b4e71c68fcd
generated_at: '2026-11-16T12:44:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1db3d1eadcc967df2b1e
source_anchor: by approving a prompt like the one below that will pop up on their
  phone
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:38+00:00'
  source_content_hash: 1db3d1eadcc967df2b1ea75b003cf0ba1e5a6b439438c8633b918b4e71c68fcd
  reading_scope: full_text
---

# 两步验证新增 Google 提示式登录确认

博客介绍 Google Apps 用户的两步验证（2SV）新增“Google prompt”方式：登录时手机上弹出提示，用户可直接批准登录请求，与安全密钥、短信/语音验证码并列，可在 My Account 的 Sign-in & Security > 2-Step Verification 中选择。注意事项包括：安全密钥与 Google prompt 暂不能同时启用、使用 prompt 需要数据连接、Android 需更新版 Google Play Services，iOS 需安装 Google Search 应用。

**阅读价值：**管理员可了解新的 2SV 批准方式及其设备要求，用于向员工说明或纳入安全部署计划。

**证据与限制：**为逐步推出，功能可见时间可能超过3天；文中列出的限制（如不能与安全密钥同时启用）为当时状态。

[原文](https://workspaceupdates.googleblog.com/2016/06/new-settings-for-2-step-verification.html)
